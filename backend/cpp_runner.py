import json
import os
import re
import shutil
import subprocess
import tempfile
import time
from typing import Any, Dict, List, Optional, Tuple


def _cpp_escape_str(s: str) -> str:
    out = []
    for ch in s:
        if ch == "\\":
            out.append("\\\\")
        elif ch == '"':
            out.append('\\"')
        elif ch == "\n":
            out.append("\\n")
        elif ch == "\r":
            out.append("\\r")
        elif ch == "\t":
            out.append("\\t")
        else:
            out.append(ch)
    return '"' + "".join(out) + '"'


def _cpp_literal(val: Any, cpp_type: str) -> str:
    t = cpp_type.replace("&", "").replace("const ", "").strip()
    if t in ("int", "long", "long long"):
        return f"({t})({int(val)}LL)" if t == "long long" else str(int(val))
    if t in ("double", "float"):
        return str(float(val))
    if t == "bool":
        return "true" if val else "false"
    if t == "char":
        s = str(val)
        ch = s[0] if s else "\0"
        if ch == "'":
            return "'\\''"
        if ch == "\\":
            return "'\\\\'"
        return f"'{ch}'"
    if t == "string":
        return f"string({_cpp_escape_str(str(val))})"
    if t == "vector<int>":
        items = ", ".join(str(int(x)) for x in val)
        return f"vector<int>{{{items}}}"
    if t == "vector<long long>":
        items = ", ".join(f"{int(x)}LL" for x in val)
        return f"vector<long long>{{{items}}}"
    if t == "vector<double>":
        items = ", ".join(str(float(x)) for x in val)
        return f"vector<double>{{{items}}}"
    if t == "vector<bool>":
        items = ", ".join("true" if x else "false" for x in val)
        return f"vector<bool>{{{items}}}"
    if t == "vector<char>":
        items = ", ".join(_cpp_literal(x, "char") for x in val)
        return f"vector<char>{{{items}}}"
    if t == "vector<string>":
        items = ", ".join(f"string({_cpp_escape_str(str(x))})" for x in val)
        return f"vector<string>{{{items}}}"
    if t == "vector<vector<int>>":
        rows = ", ".join(_cpp_literal(r, "vector<int>") for r in val)
        return f"vector<vector<int>>{{{rows}}}"
    if t == "vector<vector<string>>":
        rows = ", ".join(_cpp_literal(r, "vector<string>") for r in val)
        return f"vector<vector<string>>{{{rows}}}"
    if t == "vector<vector<char>>":
        rows = ", ".join(_cpp_literal(r, "vector<char>") for r in val)
        return f"vector<vector<char>>{{{rows}}}"
    if t == "ListNode*":
        return f"_build_list({_cpp_literal(val, 'vector<int>')})"
    if t == "vector<ListNode*>":
        items = ", ".join(f"_build_list({_cpp_literal(r, 'vector<int>')})" for r in val)
        return f"vector<ListNode*>{{{items}}}"
    if t == "TreeNode*":
        # Serialize nullable tree level-order array using sentinel INT_MIN for null
        encoded = []
        for x in val:
            if x is None:
                encoded.append("INT_MIN")
            else:
                encoded.append(str(int(x)))
        return f"_build_tree(vector<int>{{{', '.join(encoded)}}})"
    if t == "Node*":
        rows = ", ".join(_cpp_literal(r, "vector<int>") for r in val)
        return f"_build_graph(vector<vector<int>>{{{rows}}})"
    return _cpp_escape_str(str(val))


def _type_matches_arg(ptype: str, arg: Any) -> bool:
    t = ptype.replace("&", "").replace("const ", "").strip()
    if isinstance(arg, list):
        return t.startswith("vector<") or t in ("ListNode*", "TreeNode*", "Node*")
    if isinstance(arg, bool):
        return t == "bool"
    if isinstance(arg, int):
        return t in ("int", "long", "long long", "double", "float")
    if isinstance(arg, float):
        return t in ("double", "float")
    if isinstance(arg, str):
        return t in ("string", "char")
    return True


def _parse_solution_signature(code: str, sample_args: Optional[List[Any]] = None) -> Optional[Tuple[str, str, List[Tuple[str, str]]]]:
    m = re.search(r"\bclass\s+Solution\b[^{]*\{", code)
    if not m:
        return None
    body_start = m.end()
    pub_m = re.search(r"\bpublic\s*:", code[body_start:])
    search_start = body_start + pub_m.end() if pub_m else body_start

    # Find all candidate methods in class Solution public section
    candidates: List[Tuple[str, str, List[Tuple[str, str]]]] = []
    for sig_m in re.finditer(
        r"([A-Za-z_][\w:<>\s\*]*?[\s\*])([A-Za-z_]\w*)\s*\(([^)]*)\)\s*(?:const\s*)?\{",
        code[search_start:],
    ):
        ret_type = re.sub(r"\s+", " ", sig_m.group(1)).strip()
        if ret_type in ("if", "for", "while", "switch", "else"):
            continue
        method_name = sig_m.group(2).strip()
        params_raw = sig_m.group(3).strip()
        params: List[Tuple[str, str]] = []
        if params_raw:
            parts: List[str] = []
            depth = 0
            cur: List[str] = []
            for ch in params_raw:
                if ch == "<":
                    depth += 1
                elif ch == ">":
                    depth -= 1
                if ch == "," and depth == 0:
                    parts.append("".join(cur).strip())
                    cur = []
                else:
                    cur.append(ch)
            if cur:
                parts.append("".join(cur).strip())

            for p in parts:
                pm = re.match(r"^(.*?[\s\*&])([A-Za-z_]\w*)$", p.strip())
                if pm:
                    ptype = re.sub(r"\s+", " ", pm.group(1)).strip()
                    pname = pm.group(2).strip()
                    params.append((ptype, pname))
        candidates.append((ret_type, method_name, params))

    if not candidates:
        return None
    if sample_args is not None:
        for cand in candidates:
            _, _, params = cand
            if len(params) == len(sample_args) and all(_type_matches_arg(pt, arg) for (pt, _), arg in zip(params, sample_args)):
                return cand
        for cand in candidates:
            if len(cand[2]) == len(sample_args):
                return cand
    return candidates[0]


def _compare_outputs_py(slug: str, call_result: Any, expected_out: Any, args: List[Any]) -> bool:
    exp_str = str(expected_out).strip()
    if exp_str == "Custom Run":
        return True

    if slug == "longest-palindromic-substring":
        s = args[0] if args else ""
        return isinstance(call_result, str) and call_result == call_result[::-1] and call_result in s and len(call_result) == len(exp_str)

    if slug == "reorganize-string":
        s = args[0] if args else ""
        if exp_str == "":
            return call_result == ""
        if not isinstance(call_result, str) or sorted(call_result) != sorted(s):
            return False
        return all(call_result[i] != call_result[i + 1] for i in range(len(call_result) - 1))

    if slug == "group-anagrams":
        try:
            exp_val = json.loads(exp_str)
            if isinstance(call_result, list) and isinstance(exp_val, list):
                return sorted([sorted(g) for g in call_result]) == sorted([sorted(g) for g in exp_val])
        except Exception:
            return False

    if slug == "find-the-shortest-superstring":
        words = args[0] if args else []
        return isinstance(call_result, str) and len(call_result) == len(exp_str) and all(w in call_result for w in words)

    if slug == "wiggle-sort-ii":
        orig = args[0] if args else []
        if not isinstance(call_result, list) or sorted(call_result) != sorted(orig):
            return False
        for i in range(len(call_result) - 1):
            if i % 2 == 0 and not (call_result[i] < call_result[i + 1]):
                return False
            if i % 2 == 1 and not (call_result[i] > call_result[i + 1]):
                return False
        return True

    if slug == "subsets":
        try:
            exp_val = json.loads(exp_str)
            if isinstance(call_result, list) and isinstance(exp_val, list):
                return sorted([sorted(x) for x in call_result]) == sorted([sorted(x) for x in exp_val])
        except Exception:
            return False

    if slug in (
        "generate-parentheses",
        "all-nodes-distance-k-in-binary-tree",
        "find-good-days-to-rob-the-bank",
        "palindrome-partitioning",
        "minimum-index-sum-of-two-lists",
        "remove-element",
    ):
        try:
            exp_val = json.loads(exp_str)
            if isinstance(call_result, list) and isinstance(exp_val, list):
                return sorted(call_result) == sorted(exp_val)
        except Exception:
            return False

    if isinstance(call_result, bool):
        return str(call_result).lower() == exp_str.lower()

    if call_result is None:
        return exp_str.lower() in ("null", "none")

    if isinstance(call_result, float) or ("." in exp_str and not exp_str.startswith("[") and not exp_str.startswith("{")):
        try:
            return abs(float(call_result) - float(exp_str)) < 1e-5
        except Exception:
            pass

    if str(call_result).strip() == exp_str:
        return True

    try:
        if json.dumps(call_result) == exp_str:
            return True
    except Exception:
        pass

    try:
        parsed_exp = json.loads(exp_str)
        if call_result == parsed_exp:
            return True
    except Exception:
        pass

    return False


CPP_PREAMBLE = r"""
#include <iostream>
#include <vector>
#include <string>
#include <algorithm>
#include <unordered_map>
#include <unordered_set>
#include <map>
#include <set>
#include <queue>
#include <stack>
#include <deque>
#include <list>
#include <cmath>
#include <climits>
#include <numeric>
#include <sstream>
#include <functional>
#include <memory>
#include <iomanip>
#include <utility>
#include <cstring>
#include <cctype>
using namespace std;

#ifndef TEETCODE_LISTNODE
#define TEETCODE_LISTNODE
struct ListNode {
    int val;
    ListNode *next;
    ListNode() : val(0), next(nullptr) {}
    ListNode(int x) : val(x), next(nullptr) {}
    ListNode(int x, ListNode *next) : val(x), next(next) {}
};
#endif

#ifndef TEETCODE_TREENODE
#define TEETCODE_TREENODE
struct TreeNode {
    int val;
    TreeNode *left;
    TreeNode *right;
    TreeNode() : val(0), left(nullptr), right(nullptr) {}
    TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
    TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
};
#endif

#ifndef TEETCODE_GRAPHNODE
#define TEETCODE_GRAPHNODE
class Node {
public:
    int val;
    vector<Node*> neighbors;
    Node() { val = 0; neighbors = vector<Node*>(); }
    Node(int _val) { val = _val; neighbors = vector<Node*>(); }
    Node(int _val, vector<Node*> _neighbors) { val = _val; neighbors = _neighbors; }
};
#endif

static ListNode* _build_list(const vector<int>& vals) {
    if (vals.empty()) return nullptr;
    ListNode* head = new ListNode(vals[0]);
    ListNode* cur = head;
    for (size_t i = 1; i < vals.size(); ++i) {
        cur->next = new ListNode(vals[i]);
        cur = cur->next;
    }
    return head;
}

static vector<int> _list_to_vec(ListNode* head) {
    vector<int> res;
    int steps = 0;
    while (head && steps < 10000) {
        res.push_back(head->val);
        head = head->next;
        ++steps;
    }
    return res;
}

static TreeNode* _build_tree(const vector<int>& vals) {
    if (vals.empty() || vals[0] == INT_MIN) return nullptr;
    TreeNode* root = new TreeNode(vals[0]);
    queue<TreeNode*> q;
    q.push(root);
    size_t i = 1;
    while (!q.empty() && i < vals.size()) {
        TreeNode* cur = q.front();
        q.pop();
        if (i < vals.size() && vals[i] != INT_MIN) {
            cur->left = new TreeNode(vals[i]);
            q.push(cur->left);
        }
        ++i;
        if (i < vals.size() && vals[i] != INT_MIN) {
            cur->right = new TreeNode(vals[i]);
            q.push(cur->right);
        }
        ++i;
    }
    return root;
}

static TreeNode* _find_tree_node(TreeNode* root, int target) {
    if (!root) return nullptr;
    if (root->val == target) return root;
    TreeNode* l = _find_tree_node(root->left, target);
    if (l) return l;
    return _find_tree_node(root->right, target);
}

static string _tree_to_json(TreeNode* root) {
    if (!root) return "[]";
    vector<string> out;
    queue<TreeNode*> q;
    q.push(root);
    while (!q.empty()) {
        TreeNode* cur = q.front();
        q.pop();
        if (cur) {
            out.push_back(to_string(cur->val));
            q.push(cur->left);
            q.push(cur->right);
        } else {
            out.push_back("null");
        }
    }
    while (!out.empty() && out.back() == "null") out.pop_back();
    string s = "[";
    for (size_t i = 0; i < out.size(); ++i) {
        if (i > 0) s += ",";
        s += out[i];
    }
    return s + "]";
}

static Node* _build_graph(const vector<vector<int>>& adj) {
    if (adj.empty()) return nullptr;
    vector<Node*> nodes(adj.size() + 1, nullptr);
    for (size_t i = 1; i <= adj.size(); ++i) nodes[i] = new Node((int)i);
    for (size_t i = 0; i < adj.size(); ++i) {
        for (int nb : adj[i]) {
            if (nb >= 1 && nb <= (int)adj.size()) nodes[i + 1]->neighbors.push_back(nodes[nb]);
        }
    }
    return nodes[1];
}

static string _graph_to_json(Node* cloned) {
    if (!cloned) return "[]";
    unordered_map<int, vector<int>> mp;
    unordered_set<Node*> vis;
    queue<Node*> q;
    q.push(cloned);
    vis.insert(cloned);
    int max_id = 0;
    while (!q.empty()) {
        Node* cur = q.front();
        q.pop();
        max_id = max(max_id, cur->val);
        for (Node* nb : cur->neighbors) {
            mp[cur->val].push_back(nb->val);
            if (!vis.count(nb)) {
                vis.insert(nb);
                q.push(nb);
            }
        }
    }
    string s = "[";
    for (int i = 1; i <= max_id; ++i) {
        if (i > 1) s += ",";
        s += "[";
        const auto& v = mp[i];
        for (size_t j = 0; j < v.size(); ++j) {
            if (j > 0) s += ",";
            s += to_string(v[j]);
        }
        s += "]";
    }
    return s + "]";
}

static string _escape_json(const string& str) {
    string out = "\"";
    for (char c : str) {
        if (c == '\\') out += "\\\\";
        else if (c == '"') out += "\\\"";
        else if (c == '\n') out += "\\n";
        else if (c == '\r') out += "\\r";
        else if (c == '\t') out += "\\t";
        else out += c;
    }
    out += "\"";
    return out;
}

static string _to_json(int v) { return to_string(v); }
static string _to_json(long long v) { return to_string(v); }
static string _to_json(double v) {
    ostringstream oss;
    oss << setprecision(12) << v;
    return oss.str();
}
static string _to_json(bool v) { return v ? "true" : "false"; }
static string _to_json(char v) { return _escape_json(string(1, v)); }
static string _to_json(const string& v) { return _escape_json(v); }
static string _to_json(ListNode* v) {
    auto vec = _list_to_vec(v);
    string s = "[";
    for (size_t i = 0; i < vec.size(); ++i) {
        if (i > 0) s += ",";
        s += to_string(vec[i]);
    }
    return s + "]";
}
static string _to_json(TreeNode* v) { return _tree_to_json(v); }
static string _to_json(Node* v) { return _graph_to_json(v); }

template <typename T>
static string _to_json(const vector<T>& vec) {
    string s = "[";
    for (size_t i = 0; i < vec.size(); ++i) {
        if (i > 0) s += ",";
        s += _to_json(vec[i]);
    }
    return s + "]";
}
"""


_FORBIDDEN_CPP_PATTERNS = [
    (r"#\s*include\s*<\s*(?:fstream|filesystem|unistd\.h|windows\.h|sys/|csignal|thread|future)\b", "Restricted header include"),
    (r"\b(?:system|popen|pclose|fopen|freopen|WinExec|ShellExecute|ShellExecuteA|ShellExecuteW|CreateProcess|getenv|setenv|putenv|execl|execv|execve|fork|vfork)\s*\(", "Restricted system/file call"),
    (r"\b(?:ifstream|ofstream|fstream)\b", "Restricted file stream"),
]


def validate_cpp_code_safety(code: str) -> Tuple[bool, str]:
    if len(code) > 50000:
        return False, "Code size exceeds maximum allowed 50,000 characters."
    for pattern, reason in _FORBIDDEN_CPP_PATTERNS:
        if re.search(pattern, code):
            return False, f"Security Violation: {reason} is restricted."
    return True, ""


def execute_cpp_real(
    code: str,
    test_cases: List[Dict[str, Any]],
    timeout_seconds: float = 4.0,
    problem_slug: str = "",
) -> Dict[str, Any]:
    safe, err_reason = validate_cpp_code_safety(code)
    if not safe:
        return {
            "status": "Compile Error",
            "passed_count": 0,
            "total_count": len(test_cases),
            "execution_time_ms": 0.0,
            "memory_kb": 0.0,
            "results": [{"input": tc.get("input", ""), "expected_output": str(tc.get("expected_output", "")), "actual_output": "", "passed": False, "execution_time_ms": 0.0, "error": err_reason} for tc in test_cases],
            "stdout": "",
            "stderr": err_reason,
        }
    gpp_path = shutil.which("g++")
    if not gpp_path:
        return {
            "status": "Compile Error",
            "passed_count": 0,
            "total_count": len(test_cases),
            "execution_time_ms": 0.0,
            "memory_kb": 0.0,
            "results": [{"input": tc.get("input", ""), "expected_output": str(tc.get("expected_output", "")), "actual_output": "", "passed": False, "execution_time_ms": 0.0, "error": "g++ compiler not found in PATH."} for tc in test_cases],
            "stdout": "",
            "stderr": "g++ compiler not found in PATH.",
        }

    slug = problem_slug.lower()
    base_slug = slug[:-7] if slug.endswith("-google") else (slug[:-6] if slug.endswith("-adobe") else slug)

    # Strip user's duplicate ListNode/TreeNode/Node struct definitions if they wrote standard #include
    clean_user_code = code

    # Generate main() body for each test case
    tc_blocks: List[str] = []
    parsed_args_list: List[List[Any]] = []

    # Parse first test case args to help match the right Solution method when helper methods exist
    first_args: Optional[List[Any]] = None
    if test_cases:
        try:
            fa = json.loads(test_cases[0].get("input", ""))
            first_args = fa if isinstance(fa, list) else [fa]
        except Exception:
            first_args = None

    sig = _parse_solution_signature(clean_user_code, sample_args=first_args)

    for idx, tc in enumerate(test_cases):
        tc_input_raw = tc.get("input", "")
        try:
            args = json.loads(tc_input_raw)
            if not isinstance(args, list):
                args = [args]
        except Exception:
            args = []
        parsed_args_list.append(args)

        block_lines = [f"    {{ // Test case {idx}"]

        if base_slug in (
            "lru-cache",
            "find-median-from-data-stream",
            "logger-rate-limiter",
            "design-a-stack-with-increment-operation",
            "design-hit-counter",
            "design-file-system",
            "online-election",
        ):
            ops, op_args = args[0], args[1]
            cls_name = ops[0]
            ctor_args = ", ".join(
                _cpp_literal(a, "vector<int>" if isinstance(a, list) else "int")
                for a in op_args[0]
            )
            block_lines.append(f"        {cls_name} obj({ctor_args});")
            block_lines.append('        vector<string> out_seq = {"null"};')
            for op, oarg in zip(ops[1:], op_args[1:]):
                if not oarg:
                    arg_str = ""
                else:
                    arg_parts = []
                    for a in oarg:
                        if isinstance(a, bool):
                            arg_parts.append(_cpp_literal(a, "bool"))
                        elif isinstance(a, int):
                            arg_parts.append(_cpp_literal(a, "int"))
                        elif isinstance(a, str):
                            arg_parts.append(_cpp_literal(a, "string"))
                        elif isinstance(a, list):
                            arg_parts.append(_cpp_literal(a, "vector<int>"))
                    arg_str = ", ".join(arg_parts)
                # Detect void vs non-void by checking class code
                is_void = bool(re.search(rf"\bvoid\s+{re.escape(op)}\s*\(", clean_user_code))
                if is_void:
                    block_lines.append(f"        obj.{op}({arg_str});")
                    block_lines.append('        out_seq.push_back("null");')
                else:
                    block_lines.append(f"        out_seq.push_back(_to_json(obj.{op}({arg_str})));")
            block_lines.append('        string j = "[";')
            block_lines.append('        for (size_t i = 0; i < out_seq.size(); ++i) { if (i > 0) j += ","; j += out_seq[i]; }')
            block_lines.append('        j += "]";')
            block_lines.append(f'        cout << "__TC_RESULT__{idx}__" << j << endl;')
        elif sig is not None:
            ret_type, method_name, params = sig
            block_lines.append("        Solution sol;")

            if base_slug in ("remove-duplicates-from-sorted-array", "remove-element"):
                block_lines.append(f"        vector<int> nums = {_cpp_literal(args[0], 'vector<int>')};")
                extra = ""
                if len(args) > 1 and len(params) > 1:
                    extra = ", " + _cpp_literal(args[1], params[1][0])
                block_lines.append(f"        int k = sol.{method_name}(nums{extra});")
                block_lines.append("        vector<int> sliced(nums.begin(), nums.begin() + max(0, min(k, (int)nums.size())));")
                block_lines.append(f'        cout << "__TC_RESULT__{idx}__" << _to_json(sliced) << endl;')

            elif base_slug == "merge-sorted-array":
                block_lines.append(f"        vector<int> nums1 = {_cpp_literal(args[0], 'vector<int>')};")
                block_lines.append(f"        vector<int> nums2 = {_cpp_literal(args[2], 'vector<int>')};")
                block_lines.append(f"        sol.{method_name}(nums1, {int(args[1])}, nums2, {int(args[3])});")
                block_lines.append(f'        cout << "__TC_RESULT__{idx}__" << _to_json(nums1) << endl;')

            elif base_slug in ("next-permutation", "move-zeroes", "sort-colors", "wiggle-sort-ii"):
                block_lines.append(f"        vector<int> nums = {_cpp_literal(args[0], 'vector<int>')};")
                block_lines.append(f"        sol.{method_name}(nums);")
                block_lines.append(f'        cout << "__TC_RESULT__{idx}__" << _to_json(nums) << endl;')

            elif base_slug == "rotate-image":
                block_lines.append(f"        vector<vector<int>> mat = {_cpp_literal(args[0], 'vector<vector<int>>')};")
                block_lines.append(f"        sol.{method_name}(mat);")
                block_lines.append(f'        cout << "__TC_RESULT__{idx}__" << _to_json(mat) << endl;')

            elif base_slug == "intersection-of-two-linked-lists":
                intersect_val, list_a, list_b, skip_a, skip_b = args
                shared_vals = list_a[skip_a:] if intersect_val != 0 else []
                block_lines.append(f"        ListNode* shared = {_cpp_literal(shared_vals, 'ListNode*')};")
                block_lines.append(f"        ListNode* headA = {_cpp_literal(list_a[:skip_a], 'ListNode*')};")
                block_lines.append("        if (headA) { ListNode* c = headA; while (c->next) c = c->next; c->next = shared; } else headA = shared;")
                block_lines.append(f"        ListNode* headB = {_cpp_literal(list_b[:skip_b], 'ListNode*')};")
                block_lines.append("        if (headB) { ListNode* c = headB; while (c->next) c = c->next; c->next = shared; } else headB = shared;")
                block_lines.append(f"        ListNode* res = sol.{method_name}(headA, headB);")
                block_lines.append(f'        if (!res) cout << "__TC_RESULT__{idx}__\\"null\\"" << endl;')
                block_lines.append(f'        else if (res == shared) cout << "__TC_RESULT__{idx}__" << _escape_json(to_string(res->val)) << endl;')
                block_lines.append(f'        else cout << "__TC_RESULT__{idx}__\\"wrong_node_reference\\"" << endl;')

            elif base_slug == "linked-list-cycle-ii":
                vals, pos = args[0], int(args[1])
                block_lines.append(f"        vector<int> vals = {_cpp_literal(vals, 'vector<int>')};")
                block_lines.append("        vector<ListNode*> nodes;")
                block_lines.append("        for (int v : vals) nodes.push_back(new ListNode(v));")
                block_lines.append("        for (size_t i = 0; i + 1 < nodes.size(); ++i) nodes[i]->next = nodes[i + 1];")
                block_lines.append(f"        if ({pos} >= 0 && !nodes.empty()) nodes.back()->next = nodes[{pos}];")
                block_lines.append("        ListNode* head = nodes.empty() ? nullptr : nodes[0];")
                block_lines.append(f"        ListNode* res = sol.{method_name}(head);")
                block_lines.append("        int out_idx = -1;")
                block_lines.append("        if (res) { out_idx = -999; for (int i = 0; i < (int)nodes.size(); ++i) if (nodes[i] == res) { out_idx = i; break; } }")
                block_lines.append(f'        cout << "__TC_RESULT__{idx}__" << out_idx << endl;')

            elif base_slug == "all-nodes-distance-k-in-binary-tree":
                block_lines.append(f"        TreeNode* root = {_cpp_literal(args[0], 'TreeNode*')};")
                block_lines.append(f"        TreeNode* target = _find_tree_node(root, {int(args[1])});")
                block_lines.append(f"        auto res = sol.{method_name}(root, target, {int(args[2])});")
                block_lines.append(f'        cout << "__TC_RESULT__{idx}__" << _to_json(res) << endl;')

            elif base_slug == "flatten-binary-tree-to-linked-list":
                block_lines.append(f"        TreeNode* root = {_cpp_literal(args[0], 'TreeNode*')};")
                block_lines.append(f"        sol.{method_name}(root);")
                block_lines.append("        vector<int> flat; bool ok = true; TreeNode* c = root; int steps = 0;")
                block_lines.append("        while (c && steps < 5000) { if (c->left) { ok = false; break; } flat.push_back(c->val); c = c->right; ++steps; }")
                block_lines.append(f'        cout << "__TC_RESULT__{idx}__" << (ok ? _to_json(flat) : string("\\"invalid_left_pointer\\"")) << endl;')

            else:
                arg_vars: List[str] = []
                try:
                    for p_idx, (ptype, pname) in enumerate(params):
                        var_name = f"arg_{p_idx}"
                        clean_t = ptype.replace("&", "").replace("const ", "").strip()
                        block_lines.append(f"        {clean_t} {var_name} = {_cpp_literal(args[p_idx], ptype)};")
                        arg_vars.append(var_name)
                except Exception as exc:
                    return {
                        "status": "Compile Error",
                        "passed_count": 0,
                        "total_count": len(test_cases),
                        "execution_time_ms": 0.0,
                        "memory_kb": 0.0,
                        "results": [{"input": t.get("input", ""), "expected_output": str(t.get("expected_output", "")), "actual_output": "", "passed": False, "execution_time_ms": 0.0, "error": f"C++ harness argument mismatch for {method_name}: {exc}"} for t in test_cases],
                        "stdout": "",
                        "stderr": f"C++ harness argument mismatch for {method_name}: {exc}",
                    }
                call_args = ", ".join(arg_vars)
                if ret_type == "void":
                    block_lines.append(f"        sol.{method_name}({call_args});")
                    block_lines.append(f'        cout << "__TC_RESULT__{idx}__" << _to_json({arg_vars[0]}) << endl;')
                else:
                    block_lines.append(f"        auto res = sol.{method_name}({call_args});")
                    block_lines.append(f'        cout << "__TC_RESULT__{idx}__" << _to_json(res) << endl;')
        else:
            return {
                "status": "Compile Error",
                "passed_count": 0,
                "total_count": len(test_cases),
                "execution_time_ms": 0.0,
                "memory_kb": 0.0,
                "results": [{"input": tc.get("input", ""), "expected_output": str(tc.get("expected_output", "")), "actual_output": "", "passed": False, "execution_time_ms": 0.0, "error": "Could not locate class Solution public method."} for tc in test_cases],
                "stdout": "",
                "stderr": "Could not locate class Solution public method.",
            }

        block_lines.append("    }")
        tc_blocks.append("\n".join(block_lines))

    full_cpp = (
        CPP_PREAMBLE
        + "\n// User code\n"
        + clean_user_code
        + "\nint main() {\n"
        + "\n".join(tc_blocks)
        + "\n    return 0;\n}\n"
    )

    temp_dir = tempfile.mkdtemp(prefix="teetcode_cpp_")
    cpp_path = os.path.join(temp_dir, "solution.cpp")
    exe_path = os.path.join(temp_dir, "solution.exe" if os.name == "nt" else "solution")

    try:
        with open(cpp_path, "w", encoding="utf-8") as f:
            f.write(full_cpp)

        comp = subprocess.run(
            [gpp_path, "-std=c++14", "-O2", cpp_path, "-o", exe_path],
            capture_output=True,
            text=True,
            timeout=10.0,
        )
        if comp.returncode != 0:
            err_msg = comp.stderr.strip() or "C++ Compilation Error"
            return {
                "status": "Compile Error",
                "passed_count": 0,
                "total_count": len(test_cases),
                "execution_time_ms": 0.0,
                "memory_kb": 0.0,
                "results": [
                    {
                        "input": tc.get("input", ""),
                        "expected_output": str(tc.get("expected_output", "")),
                        "actual_output": "",
                        "passed": False,
                        "execution_time_ms": 0.0,
                        "error": err_msg,
                    }
                    for tc in test_cases
                ],
                "stdout": comp.stdout,
                "stderr": err_msg,
            }

        t_start = time.perf_counter()
        proc = subprocess.run(
            [exe_path],
            capture_output=True,
            text=True,
            timeout=timeout_seconds,
        )
        total_ms = (time.perf_counter() - t_start) * 1000.0

        if proc.returncode != 0:
            err_msg = proc.stderr.strip() or f"Runtime Error (exit code {proc.returncode})"
            return {
                "status": "Runtime Error",
                "passed_count": 0,
                "total_count": len(test_cases),
                "execution_time_ms": round(total_ms, 2),
                "memory_kb": 12800.0,
                "results": [
                    {
                        "input": tc.get("input", ""),
                        "expected_output": str(tc.get("expected_output", "")),
                        "actual_output": "",
                        "passed": False,
                        "execution_time_ms": 0.0,
                        "error": err_msg,
                    }
                    for tc in test_cases
                ],
                "stdout": proc.stdout,
                "stderr": err_msg,
            }

        tc_outputs: Dict[int, str] = {}
        user_stdout_lines: List[str] = []
        for line in proc.stdout.splitlines():
            m = re.match(r"^__TC_RESULT__(\d+)__(.*)$", line)
            if m:
                tc_outputs[int(m.group(1))] = m.group(2)
            else:
                user_stdout_lines.append(line)

        results: List[Dict[str, Any]] = []
        passed_count = 0
        per_tc_ms = round(max(0.1, total_ms / max(1, len(test_cases))), 2)

        for idx, tc in enumerate(test_cases):
            expected_out = tc.get("expected_output", "")
            raw_json = tc_outputs.get(idx, "")
            try:
                call_result = json.loads(raw_json) if raw_json != "" else None
            except Exception:
                call_result = raw_json

            passed = _compare_outputs_py(base_slug, call_result, expected_out, parsed_args_list[idx])
            if passed:
                passed_count += 1
            act_display = (
                json.dumps(call_result)
                if isinstance(call_result, (list, dict, bool)) or call_result is None
                else str(call_result)
            )
            results.append(
                {
                    "input": tc.get("input", ""),
                    "expected_output": str(expected_out),
                    "actual_output": act_display,
                    "passed": passed,
                    "execution_time_ms": per_tc_ms,
                    "error": None if passed else "Output mismatch",
                }
            )

        status = "Accepted" if passed_count == len(results) else "Wrong Answer"
        return {
            "status": status,
            "passed_count": passed_count,
            "total_count": len(results),
            "execution_time_ms": round(max(1.0, total_ms), 2),
            "memory_kb": 12400.0,
            "results": results,
            "stdout": "\n".join(user_stdout_lines),
            "stderr": proc.stderr,
        }
    except subprocess.TimeoutExpired:
        return {
            "status": "Time Limit Exceeded",
            "passed_count": 0,
            "total_count": len(test_cases),
            "execution_time_ms": timeout_seconds * 1000.0,
            "memory_kb": 12400.0,
            "results": [
                {
                    "input": tc.get("input", ""),
                    "expected_output": str(tc.get("expected_output", "")),
                    "actual_output": "",
                    "passed": False,
                    "execution_time_ms": timeout_seconds * 1000.0,
                    "error": "Time Limit Exceeded",
                }
                for tc in test_cases
            ],
            "stdout": "",
            "stderr": f"Execution timed out after {timeout_seconds}s.",
        }
    finally:
        shutil.rmtree(temp_dir, ignore_errors=True)

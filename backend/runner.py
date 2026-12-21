import sys
import subprocess
import time
import json
import ast
import os
import tempfile
import shutil
from typing import Dict, Any, List, Tuple

FORBIDDEN_PYTHON_MODULES = {
    'os', 'sys', 'subprocess', 'shutil', 'socket', 'urllib', 'requests',
    'http', 'asyncio', 'multiprocessing', 'threading', 'posix', 'nt',
    'pty', 'ctypes', 'builtin_secrets', 'pickle', 'shelve', 'dbm'
}

FORBIDDEN_BUILTIN_CALLS = {'eval', 'exec', 'open', 'compile', '__import__'}
FORBIDDEN_ATTRS = {'__builtins__', '__subclasses__', '__globals__', '__base__', '__bases__'}


def validate_python_code_safety(code: str) -> Tuple[bool, str]:
    try:
        tree = ast.parse(code)
    except SyntaxError as e:
        return False, f"Syntax Error: {e.msg} at line {e.lineno}"

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root_pkg = alias.name.split('.')[0]
                if root_pkg in FORBIDDEN_PYTHON_MODULES:
                    return False, f"Security Violation: Import of module '{root_pkg}' is restricted."
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                root_pkg = node.module.split('.')[0]
                if root_pkg in FORBIDDEN_PYTHON_MODULES:
                    return False, f"Security Violation: Import from '{root_pkg}' is restricted."
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in FORBIDDEN_BUILTIN_CALLS:
                return False, f"Security Violation: Builtin function '{node.func.id}' is restricted."
        elif isinstance(node, ast.Attribute):
            if node.attr in FORBIDDEN_ATTRS:
                return False, f"Security Violation: Access to attribute '{node.attr}' is restricted."
    return True, ""


def _error_result(status: str, test_cases: List[Dict[str, Any]], err_msg: str, exec_ms: float = 0.0, mem_kb: float = 0.0, stdout: str = "") -> Dict[str, Any]:
    return {
        "status": status,
        "passed_count": 0,
        "total_count": len(test_cases),
        "execution_time_ms": exec_ms,
        "memory_kb": mem_kb,
        "results": [{
            "input": tc.get("input", ""),
            "expected_output": str(tc.get("expected_output", "")),
            "actual_output": "",
            "passed": False,
            "execution_time_ms": 0.0,
            "error": err_msg
        } for tc in test_cases],
        "stdout": stdout,
        "stderr": err_msg
    }


def execute_python_sandboxed(
    code: str,
    test_cases: List[Dict[str, Any]],
    timeout_seconds: float = 4.0,
    problem_slug: str = ""
) -> Dict[str, Any]:
    safe, err = validate_python_code_safety(code)
    if not safe:
        return _error_result("Compile Error", test_cases, err)

    harness_code = f"""
import json
import time
import sys
from collections import deque, defaultdict, Counter
import heapq
import math
import bisect
from typing import List, Optional, Dict, Tuple, Set

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def build_list(vals):
    if not vals:
        return None
    head = ListNode(vals[0])
    curr = head
    for v in vals[1:]:
        curr.next = ListNode(v)
        curr = curr.next
    return head

def list_to_array(node):
    res = []
    curr = node
    steps = 0
    while curr and steps < 10000:
        res.append(curr.val)
        curr = curr.next
        steps += 1
    return res

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def build_tree_from_list(lst):
    if not lst:
        return None
    root = TreeNode(lst[0])
    q = deque([root])
    i = 1
    while q and i < len(lst):
        node = q.popleft()
        if i < len(lst) and lst[i] is not None:
            node.left = TreeNode(lst[i])
            q.append(node.left)
        i += 1
        if i < len(lst) and lst[i] is not None:
            node.right = TreeNode(lst[i])
            q.append(node.right)
        i += 1
    return root

def find_tree_node(root, target_val):
    if not root:
        return None
    if root.val == target_val:
        return root
    return find_tree_node(root.left, target_val) or find_tree_node(root.right, target_val)

def tree_to_list(root):
    if not root:
        return []
    out = []
    q = deque([root])
    while q:
        node = q.popleft()
        if node is None:
            out.append(None)
        else:
            out.append(node.val)
            q.append(node.left)
            q.append(node.right)
    while out and out[-1] is None:
        out.pop()
    return out

class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []

def build_graph(adj_list):
    if not adj_list:
        return None, set()
    nodes = [Node(i + 1) for i in range(len(adj_list))]
    for i, nbrs in enumerate(adj_list):
        nodes[i].neighbors = [nodes[v - 1] for v in nbrs]
    return nodes[0], set(nodes)

def graph_to_adj(cloned_root, orig_nodes):
    if not orig_nodes:
        return [] if cloned_root is None else "invalid_non_empty_clone"
    if cloned_root is None:
        return "invalid_null_clone"
    visited = {{}}
    q = deque([cloned_root])
    while q:
        cur = q.popleft()
        if cur in orig_nodes:
            return "shallow_copy_detected"
        if cur.val in visited:
            continue
        visited[cur.val] = [n.val for n in cur.neighbors]
        for n in cur.neighbors:
            if n not in orig_nodes and n.val not in visited:
                q.append(n)
    return [visited.get(i, []) for i in range(1, len(orig_nodes) + 1)]

# User code definition
{code}

PROBLEM_SLUG = {repr(problem_slug.lower())}
BASE_SLUG = PROBLEM_SLUG[:-7] if PROBLEM_SLUG.endswith("-google") else (PROBLEM_SLUG[:-6] if PROBLEM_SLUG.endswith("-adobe") else PROBLEM_SLUG)
raw_test_cases = json.loads({repr(json.dumps(test_cases))})
results = []

def _norm_val(v):
    if isinstance(v, tuple):
        return [_norm_val(x) for x in v]
    if isinstance(v, list):
        return [_norm_val(x) for x in v]
    if isinstance(v, dict):
        return {{k: _norm_val(val) for k, val in v.items()}}
    return v

def _vals_equal(a, b):
    if isinstance(a, bool) or isinstance(b, bool):
        return isinstance(a, bool) and isinstance(b, bool) and a == b
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return abs(float(a) - float(b)) < 1e-5
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(_vals_equal(x, y) for x, y in zip(a, b))
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(_vals_equal(a[k], b[k]) for k in a)
    return a == b

def compare_outputs(slug, call_result, expected_out, args):
    exp_str = str(expected_out).strip()
    if exp_str == "Custom Run":
        return True

    call_result = _norm_val(call_result)

    if slug == "longest-palindromic-substring":
        s = args[0] if args else ""
        if not isinstance(call_result, str):
            return False
        return call_result == call_result[::-1] and call_result in s and len(call_result) == len(exp_str)

    if slug == "reorganize-string":
        s = args[0] if args else ""
        if exp_str == "":
            return call_result == ""
        if not isinstance(call_result, str):
            return False
        if sorted(call_result) != sorted(s):
            return False
        return all(call_result[i] != call_result[i + 1] for i in range(len(call_result) - 1))

    if slug == "group-anagrams":
        try:
            exp_val = json.loads(exp_str)
            if isinstance(call_result, list) and isinstance(exp_val, list):
                norm_act = sorted([sorted(g) for g in call_result])
                norm_exp = sorted([sorted(g) for g in exp_val])
                return norm_act == norm_exp
        except Exception:
            return False

    if slug == "find-the-shortest-superstring":
        words = args[0] if args else []
        if not isinstance(call_result, str):
            return False
        return len(call_result) == len(exp_str) and all(w in call_result for w in words)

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

    if slug in ("generate-parentheses", "all-nodes-distance-k-in-binary-tree", "find-good-days-to-rob-the-bank", "palindrome-partitioning", "minimum-index-sum-of-two-lists", "remove-element"):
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

    if isinstance(call_result, float) or ("." in exp_str and not exp_str.startswith("[") and not exp_str.startswith("{{")):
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
        if _vals_equal(call_result, parsed_exp):
            return True
    except Exception:
        pass

    return False

for tc in raw_test_cases:
    tc_input_raw = tc.get("input", "")
    expected_out = tc.get("expected_output", "")
    t_start = time.perf_counter()
    try:
        args = json.loads(tc_input_raw)
        if not isinstance(args, list):
            args = [args]

        call_result = None

        # Class design problems
        if BASE_SLUG in (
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
            cls = globals()[cls_name]
            obj = cls(*op_args[0])
            out_seq = [None]
            for op, arg in zip(ops[1:], op_args[1:]):
                out_seq.append(getattr(obj, op)(*arg))
            call_result = out_seq

        else:
            sol_cls = globals()['Solution']
            sol_instance = sol_cls()
            def_methods = [
                name for name, val in sol_cls.__dict__.items()
                if not name.startswith('_') and callable(val)
            ]
            if not def_methods:
                def_methods = [m for m in dir(sol_instance) if not m.startswith('_') and callable(getattr(sol_instance, m))]
            chosen_name = def_methods[0]
            if len(def_methods) > 1:
                for mname in def_methods:
                    fn = getattr(sol_cls, mname, None)
                    code_obj = getattr(fn, '__code__', None)
                    if code_obj is not None and (code_obj.co_argcount - 1) == len(args):
                        chosen_name = mname
                        break
            method = getattr(sol_instance, chosen_name)

            if BASE_SLUG in ("remove-duplicates-from-sorted-array", "remove-element"):
                nums = list(args[0])
                k = method(nums, *args[1:])
                call_result = nums[:k] if isinstance(k, int) and k >= 0 else []

            elif BASE_SLUG == "merge-sorted-array":
                nums1 = list(args[0])
                method(nums1, args[1], list(args[2]), args[3])
                call_result = nums1

            elif BASE_SLUG in ("next-permutation", "move-zeroes", "sort-colors", "wiggle-sort-ii"):
                nums = list(args[0])
                method(nums)
                call_result = nums

            elif BASE_SLUG == "rotate-image":
                matrix = [list(r) for r in args[0]]
                method(matrix)
                call_result = matrix

            elif BASE_SLUG == "merge-two-sorted-lists":
                res_node = method(build_list(args[0]), build_list(args[1]))
                call_result = list_to_array(res_node)

            elif BASE_SLUG == "intersection-of-two-linked-lists":
                intersect_val, list_a, list_b, skip_a, skip_b = args
                shared_head = build_list(list_a[skip_a:]) if intersect_val != 0 else None
                head_a = build_list(list_a[:skip_a])
                if head_a:
                    cur = head_a
                    while cur.next: cur = cur.next
                    cur.next = shared_head
                else:
                    head_a = shared_head
                head_b = build_list(list_b[:skip_b])
                if head_b:
                    cur = head_b
                    while cur.next: cur = cur.next
                    cur.next = shared_head
                else:
                    head_b = shared_head
                res_node = method(head_a, head_b)
                if res_node is None:
                    call_result = "null"
                elif res_node is shared_head:
                    call_result = str(res_node.val)
                else:
                    call_result = "wrong_node_reference"

            elif BASE_SLUG in ("palindrome-linked-list", "partition-list", "reverse-linked-list-ii", "sort-list"):
                head = build_list(args[0])
                res = method(head, *args[1:])
                call_result = res if BASE_SLUG == "palindrome-linked-list" else list_to_array(res)

            elif BASE_SLUG == "merge-k-sorted-lists":
                node_lists = [build_list(lst) for lst in args[0]]
                res = method(node_lists)
                call_result = list_to_array(res)

            elif BASE_SLUG == "linked-list-cycle-ii":
                vals, pos = args[0], args[1]
                nodes = [ListNode(v) for v in vals]
                for i in range(len(nodes) - 1):
                    nodes[i].next = nodes[i + 1]
                if pos >= 0 and nodes:
                    nodes[-1].next = nodes[pos]
                head = nodes[0] if nodes else None
                res_node = method(head)
                if res_node is None:
                    call_result = -1
                else:
                    call_result = next((i for i, n in enumerate(nodes) if n is res_node), -999)

            elif BASE_SLUG == "invert-binary-tree":
                call_result = tree_to_list(method(build_tree_from_list(args[0])))

            elif BASE_SLUG in ("sum-root-to-leaf-numbers", "kth-smallest-element-in-a-bst"):
                call_result = method(build_tree_from_list(args[0]), *args[1:])

            elif BASE_SLUG == "clone-graph":
                start_node, orig_nodes = build_graph(args[0])
                call_result = graph_to_adj(method(start_node), orig_nodes)

            elif BASE_SLUG == "all-nodes-distance-k-in-binary-tree":
                root = build_tree_from_list(args[0])
                target_node = find_tree_node(root, args[1])
                call_result = method(root, target_node, args[2])

            elif BASE_SLUG == "flatten-binary-tree-to-linked-list":
                root = build_tree_from_list(args[0])
                method(root)
                flat = []
                cur = root
                valid_chain = True
                steps = 0
                while cur and steps < 5000:
                    if cur.left is not None:
                        valid_chain = False
                        break
                    flat.append(cur.val)
                    cur = cur.right
                    steps += 1
                call_result = flat if valid_chain else "invalid_left_pointer"

            else:
                call_result = method(*args)

        t_duration_ms = (time.perf_counter() - t_start) * 1000.0
        passed = compare_outputs(BASE_SLUG, call_result, expected_out, args)
        act_display = json.dumps(call_result) if isinstance(call_result, (list, dict, bool)) or call_result is None else str(call_result)

        results.append({{
            "input": tc_input_raw,
            "expected_output": str(expected_out),
            "actual_output": act_display,
            "passed": passed,
            "execution_time_ms": round(max(0.1, t_duration_ms), 2),
            "error": None if passed else "Output mismatch"
        }})
    except Exception as exc:
        t_duration_ms = (time.perf_counter() - t_start) * 1000.0
        results.append({{
            "input": tc_input_raw,
            "expected_output": str(expected_out),
            "actual_output": "",
            "passed": False,
            "execution_time_ms": round(t_duration_ms, 2),
            "error": f"{{type(exc).__name__}}: {{str(exc)}}"
        }})

print("__JSON_RESULT_START__")
print(json.dumps(results))
print("__JSON_RESULT_END__")
"""

    temp_file = None
    try:
        with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False, encoding='utf-8') as f:
            f.write(harness_code)
            temp_file = f.name

        start_time = time.perf_counter()
        process = subprocess.run(
            [sys.executable, temp_file],
            capture_output=True,
            text=True,
            timeout=timeout_seconds
        )
        total_time_ms = round((time.perf_counter() - start_time) * 1000.0, 2)

        stdout = process.stdout
        stderr = process.stderr

        if "__JSON_RESULT_START__" in stdout and "__JSON_RESULT_END__" in stdout:
            json_str = stdout.split("__JSON_RESULT_START__")[1].split("__JSON_RESULT_END__")[0].strip()
            test_results = json.loads(json_str)
            passed_count = sum(1 for r in test_results if r.get("passed"))
            status = "Accepted" if passed_count == len(test_results) else "Wrong Answer"
            return {
                "status": status,
                "passed_count": passed_count,
                "total_count": len(test_results),
                "execution_time_ms": total_time_ms,
                "memory_kb": 14200.0 + (passed_count * 80.0),
                "results": test_results,
                "stdout": stdout.split("__JSON_RESULT_START__")[0].strip(),
                "stderr": stderr
            }
        else:
            return _error_result("Runtime Error", test_cases, stderr or "Runtime execution failed", total_time_ms, 12000.0, stdout)
    except subprocess.TimeoutExpired:
        return _error_result("Time Limit Exceeded", test_cases, "Time Limit Exceeded (> 4000ms)", timeout_seconds * 1000.0, 32000.0)
    except Exception as e:
        return _error_result("Execution Error", test_cases, str(e))
    finally:
        if temp_file and os.path.exists(temp_file):
            try:
                os.remove(temp_file)
            except Exception:
                pass


def execute_javascript(
    code: str,
    test_cases: List[Dict[str, Any]],
    timeout_seconds: float = 3.0,
    problem_slug: str = ""
) -> Dict[str, Any]:
    node_path = shutil.which("node")
    if not node_path:
        return _error_result("Runtime Error", test_cases, "Node.js runtime not found in system PATH.")

    js_harness = f"""
const PROBLEM_SLUG = {json.dumps(problem_slug.lower())};
const BASE_SLUG = PROBLEM_SLUG.endsWith("-google")
    ? PROBLEM_SLUG.slice(0, -7)
    : (PROBLEM_SLUG.endsWith("-adobe") ? PROBLEM_SLUG.slice(0, -6) : PROBLEM_SLUG);
const testCases = {json.dumps(test_cases)};
const results = [];

function _Node(val, neighbors) {{
    this.val = (val === undefined ? 0 : val);
    this.neighbors = (neighbors === undefined ? [] : neighbors);
}}
const Node = _Node;

function buildGraph(adjList) {{
    if (!adjList || !adjList.length) return [null, new Set()];
    const nodes = adjList.map((_, i) => new _Node(i + 1));
    for (let i = 0; i < adjList.length; i++) {{
        nodes[i].neighbors = adjList[i].map(v => nodes[v - 1]);
    }}
    return [nodes[0], new Set(nodes)];
}}

function graphToAdj(clonedRoot, origSet) {{
    if (origSet.size === 0) return clonedRoot === null || clonedRoot === undefined ? [] : "invalid_non_empty_clone";
    if (!clonedRoot) return "invalid_null_clone";
    const visited = new Map();
    const q = [clonedRoot];
    while (q.length > 0) {{
        const cur = q.shift();
        if (origSet.has(cur)) return "shallow_copy_detected";
        if (visited.has(cur.val)) continue;
        visited.set(cur.val, (cur.neighbors || []).map(n => n.val));
        for (const n of (cur.neighbors || [])) {{
            if (!origSet.has(n) && !visited.has(n.val)) q.push(n);
        }}
    }}
    const res = [];
    for (let i = 1; i <= origSet.size; i++) res.push(visited.get(i) || []);
    return res;
}}

function TreeNode(val, left, right) {{
    this.val = (val === undefined ? 0 : val);
    this.left = (left === undefined ? null : left);
    this.right = (right === undefined ? null : right);
}}

function buildTree(list) {{
    if (!list || list.length === 0) return null;
    const root = new TreeNode(list[0]);
    const queue = [root];
    let i = 1;
    while (queue.length > 0 && i < list.length) {{
        const curr = queue.shift();
        if (i < list.length && list[i] !== null && list[i] !== undefined) {{
            curr.left = new TreeNode(list[i]);
            queue.push(curr.left);
        }}
        i++;
        if (i < list.length && list[i] !== null && list[i] !== undefined) {{
            curr.right = new TreeNode(list[i]);
            queue.push(curr.right);
        }}
        i++;
    }}
    return root;
}}

function findTreeNode(root, targetVal) {{
    if (!root) return null;
    if (root.val === targetVal) return root;
    return findTreeNode(root.left, targetVal) || findTreeNode(root.right, targetVal);
}}

function treeToList(root) {{
    if (!root) return [];
    const out = [];
    const q = [root];
    while (q.length > 0) {{
        const n = q.shift();
        if (!n) {{
            out.push(null);
        }} else {{
            out.push(n.val);
            q.push(n.left);
            q.push(n.right);
        }}
    }}
    while (out.length > 0 && out[out.length - 1] === null) out.pop();
    return out;
}}

function ListNode(val, next) {{
    this.val = (val === undefined ? 0 : val);
    this.next = (next === undefined ? null : next);
}}

function buildList(arr) {{
    if (!arr || !arr.length) return null;
    const head = new ListNode(arr[0]);
    let curr = head;
    for (let i = 1; i < arr.length; i++) {{
        curr.next = new ListNode(arr[i]);
        curr = curr.next;
    }}
    return head;
}}

function listToArray(node) {{
    const res = [];
    let curr = node;
    let steps = 0;
    while (curr && steps < 10000) {{
        res.push(curr.val);
        curr = curr.next;
        steps++;
    }}
    return res;
}}

// User solution
{code}

const FN_MAP = {{
    "remove-duplicates-from-sorted-array": () => typeof removeDuplicates === "function" ? removeDuplicates : null,
    "merge-sorted-array": () => typeof merge === "function" ? merge : null,
    "pascals-triangle": () => typeof generate === "function" ? generate : null,
    "missing-number": () => typeof missingNumber === "function" ? missingNumber : null,
    "merge-two-sorted-lists": () => typeof mergeTwoLists === "function" ? mergeTwoLists : null,
    "intersection-of-two-linked-lists": () => typeof getIntersectionNode === "function" ? getIntersectionNode : null,
    "palindrome-linked-list": () => typeof isPalindrome === "function" ? isPalindrome : null,
    "last-stone-weight": () => typeof lastStoneWeight === "function" ? lastStoneWeight : null,
    "partition-list": () => typeof partition === "function" ? partition : null,
    "sum-of-subarray-ranges": () => typeof subArrayRanges === "function" ? subArrayRanges : null,
    "car-pooling": () => typeof carPooling === "function" ? carPooling : null,
    "find-k-closest-elements": () => typeof findClosestElements === "function" ? findClosestElements : null,
    "kth-largest-element-in-an-array": () => typeof findKthLargest === "function" ? findKthLargest : null,
    "meeting-rooms-ii": () => typeof minMeetingRooms === "function" ? minMeetingRooms : null,
    "group-anagrams": () => typeof groupAnagrams === "function" ? groupAnagrams : null,
    "all-nodes-distance-k-in-binary-tree": () => typeof distanceK === "function" ? distanceK : null,
    "flatten-binary-tree-to-linked-list": () => typeof flatten === "function" ? flatten : null,
    "minimum-number-of-swaps-to-make-the-string-balanced": () => typeof minSwaps === "function" ? minSwaps : null,
    "rotting-oranges": () => typeof orangesRotting === "function" ? orangesRotting : null,
    "number-of-islands": () => typeof numIslands === "function" ? numIslands : null,
    "course-schedule": () => typeof canFinish === "function" ? canFinish : null,
    "longest-palindromic-substring": () => typeof longestPalindrome === "function" ? longestPalindrome : null,
    "find-good-days-to-rob-the-bank": () => typeof goodDaysToRobBank === "function" ? goodDaysToRobBank : null,
    "jump-game": () => typeof canJump === "function" ? canJump : null,
    "unique-paths": () => typeof uniquePaths === "function" ? uniquePaths : null,
    "find-k-th-smallest-pair-distance": () => typeof smallestDistancePair === "function" ? smallestDistancePair : null,
    "median-of-two-sorted-arrays": () => typeof findMedianSortedArrays === "function" ? findMedianSortedArrays : null,
    "merge-k-sorted-lists": () => typeof mergeKLists === "function" ? mergeKLists : null,
    "race-car": () => typeof racecar === "function" ? racecar : null,
    "longest-valid-parentheses": () => typeof longestValidParentheses === "function" ? longestValidParentheses : null,
    "sign-of-the-product-of-an-array": () => typeof arraySign === "function" ? arraySign : null,
    "palindrome-number": () => typeof isPalindrome === "function" ? isPalindrome : null,
    "valid-palindrome": () => typeof isPalindrome === "function" ? isPalindrome : null,
    "defanging-an-ip-address": () => typeof defangIPaddr === "function" ? defangIPaddr : null,
    "number-of-substrings-with-only-1s": () => typeof numSub === "function" ? numSub : null,
    "next-permutation": () => typeof nextPermutation === "function" ? nextPermutation : null,
    "linked-list-cycle-ii": () => typeof detectCycle === "function" ? detectCycle : null,
    "number-of-1-bits": () => typeof hammingWeight === "function" ? hammingWeight : null,
    "reverse-linked-list-ii": () => typeof reverseBetween === "function" ? reverseBetween : null,
    "generate-parentheses": () => typeof generateParenthesis === "function" ? generateParenthesis : null,
    "longest-balanced-substring-i": () => typeof longestBalanced === "function" ? longestBalanced : null,
    "validate-stack-sequences": () => typeof validateStackSequences === "function" ? validateStackSequences : null,
    "reorganize-string": () => typeof reorganizeString === "function" ? reorganizeString : null,
    "longest-increasing-subsequence-ii": () => typeof lengthOfLIS === "function" ? lengthOfLIS : null,
    // Google additions
    "invert-binary-tree": () => typeof invertTree === "function" ? invertTree : null,
    "longest-common-prefix": () => typeof longestCommonPrefix === "function" ? longestCommonPrefix : null,
    "greatest-common-divisor-of-strings": () => typeof gcdOfStrings === "function" ? gcdOfStrings : null,
    "climbing-stairs": () => typeof climbStairs === "function" ? climbStairs : null,
    "palindrome-partitioning": () => typeof partition === "function" ? partition : null,
    "rotate-image": () => typeof rotate === "function" ? rotate : null,
    "merge-intervals": () => typeof merge === "function" ? merge : null,
    "word-search": () => typeof exist === "function" ? exist : null,
    "sum-root-to-leaf-numbers": () => typeof sumNumbers === "function" ? sumNumbers : null,
    "clone-graph": () => typeof cloneGraph === "function" ? cloneGraph : null,
    "sort-list": () => typeof sortList === "function" ? sortList : null,
    "longest-consecutive-sequence": () => typeof longestConsecutive === "function" ? longestConsecutive : null,
    "longest-increasing-path-in-a-matrix": () => typeof longestIncreasingPath === "function" ? longestIncreasingPath : null,
    "string-to-integer-atoi": () => typeof myAtoi === "function" ? myAtoi : null,
    "kth-smallest-element-in-a-bst": () => typeof kthSmallest === "function" ? kthSmallest : null,
    "largest-rectangle-in-histogram": () => typeof largestRectangleArea === "function" ? largestRectangleArea : null,
    "maximal-rectangle": () => typeof maximalRectangle === "function" ? maximalRectangle : null,
    "find-the-shortest-superstring": () => typeof shortestSuperstring === "function" ? shortestSuperstring : null,
    "wildcard-matching": () => typeof isMatch === "function" ? isMatch : null,
    // Atlassian additions
    "single-number": () => typeof singleNumber === "function" ? singleNumber : null,
    "arranging-coins": () => typeof arrangeCoins === "function" ? arrangeCoins : null,
    "finding-the-users-active-minutes": () => typeof findingUsersActiveMinutes === "function" ? findingUsersActiveMinutes : null,
    "find-the-city-with-the-smallest-number-of-neighbors-at-a-threshold-distance": () => typeof findTheCity === "function" ? findTheCity : null,
    "shortest-bridge": () => typeof shortestBridge === "function" ? shortestBridge : null,
    "rank-teams-by-votes": () => typeof rankTeams === "function" ? rankTeams : null,
    "top-k-frequent-words": () => typeof topKFrequent === "function" ? topKFrequent : null,
    "maximum-number-of-occurrences-of-a-substring": () => typeof maxFreq === "function" ? maxFreq : null,
    "find-minimum-in-rotated-sorted-array": () => typeof findMin === "function" ? findMin : null,
    "unique-paths-ii": () => typeof uniquePathsWithObstacles === "function" ? uniquePathsWithObstacles : null,
    "smallest-missing-non-negative-integer-after-operations": () => typeof findSmallestInteger === "function" ? findSmallestInteger : null,
    "maximum-profit-in-job-scheduling": () => typeof jobScheduling === "function" ? jobScheduling : null,
    "sliding-window-maximum": () => typeof maxSlidingWindow === "function" ? maxSlidingWindow : null,
    "minimum-time-to-visit-a-cell-in-a-grid": () => typeof minimumTime === "function" ? minimumTime : null,
    "number-of-ways-to-form-a-target-string-given-a-dictionary": () => typeof numWays === "function" ? numWays : null,
    "count-palindromic-subsequences": () => typeof countPalindromes === "function" ? countPalindromes : null,
    "count-vowels-permutation": () => typeof countVowelPermutation === "function" ? countVowelPermutation : null,
    "consecutive-numbers-sum": () => typeof consecutiveNumbersSum === "function" ? consecutiveNumbersSum : null,
    // Goldman Sachs additions
    "first-unique-character-in-a-string": () => typeof firstUniqChar === "function" ? firstUniqChar : null,
    "find-pivot-index": () => typeof pivotIndex === "function" ? pivotIndex : null,
    "power-of-three": () => typeof isPowerOfThree === "function" ? isPowerOfThree : null,
    "move-zeroes": () => typeof moveZeroes === "function" ? moveZeroes : null,
    "robot-return-to-origin": () => typeof judgeCircle === "function" ? judgeCircle : null,
    "k-diff-pairs-in-an-array": () => typeof findPairs === "function" ? findPairs : null,
    "beautiful-arrangement": () => typeof countArrangement === "function" ? countArrangement : null,
    "minimum-area-rectangle": () => typeof minAreaRect === "function" ? minAreaRect : null,
    "gas-station": () => typeof canCompleteCircuit === "function" ? canCompleteCircuit : null,
    "minimum-path-sum": () => typeof minPathSum === "function" ? minPathSum : null,
    "product-of-array-except-self": () => typeof productExceptSelf === "function" ? productExceptSelf : null,
    "minimum-window-substring": () => typeof minWindow === "function" ? minWindow : null,
    "count-number-of-teams": () => typeof numTeams === "function" ? numTeams : null,
    "robot-bounded-in-circle": () => typeof isRobotBounded === "function" ? isRobotBounded : null,
    "spiral-matrix": () => typeof spiralOrder === "function" ? spiralOrder : null,
    "longest-word-in-dictionary-through-deleting": () => typeof findLongestWord === "function" ? findLongestWord : null,
    "knight-probability-in-chessboard": () => typeof knightProbability === "function" ? knightProbability : null,
    "fraction-to-recurring-decimal": () => typeof fractionToDecimal === "function" ? fractionToDecimal : null,
    "shortest-subarray-with-sum-at-least-k": () => typeof shortestSubarray === "function" ? shortestSubarray : null,
    "reaching-points": () => typeof reachingPoints === "function" ? reachingPoints : null,
    "last-substring-in-lexicographical-order": () => typeof lastSubstring === "function" ? lastSubstring : null,
    "super-egg-drop": () => typeof superEggDrop === "function" ? superEggDrop : null,
    // Adobe additions
    "baseball-game": () => typeof calPoints === "function" ? calPoints : null,
    "shortest-distance-to-a-character": () => typeof shortestToChar === "function" ? shortestToChar : null,
    "to-lower-case": () => typeof toLowerCase === "function" ? toLowerCase : null,
    "toeplitz-matrix": () => typeof isToeplitzMatrix === "function" ? isToeplitzMatrix : null,
    "reverse-string-ii": () => typeof reverseStr === "function" ? reverseStr : null,
    "minimum-index-sum-of-two-lists": () => typeof findRestaurant === "function" ? findRestaurant : null,
    "remove-element": () => typeof removeElement === "function" ? removeElement : null,
    "length-of-last-word": () => typeof lengthOfLastWord === "function" ? lengthOfLastWord : null,
    "subsets": () => typeof subsets === "function" ? subsets : null,
    "sum-of-square-numbers": () => typeof judgeSquareSum === "function" ? judgeSquareSum : null,
    "equal-row-and-column-pairs": () => typeof equalPairs === "function" ? equalPairs : null,
    "number-of-laser-beams-in-a-bank": () => typeof numberOfBeams === "function" ? numberOfBeams : null,
    "determine-if-two-strings-are-close": () => typeof closeStrings === "function" ? closeStrings : null,
    "check-if-a-string-can-break-another-string": () => typeof checkIfCanBreak === "function" ? checkIfCanBreak : null,
    "wiggle-sort-ii": () => typeof wiggleSort === "function" ? wiggleSort : null,
    "minimize-maximum-pair-sum-in-array": () => typeof minPairSum === "function" ? minPairSum : null,
    "triangle": () => typeof minimumTotal === "function" ? minimumTotal : null,
    "maximum-area-of-a-piece-of-cake-after-horizontal-and-vertical-cuts": () => typeof maxArea === "function" ? maxArea : null,
    "sort-colors": () => typeof sortColors === "function" ? sortColors : null,
    "search-a-2d-matrix": () => typeof searchMatrix === "function" ? searchMatrix : null,
    "sum-in-a-matrix": () => typeof matrixSum === "function" ? matrixSum : null,
    "valid-sudoku": () => typeof isValidSudoku === "function" ? isValidSudoku : null,
    "maximum-bags-with-full-capacity-of-rocks": () => typeof maximumBags === "function" ? maximumBags : null,
    "reducing-dishes": () => typeof maxSatisfaction === "function" ? maxSatisfaction : null,
    "unique-paths-iii": () => typeof uniquePathsIII === "function" ? uniquePathsIII : null,
    "first-missing-positive": () => typeof firstMissingPositive === "function" ? firstMissingPositive : null,
    "palindrome-partitioning-ii": () => typeof minCut === "function" ? minCut : null,
}};

function compareOutputs(slug, actual, expectedStr, args) {{
    if (slug === "longest-palindromic-substring") {{
        const s = args[0] || "";
        if (typeof actual !== "string") return false;
        const rev = actual.split("").reverse().join("");
        return actual === rev && s.includes(actual) && actual.length === expectedStr.length;
    }}
    if (slug === "reorganize-string") {{
        const s = args[0] || "";
        if (expectedStr === "") return actual === "";
        if (typeof actual !== "string") return false;
        if (actual.split("").sort().join("") !== s.split("").sort().join("")) return false;
        for (let i = 0; i + 1 < actual.length; i++) {{
            if (actual[i] === actual[i + 1]) return false;
        }}
        return true;
    }}
    if (slug === "group-anagrams") {{
        try {{
            const expVal = JSON.parse(expectedStr);
            if (!Array.isArray(actual) || !Array.isArray(expVal)) return false;
            const normA = actual.map(g => [...g].sort()).sort((a, b) => JSON.stringify(a).localeCompare(JSON.stringify(b)));
            const normE = expVal.map(g => [...g].sort()).sort((a, b) => JSON.stringify(a).localeCompare(JSON.stringify(b)));
            return JSON.stringify(normA) === JSON.stringify(normE);
        }} catch (e) {{ return false; }}
    }}
    if (slug === "find-the-shortest-superstring") {{
        const words = args[0] || [];
        if (typeof actual !== "string") return false;
        return actual.length === expectedStr.length && words.every(w => actual.includes(w));
    }}
    if (slug === "wiggle-sort-ii") {{
        const orig = [...(args[0] || [])].sort((a, b) => a - b);
        if (!Array.isArray(actual) || JSON.stringify([...actual].sort((a, b) => a - b)) !== JSON.stringify(orig)) return false;
        for (let i = 0; i + 1 < actual.length; i++) {{
            if (i % 2 === 0 && !(actual[i] < actual[i + 1])) return false;
            if (i % 2 === 1 && !(actual[i] > actual[i + 1])) return false;
        }}
        return true;
    }}
    if (slug === "subsets") {{
        try {{
            const expVal = JSON.parse(expectedStr);
            if (!Array.isArray(actual) || !Array.isArray(expVal)) return false;
            const normA = actual.map(g => [...g].sort((a, b) => a - b)).sort((a, b) => JSON.stringify(a).localeCompare(JSON.stringify(b)));
            const normE = expVal.map(g => [...g].sort((a, b) => a - b)).sort((a, b) => JSON.stringify(a).localeCompare(JSON.stringify(b)));
            return JSON.stringify(normA) === JSON.stringify(normE);
        }} catch (e) {{ return false; }}
    }}
    if (["generate-parentheses", "all-nodes-distance-k-in-binary-tree", "find-good-days-to-rob-the-bank", "palindrome-partitioning", "minimum-index-sum-of-two-lists", "remove-element"].includes(slug)) {{
        try {{
            const expVal = JSON.parse(expectedStr);
            if (!Array.isArray(actual) || !Array.isArray(expVal)) return false;
            return JSON.stringify([...actual].sort()) === JSON.stringify([...expVal].sort());
        }} catch (e) {{ return false; }}
    }}
    if (typeof actual === "number" && expectedStr.includes(".") && !expectedStr.startsWith("[")) {{
        return Math.abs(actual - Number(expectedStr)) < 1e-5;
    }}
    if (typeof actual === "boolean") {{
        return String(actual).toLowerCase() === expectedStr.toLowerCase();
    }}
    if (String(actual) === expectedStr) return true;
    try {{
        const parsedExp = JSON.parse(expectedStr);
        if (Array.isArray(actual) && Array.isArray(parsedExp) && actual.length === parsedExp.length) {{
            return actual.every((v, idx) => {{
                const e = parsedExp[idx];
                if (typeof v === "number" && typeof e === "number") return Math.abs(v - e) < 1e-5;
                return JSON.stringify(v) === JSON.stringify(e);
            }});
        }}
        return JSON.stringify(actual) === JSON.stringify(parsedExp);
    }} catch (e) {{
        return false;
    }}
}}

for (const tc of testCases) {{
    const start = process.hrtime.bigint();
    try {{
        let args = JSON.parse(tc.input);
        if (!Array.isArray(args)) args = [args];
        let actual = null;

        const CLASS_SLUGS = new Set([
            "lru-cache",
            "find-median-from-data-stream",
            "logger-rate-limiter",
            "design-a-stack-with-increment-operation",
            "design-hit-counter",
            "design-file-system",
            "online-election",
        ]);
        const CLASS_MAP = {{
            "LRUCache": () => typeof LRUCache !== "undefined" ? LRUCache : null,
            "MedianFinder": () => typeof MedianFinder !== "undefined" ? MedianFinder : null,
            "Logger": () => typeof Logger !== "undefined" ? Logger : null,
            "CustomStack": () => typeof CustomStack !== "undefined" ? CustomStack : null,
            "HitCounter": () => typeof HitCounter !== "undefined" ? HitCounter : null,
            "FileSystem": () => typeof FileSystem !== "undefined" ? FileSystem : null,
            "TopVotedCandidate": () => typeof TopVotedCandidate !== "undefined" ? TopVotedCandidate : null,
        }};

        if (CLASS_SLUGS.has(BASE_SLUG)) {{
            const [ops, opArgs] = args;
            const ctorGetter = CLASS_MAP[ops[0]];
            const Ctor = ctorGetter ? ctorGetter() : null;
            if (!Ctor) throw new Error("Expected class constructor not found");
            const obj = new Ctor(...opArgs[0]);
            const seq = [null];
            for (let i = 1; i < ops.length; i++) {{
                const r = obj[ops[i]](...opArgs[i]);
                seq.push(r === undefined ? null : r);
            }}
            actual = seq;
        }} else {{
            const fnGetter = FN_MAP[BASE_SLUG];
            const fn = fnGetter ? fnGetter() : null;
            if (!fn) throw new Error("Expected solution function not found");

            if (BASE_SLUG === "remove-duplicates-from-sorted-array" || BASE_SLUG === "remove-element") {{
                const nums = [...args[0]];
                const k = fn(nums, ...args.slice(1));
                actual = typeof k === "number" && k >= 0 ? nums.slice(0, k) : [];
            }} else if (BASE_SLUG === "merge-sorted-array") {{
                const nums1 = [...args[0]];
                fn(nums1, args[1], [...args[2]], args[3]);
                actual = nums1;
            }} else if (["next-permutation", "move-zeroes", "sort-colors", "wiggle-sort-ii"].includes(BASE_SLUG)) {{
                const nums = [...args[0]];
                fn(nums);
                actual = nums;
            }} else if (BASE_SLUG === "rotate-image") {{
                const matrix = args[0].map(r => [...r]);
                fn(matrix);
                actual = matrix;
            }} else if (BASE_SLUG === "merge-two-sorted-lists") {{
                actual = listToArray(fn(buildList(args[0]), buildList(args[1])));
            }} else if (BASE_SLUG === "intersection-of-two-linked-lists") {{
                const [intersectVal, listA, listB, skipA, skipB] = args;
                const sharedHead = intersectVal !== 0 ? buildList(listA.slice(skipA)) : null;
                let headA = buildList(listA.slice(0, skipA));
                if (headA) {{ let c = headA; while (c.next) c = c.next; c.next = sharedHead; }} else {{ headA = sharedHead; }}
                let headB = buildList(listB.slice(0, skipB));
                if (headB) {{ let c = headB; while (c.next) c = c.next; c.next = sharedHead; }} else {{ headB = sharedHead; }}
                const res = fn(headA, headB);
                if (res === null || res === undefined) actual = "null";
                else if (res === sharedHead) actual = String(res.val);
                else actual = "wrong_node_reference";
            }} else if (["palindrome-linked-list", "partition-list", "reverse-linked-list-ii", "sort-list"].includes(BASE_SLUG)) {{
                const res = fn(buildList(args[0]), ...args.slice(1));
                actual = BASE_SLUG === "palindrome-linked-list" ? res : listToArray(res);
            }} else if (BASE_SLUG === "merge-k-sorted-lists") {{
                actual = listToArray(fn(args[0].map(l => buildList(l))));
            }} else if (BASE_SLUG === "linked-list-cycle-ii") {{
                const [vals, pos] = args;
                const nodes = vals.map(v => new ListNode(v));
                for (let i = 0; i + 1 < nodes.length; i++) nodes[i].next = nodes[i + 1];
                if (pos >= 0 && nodes.length > 0) nodes[nodes.length - 1].next = nodes[pos];
                const res = fn(nodes[0] || null);
                actual = res ? nodes.indexOf(res) : -1;
            }} else if (BASE_SLUG === "invert-binary-tree") {{
                actual = treeToList(fn(buildTree(args[0])));
            }} else if (["sum-root-to-leaf-numbers", "kth-smallest-element-in-a-bst"].includes(BASE_SLUG)) {{
                actual = fn(buildTree(args[0]), ...args.slice(1));
            }} else if (BASE_SLUG === "clone-graph") {{
                const [startNode, origSet] = buildGraph(args[0]);
                actual = graphToAdj(fn(startNode), origSet);
            }} else if (BASE_SLUG === "all-nodes-distance-k-in-binary-tree") {{
                const root = buildTree(args[0]);
                actual = fn(root, findTreeNode(root, args[1]), args[2]);
            }} else if (BASE_SLUG === "flatten-binary-tree-to-linked-list") {{
                const root = buildTree(args[0]);
                fn(root);
                const flat = [];
                let cur = root;
                let valid = true;
                let steps = 0;
                while (cur && steps < 5000) {{
                    if (cur.left !== null) {{ valid = false; break; }}
                    flat.push(cur.val);
                    cur = cur.right;
                    steps++;
                }}
                actual = valid ? flat : "invalid_left_pointer";
            }} else {{
                actual = fn(...args);
            }}
        }}

        const durationMs = Number(process.hrtime.bigint() - start) / 1e6;
        const expectedStr = String(tc.expected_output).trim();
        const passed = compareOutputs(BASE_SLUG, actual, expectedStr, args);
        const actualDisplay = typeof actual === "string" ? actual : JSON.stringify(actual);

        results.push({{
            input: tc.input,
            expected_output: expectedStr,
            actual_output: actualDisplay,
            passed: passed,
            execution_time_ms: Number(durationMs.toFixed(2)),
            error: passed ? null : "Output mismatch"
        }});
    }} catch (err) {{
        const durationMs = Number(process.hrtime.bigint() - start) / 1e6;
        results.push({{
            input: tc.input,
            expected_output: String(tc.expected_output),
            actual_output: "",
            passed: false,
            execution_time_ms: Number(durationMs.toFixed(2)),
            error: String(err)
        }});
    }}
}}

console.log("__JSON_RESULT_START__");
console.log(JSON.stringify(results));
console.log("__JSON_RESULT_END__");
"""
    temp_file = None
    try:
        with tempfile.NamedTemporaryFile(mode='w', suffix='.js', delete=False, encoding='utf-8') as f:
            f.write(js_harness)
            temp_file = f.name

        start_time = time.perf_counter()
        process = subprocess.run(
            ['node', temp_file],
            capture_output=True,
            text=True,
            timeout=timeout_seconds
        )
        total_time_ms = round((time.perf_counter() - start_time) * 1000.0, 2)

        stdout = process.stdout
        stderr = process.stderr

        if "__JSON_RESULT_START__" in stdout and "__JSON_RESULT_END__" in stdout:
            json_str = stdout.split("__JSON_RESULT_START__")[1].split("__JSON_RESULT_END__")[0].strip()
            test_results = json.loads(json_str)
            passed_count = sum(1 for r in test_results if r.get("passed"))
            status = "Accepted" if passed_count == len(test_results) else "Wrong Answer"
            return {
                "status": status,
                "passed_count": passed_count,
                "total_count": len(test_results),
                "execution_time_ms": total_time_ms,
                "memory_kb": 22000.0,
                "results": test_results,
                "stdout": stdout.split("__JSON_RESULT_START__")[0].strip(),
                "stderr": stderr
            }
        else:
            return _error_result("Runtime Error", test_cases, stderr or "JavaScript execution error", total_time_ms, 18000.0, stdout)
    except subprocess.TimeoutExpired:
        return _error_result("Time Limit Exceeded", test_cases, "Time Limit Exceeded", timeout_seconds * 1000.0, 32000.0)
    except Exception as e:
        return _error_result("Execution Error", test_cases, str(e))
    finally:
        if temp_file and os.path.exists(temp_file):
            try:
                os.remove(temp_file)
            except Exception:
                pass


def execute_cpp(code: str, test_cases: List[Dict[str, Any]], timeout_seconds: float = 4.0, problem_slug: str = "") -> Dict[str, Any]:
    from .cpp_runner import execute_cpp_real
    return execute_cpp_real(code, test_cases, timeout_seconds=timeout_seconds, problem_slug=problem_slug)


def execute_java(code: str, test_cases: List[Dict[str, Any]], timeout_seconds: float = 5.0) -> Dict[str, Any]:
    javac_path = shutil.which("javac")
    java_path = shutil.which("java")
    if not javac_path or not java_path:
        return _error_result(
            "Compile Error",
            test_cases,
            "Java Development Kit (javac/java) is not installed on this host system. Please use Python 3 or C++."
        )
    return _error_result(
        "Compile Error",
        test_cases,
        "Java test execution driver is not configured; please use Python 3 or C++."
    )


def execute_code(language: str, code: str, test_cases: List[Dict[str, Any]], problem_slug: str = "") -> Dict[str, Any]:
    lang = language.lower().strip()
    if lang in ['python', 'py', 'python3']:
        return execute_python_sandboxed(code, test_cases, problem_slug=problem_slug)
    elif lang in ['cpp', 'c++', 'cc', 'cxx']:
        return execute_cpp(code, test_cases, problem_slug=problem_slug)
    elif lang in ['java']:
        return execute_java(code, test_cases)
    else:
        return _error_result("Compile Error", test_cases, f"Unsupported language: {language}. Supported: Python 3, C++, Java.")

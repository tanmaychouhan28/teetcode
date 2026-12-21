import ast
import re
from typing import Any, Dict, List


_COMPLEXITY_ORDER = {
    "o(1)": 1,
    "o(log n)": 2,
    "o(logn)": 2,
    "o(sqrt(n))": 3,
    "o(n)": 4,
    "o(m + n)": 4,
    "o(v + e)": 4,
    "o(n log n)": 5,
    "o(nlogn)": 5,
    "o(n log k)": 5,
    "o(m * n)": 6,
    "o(m*n)": 6,
    "o(n^2)": 6,
    "o(n2)": 6,
    "o(n^3)": 7,
    "o(2^n)": 8,
    "o(n!)": 9,
}


def _normalize_complexity(c: str) -> str:
    s = c.strip().lower()
    s = s.replace("²", "^2").replace("³", "^3")
    s = re.sub(r"\s+", " ", s)
    return s


def _complexity_rank(c: str) -> int:
    norm = _normalize_complexity(c)
    if norm in _COMPLEXITY_ORDER:
        return _COMPLEXITY_ORDER[norm]
    if "2^" in norm or "2**" in norm:
        return 8
    if "!" in norm:
        return 9
    if "^3" in norm:
        return 7
    if "^2" in norm or "* n" in norm or "*n" in norm:
        return 6
    if "log" in norm and "n" in norm:
        return 5
    if "log" in norm:
        return 2
    if "o(1)" in norm:
        return 1
    return 4


def _analyze_python(code: str) -> Dict[str, str]:
    try:
        tree = ast.parse(code)
    except SyntaxError:
        return {
            "time_complexity": "O(?)",
            "space_complexity": "O(?)",
            "reason": "Could not parse Python syntax for complexity analysis.",
        }

    max_loop_depth = 0
    has_sort = False
    has_heap = False
    has_halving_loop = False
    has_recursion = False
    max_recursive_calls = 0
    has_memo = "@lru_cache" in code or "@cache" in code or "memo" in code.lower()
    has_2d_alloc = False
    has_1d_alloc = False

    def visit_stmts(stmts: List[ast.stmt], loop_depth: int, current_fn: str) -> None:
        nonlocal max_loop_depth, has_sort, has_heap, has_halving_loop
        nonlocal has_recursion, max_recursive_calls, has_2d_alloc, has_1d_alloc

        for node in stmts:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                # Count recursive calls inside this function
                rec_calls = 0
                for sub in ast.walk(node):
                    if isinstance(sub, ast.Call):
                        if isinstance(sub.func, ast.Name) and sub.func.id == node.name:
                            rec_calls += 1
                        elif isinstance(sub.func, ast.Attribute) and sub.func.attr == node.name:
                            rec_calls += 1
                if rec_calls > 0:
                    has_recursion = True
                    max_recursive_calls = max(max_recursive_calls, rec_calls)
                visit_stmts(node.body, loop_depth, node.name)

            elif isinstance(node, ast.ClassDef):
                visit_stmts(node.body, loop_depth, current_fn)

            elif isinstance(node, (ast.For, ast.AsyncFor)):
                new_depth = loop_depth + 1
                max_loop_depth = max(max_loop_depth, new_depth)
                visit_stmts(node.body, new_depth, current_fn)
                visit_stmts(node.orelse, loop_depth, current_fn)

            elif isinstance(node, ast.While):
                new_depth = loop_depth + 1
                max_loop_depth = max(max_loop_depth, new_depth)
                while_src = ast.unparse(node) if hasattr(ast, "unparse") else ""
                if any(tok in while_src for tok in ("// 2", ">> 1", "*= 2", "/= 2", "mid")):
                    has_halving_loop = True
                visit_stmts(node.body, new_depth, current_fn)
                visit_stmts(node.orelse, loop_depth, current_fn)

            elif isinstance(node, ast.If):
                visit_stmts(node.body, loop_depth, current_fn)
                visit_stmts(node.orelse, loop_depth, current_fn)

            elif isinstance(node, ast.Try):
                visit_stmts(node.body, loop_depth, current_fn)
                visit_stmts(node.orelse, loop_depth, current_fn)
                visit_stmts(node.finalbody, loop_depth, current_fn)

            elif isinstance(node, ast.With):
                visit_stmts(node.body, loop_depth, current_fn)

            for sub in ast.walk(node):
                if isinstance(sub, ast.Call):
                    if isinstance(sub.func, ast.Name):
                        if sub.func.id == "sorted":
                            has_sort = True
                        elif sub.func.id in ("set", "dict", "list", "deque", "defaultdict", "Counter"):
                            has_1d_alloc = True
                    elif isinstance(sub.func, ast.Attribute):
                        if sub.func.attr == "sort":
                            has_sort = True
                        elif sub.func.attr in ("heapify", "heappush", "heappop"):
                            has_heap = True
                elif isinstance(sub, ast.ListComp):
                    if any(isinstance(elt, (ast.List, ast.ListComp)) for elt in ast.walk(sub.elt)):
                        has_2d_alloc = True
                    else:
                        has_1d_alloc = True
                elif isinstance(sub, (ast.DictComp, ast.SetComp, ast.Dict, ast.Set)):
                    has_1d_alloc = True

    visit_stmts(tree.body, 0, "")

    # Determine time complexity
    if has_recursion and max_recursive_calls >= 2 and not has_memo:
        time_c = "O(2^n)"
        reason = "Branching recursion without memoization detected."
    elif max_loop_depth >= 3:
        time_c = f"O(n^{max_loop_depth})"
        reason = f"Nested loops of depth {max_loop_depth} detected."
    elif max_loop_depth == 2:
        time_c = "O(n^2)"
        reason = "Nested loop (depth 2) detected."
    elif has_sort or (has_heap and max_loop_depth >= 1):
        time_c = "O(n log n)"
        reason = "Sorting or heap operations with linear traversal detected."
    elif max_loop_depth == 1:
        if has_halving_loop:
            time_c = "O(log n)"
            reason = "Binary-search / halving loop pattern detected."
        else:
            time_c = "O(n)"
            reason = "Single-pass loop detected."
    elif has_recursion:
        if has_halving_loop or "mid" in code:
            time_c = "O(log n)"
            reason = "Divide-and-conquer recursion detected."
        else:
            time_c = "O(n)"
            reason = "Linear recursion detected."
    else:
        time_c = "O(1)"
        reason = "Constant-time operations without loops or recursion."

    # Determine space complexity
    if has_2d_alloc:
        space_c = "O(n^2)"
    elif has_1d_alloc or has_recursion:
        space_c = "O(n)"
    else:
        space_c = "O(1)"

    return {"time_complexity": time_c, "space_complexity": space_c, "reason": reason}


def _analyze_c_like(code: str, language: str) -> Dict[str, str]:
    # Strip comments and string literals
    cleaned = re.sub(r"//.*?$", "", code, flags=re.MULTILINE)
    cleaned = re.sub(r"/\*.*?\*/", "", cleaned, flags=re.DOTALL)
    cleaned = re.sub(r'"(?:\\.|[^"\\])*"', '""', cleaned)

    has_sort = bool(re.search(r"\b(?:sort|Arrays\.sort|Collections\.sort)\s*\(", cleaned))
    has_heap = bool(re.search(r"\b(?:priority_queue|PriorityQueue|make_heap|push_heap)\b", cleaned))
    has_halving = bool(re.search(r"(?:/=\s*2|>>=\s*1|\*\=\s*2|\bmid\s*=)", cleaned))
    has_2d_alloc = bool(re.search(r"(?:vector\s*<\s*vector\s*<|new\s+\w+\s*\[[^\]]+\]\s*\[)", cleaned))
    has_1d_alloc = bool(
        re.search(
            r"\b(?:vector|unordered_map|unordered_set|map|set|stack|queue|deque|HashMap|HashSet|ArrayList|LinkedList|TreeMap|TreeSet)\b|new\s+\w+\s*\[",
            cleaned,
        )
    )

    # Estimate loop nesting depth using brace tracking
    max_loop_depth = 0
    brace_depth = 0
    loop_brace_depths: List[int] = []
    tokens = re.finditer(r"(\b(?:for|while)\s*\(|\{|\})", cleaned)
    pending_loop = False
    for tok in tokens:
        t = tok.group(1)
        if t.startswith("for") or t.startswith("while"):
            pending_loop = True
        elif t == "{":
            brace_depth += 1
            if pending_loop:
                loop_brace_depths.append(brace_depth)
                max_loop_depth = max(max_loop_depth, len(loop_brace_depths))
                pending_loop = False
        elif t == "}":
            while loop_brace_depths and loop_brace_depths[-1] >= brace_depth:
                loop_brace_depths.pop()
            brace_depth = max(0, brace_depth - 1)

    if max_loop_depth >= 3:
        time_c = f"O(n^{max_loop_depth})"
        reason = f"Nested loops of depth {max_loop_depth} detected in {language.upper()}."
    elif max_loop_depth == 2:
        time_c = "O(n^2)"
        reason = f"Nested loop (depth 2) detected in {language.upper()}."
    elif has_sort or (has_heap and max_loop_depth >= 1):
        time_c = "O(n log n)"
        reason = "Sorting or heap-based operations detected."
    elif max_loop_depth == 1:
        if has_halving:
            time_c = "O(log n)"
            reason = "Binary-search / halving loop pattern detected."
        else:
            time_c = "O(n)"
            reason = "Single-pass loop detected."
    else:
        time_c = "O(1)"
        reason = "Constant-time operations without loops."

    if has_2d_alloc:
        space_c = "O(n^2)"
    elif has_1d_alloc:
        space_c = "O(n)"
    else:
        space_c = "O(1)"

    return {"time_complexity": time_c, "space_complexity": space_c, "reason": reason}


def analyze_submission_complexity(
    language: str,
    code: str,
    best_time_complexity: str = "O(n)",
    best_space_complexity: str = "O(n)",
) -> Dict[str, Any]:
    lang = language.lower().strip()
    if lang in ("python", "py", "python3"):
        analysis = _analyze_python(code)
    else:
        analysis = _analyze_c_like(code, lang)

    est_time = analysis["time_complexity"]
    est_space = analysis["space_complexity"]
    best_t = best_time_complexity or "O(n)"
    best_s = best_space_complexity or "O(n)"

    est_rank = _complexity_rank(est_time)
    best_rank = _complexity_rank(best_t)
    is_optimal = est_time != "O(?)" and est_rank <= best_rank

    return {
        "time_complexity": est_time,
        "space_complexity": est_space,
        "best_time_complexity": best_t,
        "best_space_complexity": best_s,
        "is_optimal": is_optimal,
        "reason": analysis["reason"],
    }

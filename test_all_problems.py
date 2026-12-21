import json
from backend.runner import execute_code
from backend.seed_data import seed_database, PROBLEMS_DATA

seed_database()
print(f"Seeded {len(PROBLEMS_DATA)} problems.")

for p in PROBLEMS_DATA:
    slug = p["slug"]
    test_cases = json.loads(p["test_cases"])
    starter = json.loads(p["starter_code"])

    # 1. Python starter must NOT pass
    res_py_starter = execute_code("python", starter["python"], test_cases, problem_slug=slug)
    assert res_py_starter["status"] != "Accepted", f"Python starter unexpectedly passed for {slug}: {res_py_starter}"

    # 2. JS starter must NOT pass
    res_js_starter = execute_code("javascript", starter["javascript"], test_cases, problem_slug=slug)
    assert res_js_starter["status"] != "Accepted", f"JS starter unexpectedly passed for {slug}: {res_js_starter}"

    # 3. Python solution (Hint level 5) MUST pass all test cases
    hints = json.loads(p["hints"])
    sol_code = next(h["content"] for h in hints if h["level"] == 5)
    res_py_sol = execute_code("python", sol_code, test_cases, problem_slug=slug)
    assert res_py_sol["status"] == "Accepted", f"Python solution FAILED for {slug}: {res_py_sol}"
    assert res_py_sol["passed_count"] == len(test_cases), f"Partial pass for {slug}: {res_py_sol}"
    print(f"  OK #{p['leetcode_id']:4d} [{p['company']:9s} | {p['difficulty']:6s}] {p['title']}")

print(f"\n>>> ALL {len(PROBLEMS_DATA)} PROBLEMS VERIFIED! <<<")

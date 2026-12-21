import json
from typing import List, Dict, Any


def make_problem(
    leetcode_id: int,
    company: str,
    slug: str,
    title: str,
    difficulty: str,
    topics: List[str],
    description: str,
    constraints: List[str],
    examples: List[Dict[str, Any]],
    starter_code: Dict[str, str],
    test_cases: List[Dict[str, Any]],
    hints: List[str],
    solution_code_py: str,
    solution_explanation: str,
    optimal_time: str,
    optimal_space: str,
    estimated_time: str = "20 min",
    acceptance_rate: float = 55.0,
) -> Dict[str, Any]:
    """Build a normalized problem dictionary ready for SQLAlchemy Problem insertion."""
    tier_titles = [
        "Conceptual Direction",
        "Algorithm & Data Structure",
        "Step-by-Step Approach",
        "Edge Cases & Optimization",
    ]
    formatted_hints = []
    for idx, content in enumerate(hints[:4]):
        formatted_hints.append({
            "level": idx + 1,
            "title": tier_titles[idx] if idx < len(tier_titles) else f"Hint {idx + 1}",
            "content": content,
        })
    formatted_hints.append({
        "level": 5,
        "title": "Complete Solution",
        "content": solution_code_py.strip(),
    })

    normalized_cases = []
    for idx, tc in enumerate(test_cases):
        tc_in = tc.get("input", "")
        if isinstance(tc_in, dict):
            tc_in_str = json.dumps(list(tc_in.values()))
        elif isinstance(tc_in, list):
            tc_in_str = json.dumps(tc_in)
        else:
            tc_in_str = str(tc_in)

        tc_exp = tc.get("expected_output", "")
        tc_exp_str = tc_exp if isinstance(tc_exp, str) else json.dumps(tc_exp)
        normalized_cases.append({
            "input": tc_in_str,
            "expected_output": tc_exp_str,
            "is_hidden": tc.get("is_hidden", idx >= 2),
        })

    return {
        "leetcode_id": leetcode_id,
        "company": company,
        "slug": slug,
        "title": title,
        "difficulty": difficulty,
        "topics": json.dumps(topics),
        "description": description,
        "constraints": json.dumps(constraints),
        "examples": json.dumps(examples),
        "starter_code": json.dumps(starter_code),
        "test_cases": json.dumps(normalized_cases),
        "hints": json.dumps(formatted_hints),
        "solution_explanation": solution_explanation,
        "optimal_time_complexity": optimal_time,
        "optimal_space_complexity": optimal_space,
        "estimated_time": estimated_time,
        "acceptance_rate": acceptance_rate,
    }

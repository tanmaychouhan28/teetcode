import json
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import Problem, Submission, User
from ..schemas import ProblemListItem, ProblemDetail, PracticeGenerateRequest
from ..auth import get_current_user_optional

router = APIRouter(prefix="/api/problems", tags=["Problems"])

@router.get("", response_model=List[ProblemListItem])
def list_problems(
    company: Optional[str] = Query(None),
    topic: Optional[str] = Query(None),
    difficulty: Optional[str] = Query(None),
    status: Optional[str] = Query(None),
    search: Optional[str] = Query(None),
    sort: Optional[str] = Query("section"),
    deduplicate: bool = Query(False),
    db: Session = Depends(get_db),
    current_user: Optional[User] = Depends(get_current_user_optional)
):
    query = db.query(Problem)

    if company and company.lower() != "all":
        query = query.filter(Problem.company.ilike(company))

    if difficulty and difficulty.lower() != "all":
        query = query.filter(Problem.difficulty.ilike(difficulty))

    if topic and topic.lower() != "all":
        query = query.filter(Problem.topics.ilike(f"%{topic}%"))

    if search:
        s_clean = search.strip()
        if s_clean.isdigit():
            query = query.filter(
                (Problem.leetcode_id == int(s_clean)) |
                Problem.title.ilike(f"%{s_clean}%")
            )
        else:
            query = query.filter(
                Problem.title.ilike(f"%{s_clean}%") |
                Problem.description.ilike(f"%{s_clean}%") |
                Problem.topics.ilike(f"%{s_clean}%") |
                Problem.company.ilike(f"%{s_clean}%")
            )

    problems = query.order_by(Problem.section_order.asc(), Problem.id.asc()).all()

    if deduplicate:
        seen_lc_ids = set()
        deduped = []
        for p in problems:
            if p.leetcode_id not in seen_lc_ids:
                seen_lc_ids.add(p.leetcode_id)
                deduped.append(p)
        problems = deduped

    # Get user submission history for status calculation (propagate across shared LeetCode IDs)
    solved_problem_ids = set()
    attempted_problem_ids = set()
    solved_leetcode_ids = set()
    attempted_leetcode_ids = set()
    if current_user:
        id_to_lc = {p.id: p.leetcode_id for p in db.query(Problem.id, Problem.leetcode_id).all()}
        user_subs = db.query(Submission).filter(Submission.user_id == current_user.id).all()
        for sub in user_subs:
            attempted_problem_ids.add(sub.problem_id)
            if sub.problem_id in id_to_lc:
                attempted_leetcode_ids.add(id_to_lc[sub.problem_id])
            if sub.status == "Accepted":
                solved_problem_ids.add(sub.problem_id)
                if sub.problem_id in id_to_lc:
                    solved_leetcode_ids.add(id_to_lc[sub.problem_id])

    results = []
    for p in problems:
        is_solved = p.id in solved_problem_ids or p.leetcode_id in solved_leetcode_ids
        is_attempted = (p.id in attempted_problem_ids or p.leetcode_id in attempted_leetcode_ids) and not is_solved

        if status == "solved" and not is_solved:
            continue
        if status == "unsolved" and is_solved:
            continue
        if status == "attempted" and not is_attempted:
            continue

        try:
            t_list = json.loads(p.topics) if p.topics.startswith("[") else [t.strip() for t in p.topics.split(",")]
        except Exception:
            t_list = [p.topics]

        results.append(ProblemListItem(
            id=p.id,
            leetcode_id=p.leetcode_id,
            company=p.company,
            section_order=p.section_order,
            slug=p.slug,
            title=p.title,
            difficulty=p.difficulty,
            topics=t_list,
            estimated_time=p.estimated_time or "20 min",
            acceptance_rate=p.acceptance_rate or 60.0,
            is_solved=is_solved,
            is_attempted=is_attempted
        ))

    # Sorting
    if sort == "difficulty":
        diff_weight = {"Easy": 1, "Medium": 2, "Hard": 3}
        results.sort(key=lambda x: (diff_weight.get(x.difficulty, 2), x.section_order))
    elif sort == "leetcode_id":
        results.sort(key=lambda x: x.leetcode_id)
    elif sort == "most_attempted":
        results.sort(key=lambda x: x.acceptance_rate, reverse=True)

    return results

@router.get("/{slug_or_id}", response_model=ProblemDetail)
def get_problem(slug_or_id: str, db: Session = Depends(get_db)):
    if slug_or_id.isdigit():
        num = int(slug_or_id)
        problem = db.query(Problem).filter(Problem.id == num).first()
        if not problem:
            problem = db.query(Problem).filter(Problem.leetcode_id == num).first()
    else:
        problem = db.query(Problem).filter(Problem.slug == slug_or_id).first()

    if not problem:
        raise HTTPException(status_code=404, detail="Problem not found")

    try:
        t_list = json.loads(problem.topics) if problem.topics.startswith("[") else [t.strip() for t in problem.topics.split(",")]
    except Exception:
        t_list = [problem.topics]

    return ProblemDetail(
        id=problem.id,
        leetcode_id=problem.leetcode_id,
        company=problem.company,
        slug=problem.slug,
        title=problem.title,
        difficulty=problem.difficulty,
        topics=t_list,
        description=problem.description,
        constraints=json.loads(problem.constraints) if isinstance(problem.constraints, str) else [],
        examples=json.loads(problem.examples) if isinstance(problem.examples, str) else [],
        starter_code=json.loads(problem.starter_code) if isinstance(problem.starter_code, str) else {},
        test_cases=json.loads(problem.test_cases) if isinstance(problem.test_cases, str) else [],
        hints=json.loads(problem.hints) if isinstance(problem.hints, str) else [],
        solution_explanation=problem.solution_explanation,
        optimal_time_complexity=problem.optimal_time_complexity or "O(n)",
        optimal_space_complexity=problem.optimal_space_complexity or "O(n)",
        estimated_time=problem.estimated_time or "20 min"
    )

@router.post("/generate-set")
def generate_practice_set(req: PracticeGenerateRequest, db: Session = Depends(get_db)):
    # AI Practice generation based on user weaknesses
    query = db.query(Problem)
    if req.topic.lower() != "all":
        query = query.filter(Problem.topics.ilike(f"%{req.topic}%"))
    if req.difficulty.lower() != "all":
        query = query.filter(Problem.difficulty.ilike(req.difficulty))
    
    problems = query.limit(req.count).all()
    if not problems:
        problems = db.query(Problem).limit(req.count).all()

    return {
        "set_id": f"pset-{req.topic.lower()}-{req.difficulty.lower()}",
        "title": f"Custom Practice Set: {req.topic} ({req.difficulty})",
        "goal": req.goal,
        "problems": [
            {
                "id": p.id,
                "slug": p.slug,
                "title": p.title,
                "difficulty": p.difficulty,
                "topics": json.loads(p.topics) if p.topics.startswith("[") else [p.topics],
                "estimated_time": p.estimated_time
            } for p in problems
        ],
        "ai_rationale": f"Curated {len(problems)} problems targeting {req.topic} logic patterns, boundary state handling, and complexity optimization for {req.goal}."
    }

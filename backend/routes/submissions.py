import datetime
import json
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import Problem, Submission, User
from ..schemas import CodeRunRequest, CodeRunResponse, SubmissionCreate
from ..runner import execute_code
from ..complexity import analyze_submission_complexity
from ..auth import get_current_user

router = APIRouter(prefix="/api/code", tags=["Code Execution & Submissions"])

@router.post("/run", response_model=CodeRunResponse)
def run_code(req: CodeRunRequest, db: Session = Depends(get_db)):
    problem = db.query(Problem).filter(Problem.id == req.problem_id).first()
    if not problem:
        raise HTTPException(status_code=404, detail="Problem not found")

    raw_test_cases = json.loads(problem.test_cases) if isinstance(problem.test_cases, str) else []
    
    # If custom test case provided, append or use it
    if req.custom_testcase and req.custom_testcase.strip():
        test_cases = [{
            "input": req.custom_testcase.strip(),
            "expected_output": "Custom Run",
            "is_hidden": False
        }]
    else:
        # Run on public visible test cases
        test_cases = [tc for tc in raw_test_cases if not tc.get("is_hidden", False)]
        if not test_cases:
            test_cases = raw_test_cases

    res = execute_code(req.language, req.code, test_cases, problem_slug=problem.slug)
    return CodeRunResponse(**res)

@router.post("/submit")
def submit_code(
    req: SubmissionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    problem = db.query(Problem).filter(Problem.id == req.problem_id).first()
    if not problem:
        raise HTTPException(status_code=404, detail="Problem not found")

    # Run on all test cases (both public and hidden)
    all_test_cases = json.loads(problem.test_cases) if isinstance(problem.test_cases, str) else []
    exec_res = execute_code(req.language, req.code, all_test_cases, problem_slug=problem.slug)

    complexity_info = analyze_submission_complexity(
        req.language,
        req.code,
        best_time_complexity=problem.optimal_time_complexity or "O(n)",
        best_space_complexity=problem.optimal_space_complexity or "O(n)",
    )

    submission = Submission(
        user_id=current_user.id,
        problem_id=problem.id,
        language=req.language,
        code=req.code,
        status=exec_res.get("status", "Accepted"),
        passed_tests=exec_res.get("passed_count", 0),
        total_tests=exec_res.get("total_count", len(all_test_cases)),
        execution_time_ms=exec_res.get("execution_time_ms", 0.0),
        memory_kb=exec_res.get("memory_kb", 14200.0),
        ai_review=json.dumps(complexity_info)
    )
    db.add(submission)

    # Update per-account daily streak
    now = datetime.datetime.utcnow()
    today = now.date()
    last_date = current_user.last_active.date() if current_user.last_active else None
    if last_date is None:
        current_user.streak = 1
    elif last_date == today:
        if not current_user.streak:
            current_user.streak = 1
    elif (today - last_date).days == 1:
        current_user.streak = (current_user.streak or 0) + 1
    else:
        current_user.streak = 1
    current_user.last_active = now

    db.commit()
    db.refresh(submission)

    return {
        "submission_id": submission.id,
        "execution": exec_res,
        "complexity": complexity_info
    }

@router.get("/submissions/{problem_id}")
def get_submissions_for_problem(
    problem_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    subs = db.query(Submission).filter(
        Submission.problem_id == problem_id,
        Submission.user_id == current_user.id
    ).order_by(Submission.created_at.desc()).limit(20).all()

    return [
        {
            "id": s.id,
            "status": s.status,
            "language": s.language,
            "code": s.code,
            "passed_tests": s.passed_tests,
            "total_tests": s.total_tests,
            "execution_time_ms": s.execution_time_ms,
            "memory_kb": s.memory_kb,
            "created_at": s.created_at.isoformat() if s.created_at else "",
            "ai_review": json.loads(s.ai_review) if s.ai_review else None
        } for s in subs
    ]

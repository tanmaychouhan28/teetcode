import datetime
from collections import defaultdict
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from ..database import get_db
from ..models import User, Submission, Problem
from ..auth import get_current_user_optional

router = APIRouter(prefix="/api/analytics", tags=["Analytics & Progress"])

@router.get("")
def get_analytics(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user_optional)
):
    user_id = current_user.id if current_user else None

    # ── Submissions for this user (or all if no user) ──────────────────────
    sub_query = db.query(Submission)
    if user_id:
        sub_query = sub_query.filter(Submission.user_id == user_id)
    all_submissions = sub_query.all()

    accepted = [s for s in all_submissions if s.status == "Accepted"]

    # Unique problems solved (de-duplicate by problem_id)
    solved_problem_ids = set(s.problem_id for s in accepted)

    # ── Problems by difficulty ─────────────────────────────────────────────
    all_problems = db.query(Problem).all()
    total_easy   = sum(1 for p in all_problems if p.difficulty == "Easy")
    total_medium = sum(1 for p in all_problems if p.difficulty == "Medium")
    total_hard   = sum(1 for p in all_problems if p.difficulty == "Hard")

    solved_easy_ids   = {s.problem_id for s in accepted if db.query(Problem).filter(Problem.id == s.problem_id, Problem.difficulty == "Easy").first()}
    solved_medium_ids = {s.problem_id for s in accepted if db.query(Problem).filter(Problem.id == s.problem_id, Problem.difficulty == "Medium").first()}
    solved_hard_ids   = {s.problem_id for s in accepted if db.query(Problem).filter(Problem.id == s.problem_id, Problem.difficulty == "Hard").first()}

    solved_easy   = len(solved_easy_ids)
    solved_medium = len(solved_medium_ids)
    solved_hard   = len(solved_hard_ids)
    problems_solved = len(solved_problem_ids)

    # ── Accuracy: accepted / total attempts ────────────────────────────────
    total_attempts = len(all_submissions)
    accuracy = round((len(accepted) / total_attempts * 100), 1) if total_attempts > 0 else 0

    # ── Streak from user model ─────────────────────────────────────────────
    streak = 0
    if current_user:
        streak = current_user.streak or 0

    # ── Weekly velocity (last 8 weeks from real submission timestamps) ──────
    now = datetime.datetime.utcnow()
    velocity_history = []
    for week_offset in range(7, -1, -1):
        week_start = now - datetime.timedelta(weeks=week_offset + 1)
        week_end   = now - datetime.timedelta(weeks=week_offset)
        week_subs  = [s for s in all_submissions if week_start <= s.created_at < week_end]
        week_accepted = [s for s in week_subs if s.status == "Accepted"]
        week_acc_pct  = round(len(week_accepted) / len(week_subs) * 100, 1) if week_subs else 0
        label = f"Week {8 - week_offset}" if week_offset > 0 else "This Week"
        velocity_history.append({
            "week": label,
            "solved": len(set(s.problem_id for s in week_accepted)),
            "accuracy": week_acc_pct
        })

    # ── Topic breakdown from real submission data ──────────────────────────
    # Build a map: topic -> list of submission statuses
    topic_map = defaultdict(list)
    problem_cache = {p.id: p for p in all_problems}
    for s in all_submissions:
        prob = problem_cache.get(s.problem_id)
        if prob:
            import json
            try:
                topics = json.loads(prob.topics) if prob.topics.startswith("[") else [t.strip() for t in prob.topics.split(",")]
            except Exception:
                topics = [prob.topics]
            for topic in topics:
                topic_map[topic].append(s.status)

    topic_breakdown = []
    for topic, statuses in sorted(topic_map.items()):
        total_topic = len(statuses)
        accepted_topic = statuses.count("Accepted")
        acc_pct = round(accepted_topic / total_topic * 100, 1) if total_topic > 0 else 0
        if acc_pct >= 75:
            status_label = "Strong"
        elif acc_pct >= 55:
            status_label = "Proficient"
        elif acc_pct >= 30:
            status_label = "Needs Practice"
        else:
            status_label = "Critical Focus"
        topic_breakdown.append({
            "topic": topic,
            "accuracy": acc_pct,
            "solved": accepted_topic,
            "total": total_topic,
            "status": status_label
        })

    # Sort by accuracy ascending so weakest shows first
    topic_breakdown.sort(key=lambda x: x["accuracy"])
    weakest_topic = topic_breakdown[0]["topic"] if topic_breakdown else "N/A"

    # ── Difficulty distribution ────────────────────────────────────────────
    difficulty_distribution = {
        "easy":   {"solved": solved_easy,   "total": total_easy,   "percentage": round(solved_easy   / total_easy   * 100, 1) if total_easy   else 0},
        "medium": {"solved": solved_medium, "total": total_medium, "percentage": round(solved_medium / total_medium * 100, 1) if total_medium else 0},
        "hard":   {"solved": solved_hard,   "total": total_hard,   "percentage": round(solved_hard   / total_hard   * 100, 1) if total_hard   else 0},
    }

    # ── Active days this month ─────────────────────────────────────────────
    month_start = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    active_days = len(set(s.created_at.date() for s in all_submissions if s.created_at >= month_start))

    return {
        "summary": {
            "problems_solved": problems_solved,
            "current_streak": streak,
            "accuracy": accuracy,
            "weakest_topic": weakest_topic,
            "total_attempts": total_attempts,
            "active_days_this_month": active_days
        },
        "velocity_history": velocity_history,
        "topic_breakdown": topic_breakdown,
        "difficulty_distribution": difficulty_distribution,
    }

import datetime
import json
from collections import defaultdict
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import User, Submission, Problem
from ..auth import get_current_user

router = APIRouter(prefix="/api/analytics", tags=["Analytics & Progress"])

@router.get("")
def get_analytics(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    user_id = current_user.id

    # Submissions for this user
    all_submissions = db.query(Submission).filter(Submission.user_id == user_id).all()
    accepted = [s for s in all_submissions if s.status == "Accepted"]

    # Cache all problems in memory (avoid N+1 DB queries)
    all_problems = db.query(Problem).all()
    problem_cache = {p.id: p for p in all_problems}

    # Unique problems solved (deduplicated by leetcode_id for overall totals)
    solved_problem_ids = {s.problem_id for s in accepted if s.problem_id in problem_cache}
    solved_leetcode_ids = {problem_cache[pid].leetcode_id for pid in solved_problem_ids}

    unique_problems = {}
    for p in all_problems:
        if p.leetcode_id not in unique_problems:
            unique_problems[p.leetcode_id] = p

    unique_list = list(unique_problems.values())
    total_easy   = sum(1 for p in unique_list if p.difficulty == "Easy")
    total_medium = sum(1 for p in unique_list if p.difficulty == "Medium")
    total_hard   = sum(1 for p in unique_list if p.difficulty == "Hard")

    solved_easy   = sum(1 for p in unique_list if p.leetcode_id in solved_leetcode_ids and p.difficulty == "Easy")
    solved_medium = sum(1 for p in unique_list if p.leetcode_id in solved_leetcode_ids and p.difficulty == "Medium")
    solved_hard   = sum(1 for p in unique_list if p.leetcode_id in solved_leetcode_ids and p.difficulty == "Hard")
    problems_solved = len(solved_leetcode_ids)

    # Company breakdown across all 6 companies
    company_breakdown = {}
    for comp in ["Amazon", "Microsoft", "Google", "Atlassian", "Goldman Sachs", "Adobe"]:
        comp_probs = [p for p in all_problems if p.company == comp]
        comp_solved = [p for p in comp_probs if p.id in solved_problem_ids or p.leetcode_id in solved_leetcode_ids]
        company_breakdown[comp] = {
            "total": len(comp_probs),
            "solved": len(comp_solved),
            "easy": {
                "solved": sum(1 for p in comp_solved if p.difficulty == "Easy"),
                "total": sum(1 for p in comp_probs if p.difficulty == "Easy"),
            },
            "medium": {
                "solved": sum(1 for p in comp_solved if p.difficulty == "Medium"),
                "total": sum(1 for p in comp_probs if p.difficulty == "Medium"),
            },
            "hard": {
                "solved": sum(1 for p in comp_solved if p.difficulty == "Hard"),
                "total": sum(1 for p in comp_probs if p.difficulty == "Hard"),
            },
        }

    # Accuracy: accepted / total attempts
    total_attempts = len(all_submissions)
    accuracy = round((len(accepted) / total_attempts * 100), 1) if total_attempts > 0 else 0

    # Streak from user model (fallback to user 1 if guest)
    user_obj = current_user or db.query(User).filter(User.id == user_id).first()
    streak = (user_obj.streak or 0) if user_obj else 0

    # Weekly velocity (last 8 weeks)
    now = datetime.datetime.utcnow()
    velocity_history = []
    for week_offset in range(7, -1, -1):
        week_start = now - datetime.timedelta(weeks=week_offset + 1)
        week_end   = now - datetime.timedelta(weeks=week_offset)
        week_subs  = [s for s in all_submissions if s.created_at and week_start <= s.created_at < week_end]
        week_accepted = [s for s in week_subs if s.status == "Accepted"]
        week_acc_pct  = round(len(week_accepted) / len(week_subs) * 100, 1) if week_subs else 0
        label = f"Week {8 - week_offset}" if week_offset > 0 else "This Week"
        velocity_history.append({
            "week": label,
            "solved": len(set(s.problem_id for s in week_accepted)),
            "accuracy": week_acc_pct
        })

    # Topic breakdown from real submission data
    topic_map = defaultdict(list)
    for s in all_submissions:
        prob = problem_cache.get(s.problem_id)
        if prob:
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

    topic_breakdown.sort(key=lambda x: x["accuracy"])
    weakest_topic = topic_breakdown[0]["topic"] if topic_breakdown else "N/A"

    # Difficulty distribution
    difficulty_distribution = {
        "easy":   {"solved": solved_easy,   "total": total_easy,   "percentage": round(solved_easy   / total_easy   * 100, 1) if total_easy   else 0},
        "medium": {"solved": solved_medium, "total": total_medium, "percentage": round(solved_medium / total_medium * 100, 1) if total_medium else 0},
        "hard":   {"solved": solved_hard,   "total": total_hard,   "percentage": round(solved_hard   / total_hard   * 100, 1) if total_hard   else 0},
    }

    # Active days this month
    month_start = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    active_days = len(set(s.created_at.date() for s in all_submissions if s.created_at and s.created_at >= month_start))

    return {
        "summary": {
            "problems_solved": problems_solved,
            "total_problems": len(unique_list),
            "current_streak": streak,
            "accuracy": accuracy,
            "weakest_topic": weakest_topic,
            "total_attempts": total_attempts,
            "active_days_this_month": active_days
        },
        "company_breakdown": company_breakdown,
        "velocity_history": velocity_history,
        "topic_breakdown": topic_breakdown,
        "difficulty_distribution": difficulty_distribution,
    }

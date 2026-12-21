from sqlalchemy import inspect, text
from .database import SessionLocal, engine, Base
from .models import User, Problem, Submission
from .auth import get_password_hash
from .problems_amazon import AMAZON_PROBLEMS
from .problems_microsoft import MICROSOFT_PROBLEMS
from .problems_google import GOOGLE_PROBLEMS
from .problems_atlassian import ATLASSIAN_PROBLEMS
from .problems_goldman_sachs import GOLDMAN_SACHS_PROBLEMS
from .problems_adobe import ADOBE_PROBLEMS

ALL_COMPANY_PROBLEMS = (
    AMAZON_PROBLEMS
    + MICROSOFT_PROBLEMS
    + GOOGLE_PROBLEMS
    + ATLASSIAN_PROBLEMS
    + GOLDMAN_SACHS_PROBLEMS
    + ADOBE_PROBLEMS
)

PROBLEMS_DATA = []
for idx, item in enumerate(ALL_COMPANY_PROBLEMS):
    entry = dict(item)
    entry["section_order"] = idx
    PROBLEMS_DATA.append(entry)


def _ensure_problems_schema():
    inspector = inspect(engine)
    if "problems" in inspector.get_table_names():
        cols = {c["name"] for c in inspector.get_columns("problems")}
        required = {"leetcode_id", "company", "section_order"}
        if not required.issubset(cols):
            with engine.begin() as conn:
                conn.execute(text("DROP TABLE IF EXISTS submissions"))
                conn.execute(text("DROP TABLE IF EXISTS problems"))
    Base.metadata.create_all(bind=engine)


def seed_database():
    _ensure_problems_schema()
    db = SessionLocal()
    try:
        # Ensure single default user 'tanmay' exists
        user = db.query(User).filter(User.username == "tanmay").first()
        if not user:
            user = User(
                email="tanmay@example.com",
                username="tanmay",
                full_name="Tanmay",
                hashed_password=get_password_hash("password123"),
                streak=0,
            )
            db.add(user)
            db.commit()
            db.refresh(user)
        else:
            user.full_name = "Tanmay"
            sub_count = db.query(Submission).filter(Submission.user_id == user.id).count()
            if sub_count == 0 and user.streak == 14:
                user.streak = 0
                db.commit()

        target_slugs = {p["slug"] for p in PROBLEMS_DATA}

        # Remove any old problems not in the Amazon / Microsoft catalog (and their submissions)
        obsolete_problems = db.query(Problem).filter(~Problem.slug.in_(target_slugs)).all()
        if obsolete_problems:
            obsolete_ids = [p.id for p in obsolete_problems]
            db.query(Submission).filter(Submission.problem_id.in_(obsolete_ids)).delete(synchronize_session=False)
            db.query(Problem).filter(Problem.id.in_(obsolete_ids)).delete(synchronize_session=False)
            db.commit()

        # Upsert all 46 Amazon & Microsoft problems in exact section order
        for p_data in PROBLEMS_DATA:
            existing = db.query(Problem).filter(Problem.slug == p_data["slug"]).first()
            if existing:
                for key, val in p_data.items():
                    setattr(existing, key, val)
            else:
                db.add(Problem(**p_data))

        db.commit()
    finally:
        db.close()


if __name__ == "__main__":
    seed_database()
    print(f"Seeded {len(PROBLEMS_DATA)} problems across 6 companies.")

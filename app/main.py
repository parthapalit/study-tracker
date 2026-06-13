from fastapi import FastAPI, Depends, HTTPException, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, JSONResponse
from sqlalchemy.orm import Session
from sqlalchemy import func, extract, cast, Date
from datetime import date, datetime, timedelta
from typing import List, Optional
import os

from app.database import get_db, engine, Base
from app.models import (
    Subject, Topic, StudySession, Question, QuizAttempt, QuizAnswer,
    Mastery, TopicStatus
)
from app.mcq_generator import get_questions_for_topic, next_difficulty
import app.models as models

# Create all tables on startup
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Summer Study Tracker", version="1.0.0")

# Serve static files
static_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "static")
app.mount("/static", StaticFiles(directory=static_path), name="static")


@app.get("/")
async def root():
    return FileResponse(os.path.join(static_path, "index.html"))


# ─────────────────────────────────────────────────────────────────────────────
# SUBJECTS
# ─────────────────────────────────────────────────────────────────────────────

@app.get("/api/subjects")
def list_subjects(db: Session = Depends(get_db)):
    subjects = db.query(Subject).order_by(Subject.name).all()
    result = []
    for s in subjects:
        topic_count = db.query(func.count(Topic.id)).filter(Topic.subject_id == s.id).scalar()
        completed = db.query(func.count(Topic.id)).filter(
            Topic.subject_id == s.id, Topic.status == TopicStatus.complete
        ).scalar()
        result.append({
            "id": s.id, "name": s.name, "description": s.description,
            "weekly_hours_target": s.weekly_hours_target, "color": s.color,
            "topic_count": topic_count, "completed_count": completed,
            "created_at": s.created_at.isoformat() if s.created_at else None
        })
    return result


@app.post("/api/subjects")
def create_subject(data: dict, db: Session = Depends(get_db)):
    s = Subject(
        name=data["name"],
        description=data.get("description", ""),
        weekly_hours_target=data.get("weekly_hours_target", 3.0),
        color=data.get("color", "#4F46E5")
    )
    db.add(s)
    db.commit()
    db.refresh(s)
    return {"id": s.id, "name": s.name}


@app.put("/api/subjects/{subject_id}")
def update_subject(subject_id: int, data: dict, db: Session = Depends(get_db)):
    s = db.query(Subject).filter(Subject.id == subject_id).first()
    if not s:
        raise HTTPException(404, "Subject not found")
    for k in ("name", "description", "weekly_hours_target", "color"):
        if k in data:
            setattr(s, k, data[k])
    db.commit()
    return {"ok": True}


@app.delete("/api/subjects/{subject_id}")
def delete_subject(subject_id: int, db: Session = Depends(get_db)):
    s = db.query(Subject).filter(Subject.id == subject_id).first()
    if not s:
        raise HTTPException(404, "Subject not found")
    db.delete(s)
    db.commit()
    return {"ok": True}


# ─────────────────────────────────────────────────────────────────────────────
# TOPICS
# ─────────────────────────────────────────────────────────────────────────────

@app.get("/api/topics")
def list_topics(subject_id: Optional[int] = None, db: Session = Depends(get_db)):
    q = db.query(Topic)
    if subject_id:
        q = q.filter(Topic.subject_id == subject_id)
    topics = q.order_by(Topic.subject_id, Topic.name).all()
    return [_topic_dict(t, db) for t in topics]


@app.get("/api/topics/{topic_id}")
def get_topic(topic_id: int, db: Session = Depends(get_db)):
    t = db.query(Topic).filter(Topic.id == topic_id).first()
    if not t:
        raise HTTPException(404, "Topic not found")
    return _topic_dict(t, db, detail=True)


def _topic_dict(t: Topic, db: Session, detail: bool = False) -> dict:
    mastery = db.query(Mastery).filter(Mastery.topic_id == t.id).first()
    total_mins = db.query(func.sum(StudySession.minutes_studied)).filter(
        StudySession.topic_id == t.id
    ).scalar() or 0
    attempt_count = db.query(func.count(QuizAttempt.id)).filter(
        QuizAttempt.topic_id == t.id,
        QuizAttempt.completed_at.isnot(None)
    ).scalar()
    last_attempts = db.query(QuizAttempt).filter(
        QuizAttempt.topic_id == t.id,
        QuizAttempt.completed_at.isnot(None)
    ).order_by(QuizAttempt.completed_at.desc()).limit(5).all()
    avg_score = (
        sum(a.score_percent for a in last_attempts) / len(last_attempts)
        if last_attempts else 0
    )

    # Behind schedule check
    behind = False
    if t.due_date and t.planned_hours:
        days_left = (t.due_date - date.today()).days
        hours_done = total_mins / 60
        if days_left <= 3 and hours_done < t.planned_hours * 0.8:
            behind = True

    result = {
        "id": t.id,
        "subject_id": t.subject_id,
        "subject_name": t.subject.name if t.subject else "",
        "subject_color": t.subject.color if t.subject else "#4F46E5",
        "name": t.name,
        "description": t.description,
        "planned_hours": t.planned_hours,
        "difficulty_target": t.difficulty_target,
        "due_date": t.due_date.isoformat() if t.due_date else None,
        "status": t.status.value if t.status else "not_started",
        "is_ap": t.is_ap,
        "total_minutes": total_mins,
        "hours_done": round(total_mins / 60, 1),
        "percent_done": min(100, round((total_mins / 60) / t.planned_hours * 100)) if t.planned_hours else 0,
        "quiz_attempts": attempt_count,
        "avg_score": round(avg_score, 1),
        "mastery_score": round(mastery.mastery_score, 1) if mastery else 0,
        "is_complete": mastery.is_complete if mastery else False,
        "current_difficulty": mastery.current_difficulty if mastery else 1,
        "behind_schedule": behind,
        "weak_topic": avg_score > 0 and avg_score < 75,
        "created_at": t.created_at.isoformat() if t.created_at else None,
    }

    if detail:
        sessions = db.query(StudySession).filter(
            StudySession.topic_id == t.id
        ).order_by(StudySession.date.desc()).limit(20).all()
        result["sessions"] = [
            {"id": s.id, "date": s.date.isoformat(), "minutes": s.minutes_studied, "notes": s.notes}
            for s in sessions
        ]
        result["recent_attempts"] = [
            {
                "id": a.id, "score": round(a.score_percent or 0, 1),
                "difficulty": a.difficulty_level, "num_q": a.num_questions,
                "date": a.completed_at.isoformat() if a.completed_at else None
            }
            for a in last_attempts
        ]

    return result


@app.post("/api/topics")
def create_topic(data: dict, db: Session = Depends(get_db)):
    due = None
    if data.get("due_date"):
        due = date.fromisoformat(data["due_date"])
    t = Topic(
        subject_id=data["subject_id"],
        name=data["name"],
        description=data.get("description", ""),
        planned_hours=data.get("planned_hours", 5.0),
        difficulty_target=data.get("difficulty_target", 5),
        due_date=due,
        status=TopicStatus.not_started,
        is_ap=data.get("is_ap", False),
    )
    db.add(t)
    db.commit()
    db.refresh(t)
    # Create mastery record
    m = Mastery(topic_id=t.id, current_difficulty=1)
    db.add(m)
    db.commit()
    return {"id": t.id}


@app.put("/api/topics/{topic_id}")
def update_topic(topic_id: int, data: dict, db: Session = Depends(get_db)):
    t = db.query(Topic).filter(Topic.id == topic_id).first()
    if not t:
        raise HTTPException(404, "Topic not found")
    for k in ("name", "description", "planned_hours", "difficulty_target", "is_ap"):
        if k in data:
            setattr(t, k, data[k])
    if "due_date" in data and data["due_date"]:
        t.due_date = date.fromisoformat(data["due_date"])
    db.commit()
    return {"ok": True}


@app.delete("/api/topics/{topic_id}")
def delete_topic(topic_id: int, db: Session = Depends(get_db)):
    t = db.query(Topic).filter(Topic.id == topic_id).first()
    if not t:
        raise HTTPException(404, "Topic not found")
    db.delete(t)
    db.commit()
    return {"ok": True}


# ─────────────────────────────────────────────────────────────────────────────
# STUDY SESSIONS
# ─────────────────────────────────────────────────────────────────────────────

@app.post("/api/sessions")
def log_session(data: dict, db: Session = Depends(get_db)):
    t = db.query(Topic).filter(Topic.id == data["topic_id"]).first()
    if not t:
        raise HTTPException(404, "Topic not found")

    session_date = date.fromisoformat(data["date"]) if data.get("date") else date.today()
    s = StudySession(
        topic_id=data["topic_id"],
        date=session_date,
        minutes_studied=int(data["minutes_studied"]),
        notes=data.get("notes", "")
    )
    db.add(s)

    # Update topic status to in_progress
    if t.status == TopicStatus.not_started:
        t.status = TopicStatus.in_progress

    # Update mastery
    _refresh_mastery(data["topic_id"], db)
    db.commit()
    return {"id": s.id}


@app.delete("/api/sessions/{session_id}")
def delete_session(session_id: int, db: Session = Depends(get_db)):
    s = db.query(StudySession).filter(StudySession.id == session_id).first()
    if not s:
        raise HTTPException(404, "Session not found")
    topic_id = s.topic_id
    db.delete(s)
    _refresh_mastery(topic_id, db)
    db.commit()
    return {"ok": True}


# ─────────────────────────────────────────────────────────────────────────────
# MCQ GENERATION
# ─────────────────────────────────────────────────────────────────────────────

@app.post("/api/topics/{topic_id}/generate-questions")
def generate_questions(topic_id: int, db: Session = Depends(get_db)):
    t = db.query(Topic).filter(Topic.id == topic_id).first()
    if not t:
        raise HTTPException(404, "Topic not found")

    mastery = db.query(Mastery).filter(Mastery.topic_id == topic_id).first()
    current_diff = mastery.current_difficulty if mastery else 1

    # Generate 120 questions
    qs = get_questions_for_topic(
        topic_name=t.name,
        subject_name=t.subject.name if t.subject else "",
        count=120,
        difficulty=current_diff
    )

    added = 0
    for q in qs:
        row = Question(
            topic_id=topic_id,
            difficulty_level=q["difficulty_level"],
            question_text=q["question_text"],
            option_a=q["option_a"],
            option_b=q["option_b"],
            option_c=q["option_c"],
            option_d=q["option_d"],
            correct_answer=q["correct_answer"],
            explanation=q["explanation"],
            concept_tag=q["concept_tag"],
            estimated_seconds=q["estimated_seconds"],
        )
        db.add(row)
        added += 1

    db.commit()
    return {"generated": added}


@app.get("/api/topics/{topic_id}/questions/count")
def question_count(topic_id: int, db: Session = Depends(get_db)):
    count = db.query(func.count(Question.id)).filter(Question.topic_id == topic_id).scalar()
    return {"count": count}


# ─────────────────────────────────────────────────────────────────────────────
# QUIZ
# ─────────────────────────────────────────────────────────────────────────────

@app.post("/api/quiz/start")
def start_quiz(data: dict, db: Session = Depends(get_db)):
    topic_id = data["topic_id"]
    num_q = data.get("num_questions", 20)

    t = db.query(Topic).filter(Topic.id == topic_id).first()
    if not t:
        raise HTTPException(404, "Topic not found")

    mastery = db.query(Mastery).filter(Mastery.topic_id == topic_id).first()
    difficulty = mastery.current_difficulty if mastery else 1

    # Pull questions from DB, prefer difficulty range
    all_qs = db.query(Question).filter(Question.topic_id == topic_id).all()
    if len(all_qs) < num_q:
        # Auto-generate if not enough questions
        qs_data = get_questions_for_topic(
            t.name, t.subject.name if t.subject else "", count=120, difficulty=difficulty
        )
        for q in qs_data:
            db.add(Question(topic_id=topic_id, **{k: q[k] for k in q}))
        db.commit()
        all_qs = db.query(Question).filter(Question.topic_id == topic_id).all()

    # Weight by proximity to target difficulty
    import random
    weighted = sorted(all_qs, key=lambda q: abs(q.difficulty_level - difficulty))
    pool = weighted[:max(num_q * 2, 40)]
    selected = random.sample(pool, min(num_q, len(pool)))

    attempt = QuizAttempt(topic_id=topic_id, difficulty_level=difficulty, num_questions=len(selected))
    db.add(attempt)
    db.commit()
    db.refresh(attempt)

    return {
        "attempt_id": attempt.id,
        "difficulty": difficulty,
        "questions": [
            {
                "id": q.id,
                "question_text": q.question_text,
                "option_a": q.option_a,
                "option_b": q.option_b,
                "option_c": q.option_c,
                "option_d": q.option_d,
                "difficulty_level": q.difficulty_level,
                "concept_tag": q.concept_tag,
                "estimated_seconds": q.estimated_seconds,
            }
            for q in selected
        ]
    }


@app.post("/api/quiz/{attempt_id}/submit")
def submit_quiz(attempt_id: int, data: dict, db: Session = Depends(get_db)):
    attempt = db.query(QuizAttempt).filter(QuizAttempt.id == attempt_id).first()
    if not attempt:
        raise HTTPException(404, "Attempt not found")
    if attempt.completed_at:
        raise HTTPException(400, "Already submitted")

    answers = data.get("answers", {})  # {question_id: selected_answer}
    correct = 0
    total = 0
    result_rows = []

    for q_id_str, selected in answers.items():
        q = db.query(Question).filter(Question.id == int(q_id_str)).first()
        if not q:
            continue
        is_correct = selected == q.correct_answer
        if is_correct:
            correct += 1
        total += 1
        qa = QuizAnswer(
            quiz_attempt_id=attempt_id,
            question_id=q.id,
            selected_answer=selected,
            is_correct=is_correct
        )
        db.add(qa)
        result_rows.append({
            "question_id": q.id,
            "question_text": q.question_text,
            "option_a": q.option_a, "option_b": q.option_b,
            "option_c": q.option_c, "option_d": q.option_d,
            "selected": selected,
            "correct_answer": q.correct_answer,
            "is_correct": is_correct,
            "explanation": q.explanation,
            "concept_tag": q.concept_tag,
        })

    score = round((correct / total * 100) if total > 0 else 0, 1)
    attempt.score_percent = score
    attempt.completed_at = datetime.utcnow()

    # Update mastery
    _refresh_mastery(attempt.topic_id, db, new_score=score)
    db.commit()

    # Get updated mastery info
    mastery = db.query(Mastery).filter(Mastery.topic_id == attempt.topic_id).first()

    return {
        "score": score,
        "correct": correct,
        "total": total,
        "passed": score >= 70,
        "next_difficulty": mastery.current_difficulty if mastery else 1,
        "mastery_score": round(mastery.mastery_score, 1) if mastery else 0,
        "is_complete": mastery.is_complete if mastery else False,
        "results": result_rows,
    }


# ─────────────────────────────────────────────────────────────────────────────
# DASHBOARD
# ─────────────────────────────────────────────────────────────────────────────

@app.get("/api/dashboard")
def dashboard(db: Session = Depends(get_db)):
    today = date.today()
    week_start = today - timedelta(days=today.weekday())

    # Weekly minutes studied
    weekly_mins = db.query(func.sum(StudySession.minutes_studied)).filter(
        StudySession.date >= week_start
    ).scalar() or 0

    # Total subjects and topics
    total_subjects = db.query(func.count(Subject.id)).scalar()
    total_topics = db.query(func.count(Topic.id)).scalar()
    completed_topics = db.query(func.count(Topic.id)).filter(
        Topic.status == TopicStatus.complete
    ).scalar()
    in_progress = db.query(func.count(Topic.id)).filter(
        Topic.status == TopicStatus.in_progress
    ).scalar()

    # Behind schedule topics
    behind = []
    upcoming = db.query(Topic).filter(
        Topic.due_date.isnot(None),
        Topic.status != TopicStatus.complete
    ).all()
    for t in upcoming:
        total_mins = db.query(func.sum(StudySession.minutes_studied)).filter(
            StudySession.topic_id == t.id
        ).scalar() or 0
        days_left = (t.due_date - today).days
        pct = (total_mins / 60) / t.planned_hours * 100 if t.planned_hours else 100
        if days_left <= 5 and pct < 75:
            behind.append({
                "id": t.id, "name": t.name, "subject": t.subject.name if t.subject else "",
                "days_left": days_left, "pct_done": round(pct, 1)
            })

    # Weak topics (avg score < 75%)
    weak = []
    all_topics = db.query(Topic).filter(Topic.status != TopicStatus.complete).all()
    for t in all_topics:
        attempts = db.query(QuizAttempt).filter(
            QuizAttempt.topic_id == t.id,
            QuizAttempt.completed_at.isnot(None)
        ).order_by(QuizAttempt.completed_at.desc()).limit(3).all()
        if attempts:
            avg = sum(a.score_percent for a in attempts) / len(attempts)
            if avg < 75:
                weak.append({"id": t.id, "name": t.name, "avg_score": round(avg, 1),
                             "subject": t.subject.name if t.subject else ""})

    # Daily study chart (last 14 days)
    daily = []
    for i in range(13, -1, -1):
        d = today - timedelta(days=i)
        mins = db.query(func.sum(StudySession.minutes_studied)).filter(
            StudySession.date == d
        ).scalar() or 0
        daily.append({"date": d.isoformat(), "minutes": mins})

    # Subject breakdown
    subject_breakdown = []
    subjects = db.query(Subject).all()
    for s in subjects:
        mins = db.query(func.sum(StudySession.minutes_studied)).join(
            Topic, StudySession.topic_id == Topic.id
        ).filter(Topic.subject_id == s.id).scalar() or 0
        week_mins = db.query(func.sum(StudySession.minutes_studied)).join(
            Topic, StudySession.topic_id == Topic.id
        ).filter(Topic.subject_id == s.id, StudySession.date >= week_start).scalar() or 0
        t_count = db.query(func.count(Topic.id)).filter(Topic.subject_id == s.id).scalar()
        comp_count = db.query(func.count(Topic.id)).filter(
            Topic.subject_id == s.id, Topic.status == TopicStatus.complete
        ).scalar()
        subject_breakdown.append({
            "name": s.name, "color": s.color, "total_minutes": mins,
            "weekly_minutes": week_mins, "topics": t_count, "completed": comp_count,
            "weekly_target_mins": s.weekly_hours_target * 60
        })

    # Recommendation: "what to study next"
    recommendation = _recommend_next(db, today)

    return {
        "weekly_minutes": weekly_mins,
        "weekly_target_minutes": 20 * 60,
        "weekly_pct": min(100, round(weekly_mins / (20 * 60) * 100)),
        "total_subjects": total_subjects,
        "total_topics": total_topics,
        "completed_topics": completed_topics,
        "in_progress_topics": in_progress,
        "behind_schedule": behind,
        "weak_topics": weak[:5],
        "daily_chart": daily,
        "subject_breakdown": subject_breakdown,
        "recommendation": recommendation,
    }


def _recommend_next(db: Session, today: date) -> Optional[dict]:
    """Suggest the highest-priority topic to study next."""
    candidates = db.query(Topic).filter(
        Topic.status != TopicStatus.complete
    ).all()
    if not candidates:
        return None

    scored = []
    for t in candidates:
        score = 0
        # Urgency: due date proximity
        if t.due_date:
            days = (t.due_date - today).days
            if days <= 3:
                score += 50
            elif days <= 7:
                score += 30
            elif days <= 14:
                score += 15

        # Behind on study hours
        total_mins = db.query(func.sum(StudySession.minutes_studied)).filter(
            StudySession.topic_id == t.id
        ).scalar() or 0
        pct_done = (total_mins / 60) / t.planned_hours if t.planned_hours else 1
        if pct_done < 0.3:
            score += 20
        elif pct_done < 0.6:
            score += 10

        # Weak quiz performance
        attempts = db.query(QuizAttempt).filter(
            QuizAttempt.topic_id == t.id,
            QuizAttempt.completed_at.isnot(None)
        ).order_by(QuizAttempt.completed_at.desc()).limit(3).all()
        if attempts:
            avg = sum(a.score_percent for a in attempts) / len(attempts)
            if avg < 70:
                score += 25
            elif avg < 85:
                score += 10

        # Not started at all
        if t.status == TopicStatus.not_started:
            score += 5

        scored.append((score, t))

    scored.sort(key=lambda x: -x[0])
    if not scored:
        return None
    _, best = scored[0]
    return {
        "id": best.id,
        "name": best.name,
        "subject": best.subject.name if best.subject else "",
        "reason": _rec_reason(best, db, today)
    }


def _rec_reason(t: Topic, db: Session, today: date) -> str:
    if t.due_date and (t.due_date - today).days <= 3:
        return f"Due in {(t.due_date - today).days} days!"
    attempts = db.query(QuizAttempt).filter(
        QuizAttempt.topic_id == t.id,
        QuizAttempt.completed_at.isnot(None)
    ).order_by(QuizAttempt.completed_at.desc()).limit(3).all()
    if attempts:
        avg = sum(a.score_percent for a in attempts) / len(attempts)
        if avg < 70:
            return f"Quiz average is {avg:.0f}% — needs improvement"
    if t.status == TopicStatus.not_started:
        return "Not started yet"
    return "Keep the momentum going"


# ─────────────────────────────────────────────────────────────────────────────
# WEEKLY / DAILY VIEWS
# ─────────────────────────────────────────────────────────────────────────────

@app.get("/api/weekly")
def weekly_view(db: Session = Depends(get_db)):
    today = date.today()
    week_start = today - timedelta(days=today.weekday())

    days = []
    for i in range(7):
        d = week_start + timedelta(days=i)
        sessions = db.query(StudySession).filter(StudySession.date == d).all()
        total_mins = sum(s.minutes_studied for s in sessions)
        days.append({
            "date": d.isoformat(),
            "day": d.strftime("%a"),
            "is_today": d == today,
            "total_minutes": total_mins,
            "sessions": [
                {
                    "id": s.id,
                    "topic_id": s.topic_id,
                    "topic_name": s.topic.name if s.topic else "",
                    "subject_name": s.topic.subject.name if s.topic and s.topic.subject else "",
                    "subject_color": s.topic.subject.color if s.topic and s.topic.subject else "#4F46E5",
                    "minutes": s.minutes_studied,
                    "notes": s.notes,
                }
                for s in sessions
            ]
        })

    week_total = sum(d["total_minutes"] for d in days)
    return {
        "week_start": week_start.isoformat(),
        "days": days,
        "total_minutes": week_total,
        "target_minutes": 20 * 60,
        "pct": min(100, round(week_total / (20 * 60) * 100)),
    }


# ─────────────────────────────────────────────────────────────────────────────
# SETTINGS
# ─────────────────────────────────────────────────────────────────────────────

@app.get("/api/settings")
def get_settings(db: Session = Depends(get_db)):
    return {
        "weekly_hours_target": 20,
        "app_title": "Summer Study Tracker"
    }


# ─────────────────────────────────────────────────────────────────────────────
# MASTERY HELPER
# ─────────────────────────────────────────────────────────────────────────────

def _refresh_mastery(topic_id: int, db: Session, new_score: Optional[float] = None):
    t = db.query(Topic).filter(Topic.id == topic_id).first()
    if not t:
        return

    mastery = db.query(Mastery).filter(Mastery.topic_id == topic_id).first()
    if not mastery:
        mastery = Mastery(topic_id=topic_id, current_difficulty=1)
        db.add(mastery)

    # Total minutes
    total_mins = db.query(func.sum(StudySession.minutes_studied)).filter(
        StudySession.topic_id == topic_id
    ).scalar() or 0
    mastery.total_minutes = total_mins

    # Quiz stats
    all_attempts = db.query(QuizAttempt).filter(
        QuizAttempt.topic_id == topic_id,
        QuizAttempt.completed_at.isnot(None)
    ).order_by(QuizAttempt.completed_at.desc()).all()

    if all_attempts:
        recent = all_attempts[:5]
        mastery.quiz_average = sum(a.score_percent for a in recent) / len(recent)

        # Consecutive passes (>= 70%)
        consecutive = 0
        for a in all_attempts:
            if a.score_percent >= 70:
                consecutive += 1
            else:
                break
        mastery.consecutive_passes = consecutive

        # Update difficulty
        if new_score is not None and all_attempts:
            mastery.current_difficulty = next_difficulty(
                mastery.current_difficulty, new_score, consecutive
            )

        mastery.last_quiz_date = all_attempts[0].completed_at.date() if all_attempts[0].completed_at else None

    # Mastery score (0-100)
    hours_done = total_mins / 60
    hours_pct = min(1.0, hours_done / t.planned_hours) if t.planned_hours else 0
    quiz_pct = min(1.0, (mastery.quiz_average or 0) / 100)
    mastery.mastery_score = round((hours_pct * 40 + quiz_pct * 60), 1)

    # Auto-complete check
    hours_met = hours_done >= t.planned_hours
    quiz_met = (mastery.quiz_average or 0) >= 85
    attempts_met = (mastery.consecutive_passes or 0) >= 2
    # Review after 3 days check
    review_met = False
    if mastery.last_quiz_date and len(all_attempts) >= 2:
        first_pass_date = None
        for a in reversed(all_attempts):
            if a.score_percent >= 70 and a.completed_at:
                first_pass_date = a.completed_at.date()
                break
        if first_pass_date and mastery.last_quiz_date:
            gap = (mastery.last_quiz_date - first_pass_date).days
            if gap >= 3:
                review_met = True

    if hours_met and quiz_met and attempts_met and review_met:
        mastery.is_complete = True
        t.status = TopicStatus.complete
    elif total_mins > 0:
        if t.status == TopicStatus.not_started:
            t.status = TopicStatus.in_progress

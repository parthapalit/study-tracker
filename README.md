# 📚 Summer Study Tracker

A local web app for a high school student to track 20 study hours/week, take adaptive MCQ quizzes, and master topics before marking them complete. Built with FastAPI + PostgreSQL + vanilla JS.

---

## ✨ Features

- **Dashboard** — weekly hours progress, study chart, subject breakdown, weak topics, behind-schedule alerts
- **Smart recommendation** — "What should I study next?" based on due dates and quiz performance
- **Topics** — add/edit/delete; track study hours, mastery score, quiz average per topic
- **Adaptive quizzes** — 100+ MCQs per topic; difficulty increases automatically based on your score
- **Strict completion rules** — topic only marks complete when hours, quiz average, attempts, AND review quiz are all met
- **Weekly view** — color-coded 7-day grid with per-session breakdown
- **Resources page** — curated links to Khan Academy, OpenStax, CS50, AoPS, and more
- **AP-level topics** — AP Calculus AB/BC, AP Chemistry, AP Physics 1 & 2 included in seed data

---

## 🚀 Quick Start

### 1. Prerequisites

- Python 3.10+
- PostgreSQL 14+ running locally
- `pip` or a virtual environment

### 2. Create the database

```bash
createdb study_tracker
```

### 3. Clone / enter the project

```bash
cd /path/to/study_tracker
```

### 4. Set up environment

```bash
cp .env.example .env
# Edit .env if your PostgreSQL user/host differs
```

Default `.env`:
```
DATABASE_URL=postgresql://parth@localhost:5432/study_tracker
```

Change `parth` to your macOS username if different (`whoami` to check).

### 5. Install dependencies

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 6. Seed the database

```bash
python seed.py
```

This creates:
- 4 subjects (Math, Science, English, Computer Science)
- 37 topics including 14 AP-level topics
- Mastery tracking records for each topic

### 7. Start the server

```bash
uvicorn app.main:app --reload
```

Open **http://localhost:8000** in your browser.

---

## 📁 Project Structure

```
study_tracker/
├── app/
│   ├── __init__.py
│   ├── database.py          # SQLAlchemy engine + session
│   ├── models.py            # All database models
│   ├── main.py              # FastAPI routes (all endpoints)
│   └── mcq_generator.py     # Template-based MCQ bank (500+ questions)
├── static/
│   └── index.html           # Single-page frontend (HTML/CSS/JS)
├── seed.py                  # Creates all default subjects and topics
├── requirements.txt
├── .env.example
└── README.md
```

---

## 🎯 Difficulty Levels

| Level | Label | Description |
|-------|-------|-------------|
| 1–2 | Basic | Recall, definitions, direct application |
| 3–4 | Honors | Standard sophomore honors challenge |
| 5–6 | Magnet | Above grade-level, multi-step reasoning |
| 7–8 | AP-Prep | AP exam style — analysis and synthesis |
| 9–10 | Olympiad | Competition math / advanced challenge |

### Adaptive Difficulty Rules
- Score **< 70%** → stay at current difficulty
- Score **70–84%** → difficulty increases by 1
- Score **≥ 85% twice in a row** → difficulty increases by 2
- Score drops consistently → difficulty decreases by 1

---

## ✅ Topic Completion Rules

A topic **cannot** be manually marked complete. It auto-completes only when **all** of these are met:

1. Total study time ≥ planned hours for the topic
2. Quiz average ≥ 85%
3. At least 2 quiz attempts passed (≥ 70% each)
4. At least one review quiz passed **3+ days** after the first pass
5. No overdue required sub-topics remain

---

## 🗄️ Database Tables

| Table | Purpose |
|-------|---------|
| `subjects` | Subject name, description, weekly hours goal |
| `topics` | Topic linked to subject; hours, difficulty, due date, status |
| `study_sessions` | Each time you log study time |
| `questions` | MCQ bank with options, correct answer, explanation |
| `quiz_attempts` | Each quiz taken — score, difficulty, timestamps |
| `quiz_answers` | Per-question answer record |
| `mastery` | Running mastery score, quiz average, consecutive passes |

---

## 🌱 AP Topics Included

| Subject | AP Topics |
|---------|-----------|
| Math | Limits & Continuity, Derivatives, Applications of Derivatives, Integrals, Applications of Integrals, Series & Sequences, Parametric & Polar (AP Calc BC) |
| Science | AP Chemistry Thermodynamics, Kinetics, Equilibrium, Electrochemistry; AP Physics 1 & 2 |
| English | AP Language: Synthesis Essay, Free Response |
| CS | Object-Oriented Programming, Advanced Algorithms |

---

## 🔌 API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/subjects` | List all subjects |
| POST | `/api/subjects` | Create subject |
| PUT | `/api/subjects/{id}` | Update subject |
| DELETE | `/api/subjects/{id}` | Delete subject |
| GET | `/api/topics` | List topics (optional `?subject_id=`) |
| GET | `/api/topics/{id}` | Topic detail with sessions and attempts |
| POST | `/api/topics` | Create topic |
| PUT | `/api/topics/{id}` | Update topic |
| DELETE | `/api/topics/{id}` | Delete topic |
| POST | `/api/sessions` | Log a study session |
| DELETE | `/api/sessions/{id}` | Delete a session |
| POST | `/api/topics/{id}/generate-questions` | Generate 120 MCQs for topic |
| POST | `/api/quiz/start` | Start a quiz attempt |
| POST | `/api/quiz/{attempt_id}/submit` | Submit answers, get results |
| GET | `/api/dashboard` | Full dashboard data |
| GET | `/api/weekly` | 7-day weekly view |

---

## 🛠️ Extending the App

**Add more MCQ questions**: Edit `app/mcq_generator.py`. Add question banks to the `TOPIC_QUESTION_BANKS` dict using the `_q()` helper.

**Add a new subject at seed time**: Edit `SUBJECTS` list in `seed.py` and re-run (drop and recreate the DB first).

**Change weekly hours target**: Edit `WEEKLY_HOURS_TARGET` in `.env` or update the subject's `weekly_hours_target` field.

**Connect to a real LLM for MCQs** (future): Replace `get_questions_for_topic()` in `mcq_generator.py` with an API call to Claude or GPT — the return format is identical.

---

## 🐛 Troubleshooting

**`psycopg2` install error on macOS**:
```bash
pip install psycopg2-binary
```

**`relation "subjects" does not exist`**: Tables weren't created. Make sure `DATABASE_URL` is correct and run `python seed.py` again.

**Port 8000 already in use**:
```bash
uvicorn app.main:app --reload --port 8001
```

**Reset everything**:
```bash
dropdb study_tracker && createdb study_tracker && python seed.py
```

---

## 🐳 Option A — Docker (Recommended for sharing, no local Postgres needed)

Requires [Docker Desktop](https://www.docker.com/products/docker-desktop/).

```bash
git clone https://github.com/parthapalit/study-tracker.git
cd study-tracker
docker compose up --build
```

Open **http://localhost:8000** — that's it. PostgreSQL runs inside Docker, data persists in a named volume across restarts.

| Command | Action |
|---------|--------|
| `docker compose up --build` | Start everything (first run) |
| `docker compose up` | Start (subsequent runs, faster) |
| `docker compose down` | Stop containers |
| `docker compose down -v` | Stop AND wipe all data (full reset) |

---

## 💻 Option B — Local Python (requires local PostgreSQL)

```bash
git clone https://github.com/parthapalit/study-tracker.git
cd study-tracker
cp .env.example .env          # edit DATABASE_URL if your PG user differs
make setup                    # install deps + create DB + seed
make run                      # → http://localhost:8000
```

Or step by step without Make:
```bash
createdb study_tracker
pip install -r requirements.txt
python seed.py
uvicorn app.main:app --reload
```

---

## 📦 Option C — Zip (no Git required)

Download `study_tracker_YYYYMMDD.zip` from the [Releases](https://github.com/parthapalit/study-tracker/releases) page, unzip, then follow Option A or B above.

Or create your own zip from the repo:
```bash
make zip
```

---

## 🛠️ Make Commands

```
make help          Show all commands
make setup         Full local setup (DB + deps + seed)
make run           Start server → http://localhost:8000
make seed          Drop DB and re-seed from scratch
make docker        Start with Docker Compose
make docker-reset  Wipe Docker data and restart fresh
make clean         Remove Python cache files
make zip           Create shareable zip archive
```

# Implementation Plan

## Goal Description
Develop an AI-Based Student Performance Analysis and Management System using Python (Flask), HTML, Modern CSS, and SQLite. The system will categorize student performance, generate AI-driven insightful reports, allow for managing study materials, and feature a chatbot for student guidance. The UI will prioritize a premium, modern design with glassmorphism and smooth responsive interactions.

## User Review Required
> [!IMPORTANT]
> - Do you want to use a specific AI/ML API (like OpenAI/Gemini) for the chatbot and advanced analysis, or should we implement a local rule-based/scikit-learn model for the MVP?
> - For data visualization, we plan to use **Chart.js**. Is this acceptable, or do you prefer another library (e.g., D3.js, Plotly)?
> - Should we use standard `sqlite3` driver with plain SQL queries, or would you prefer an ORM like `Flask-SQLAlchemy`?

## Proposed Architecture and Structure
The project will be built directly in `/Users/apple/Downloads/8th_Sem_Project/AI_Student_System`.

**Tech Stack:**
- Backend: Flask
- Frontend: HTML5, CSS3 Variables, Vanilla JavaScript
- DB: SQLite

**Directory Layout:**
```text
AI_Student_System/
├── app.py                # Main Flask application
├── database.py           # DB connection helper
├── schema.sql            # Table definitions
├── templates/            # HTML Views
│   ├── base.html
│   ├── auth/
│   ├── admin/
│   └── student/
├── static/               # Assets
│   ├── css/style.css
│   ├── js/main.js, chatbot.js
│   └── uploads/          # Study material storage
└── ai_engine/            # AI modules
    ├── performance.py    # Categorization algorithms
    ├── chatbot.py        # Chatbot response logic
    └── reports.py        # Report and insight generation
```

## Proposed Changes
### Core Infrastructure
#### [NEW] `schema.sql`
Define schemas for `users` (admin/student flag), `student_profiles` (details, enrollment), `academic_records` (marks, attendance), `materials`, and `chat_logs`.

#### [NEW] `app.py` & `database.py`
Configure Flask app factory, secret keys, file upload limits, and SQLite database hooks.

### User Management
#### [NEW] `routes/auth.py`
Implementation of login semantics, role validation, and secure password hashing.

### AI Modules
#### [NEW] `ai_engine/performance.py`
Logic to assess exam scores, assignments, and attendance, generating a weighted score to output "Good", "Average", or "Needs Improvement".

#### [NEW] `ai_engine/reports.py`
Generate textual insights and format data arrays specifically for frontend Chart.js consumption.

#### [NEW] `ai_engine/chatbot.py`
A modular chatbot receiver that takes student queries and matches against a knowledge base or triggers external API calls.

### UI / Aesthetics
#### [NEW] `static/css/style.css`
A premium dark/light mode adaptable CSS file. It will use CSS variables for maintaining complete palette curation, implementing smooth gradients, shadow effects, and hover transitions.

## Verification Plan
### Automated Tests
- Run `python -m unittest` on independent Python modules like `ai_engine` to verify correct categorization bands.

### Manual Verification
1. **Admin Flow:** Admin logs in -> Navigates to Manage Students -> Adds student with marks/attendance -> Uploads a PDF to Study Materials -> Verifies persistence in SQLite.
2. **Student Flow:** Student logs in -> Views performance dashboard (charts should render) -> Downloads the PDF -> Opens chatbot to ask a generic test question.
3. **UI Review:** Verify responsive grid breakdowns on smaller widths, verify CSS micro-animations on interactive elements.

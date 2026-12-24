# AI Career

AI Career is a Flask-based career planning platform for students. It generates a personalized roadmap from a user's education level, interests, goal, budget, study time, and existing skills.

The app recommends careers and degrees, analyzes skill gaps, creates phased study plans, estimates a yearly budget, and suggests colleges, scholarships, and learning resources. It also includes an authenticated PRO Studio with EMMA, a local rule-based career mentor.

## Features

- User sign-up, sign-in, logout, and session handling
- SQLite storage for user accounts and generated reports
- Career field detection from interests, goals, and manual selection
- Personalized roadmap phases with duration and milestones
- Existing-skill and missing-skill analysis
- Budget and affordability planning
- College, scholarship, exam, and learning-resource recommendations
- Printable and saveable report pages
- EMMA PRO mentor for careers, exams, colleges, scholarships, resumes, interviews, study plans, and motivation

## Technology

- Python and Flask
- SQLite
- Jinja templates
- HTML, CSS, and JavaScript
- JSON-based career datasets
- GSAP and 3D/Spline assets for the interface

## Project Structure

```text
ai-career/
├── app.py                  # Flask routes, authentication, and SQLite setup
├── build_data.py           # Career dataset utility
├── data/
│   └── career_data.json    # Fields, colleges, scholarships, exams, and resources
├── engine/
│   ├── career_engine.py    # Report and recommendation generation
│   └── mentor.py           # EMMA rule-based mentor responses
├── templates/              # Jinja HTML templates
├── static/
│   ├── css/                # Application styles
│   └── js/                 # Interface and chat behavior
└── requirements.txt
```

## Requirements

- Python 3.9 or newer
- `pip`

## Installation

Clone the repository and enter the project directory:

```bash
git clone https://github.com/RahulasAryan/ai-career.git
cd ai-career
```

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the App

Start the Flask development server:

```bash
python app.py
```

Open <http://127.0.0.1:5000>.

The server creates `data/users.db` and the required SQLite tables automatically on startup.

### Optional environment variables

Set `SECRET_KEY` to provide a stable Flask session secret:

```bash
export SECRET_KEY="replace-with-a-long-random-value"
python app.py
```

On Windows PowerShell:

```powershell
$env:SECRET_KEY="replace-with-a-long-random-value"
python app.py
```

Without `SECRET_KEY`, the app generates a temporary secret key for the server process.

## Usage

1. Create an account or sign in.
2. Open **Assessment**.
3. Enter your education level, interests, goal, annual budget, available study time, and skills.
4. Generate the report to view career options, roadmap phases, budget planning, colleges, scholarships, resources, and tips.
5. Use **Go Pro** to enable the PRO Studio and chat with EMMA.

Generated reports are stored in SQLite and can be reopened by their authenticated owner.

## Career Data

The recommendation engine reads `data/career_data.json`, which contains career fields, degrees, skills, resources, colleges, and scholarships.

The data is accessed locally and does not require an external AI API. EMMA is a deterministic, rule-based mentor implemented in `engine/mentor.py`.

## Development Notes

- Run in debug mode only for local development.
- `data/users.db` and other `.db` files are ignored by Git.
- External videos, fonts, GSAP, and Spline resources require network access for the complete visual experience.
- The PRO unlock is a local demo state and is not a payment integration.

## License

No license has been declared for this repository.

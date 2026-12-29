# AI Response Evaluator & Rubric Testing System

A Streamlit application for human-reviewed comparison of two AI-generated responses.

## Features
- Score two responses on accuracy, relevance, completeness, clarity and instruction following.
- Calculate totals out of 25 and identify the higher-scoring response or a tie.
- Record reviewer rationales and claims that need fact-checking.
- Store evaluation history in SQLite.
- View analytics and export history to CSV.

## Important limitation
Scores are entered by a human reviewer. The application does not independently verify facts, determine truth, or automatically detect hallucinations. Accuracy ratings should be supported by reliable evidence.

## Setup (Windows / VS Code)

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

Open the local URL shown in the terminal, usually http://localhost:8501.

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Database
The SQLite database is created automatically at `data/evaluations.db` on the first run. No separate database server or manual SQL setup is required.

## Main files
- `app.py`: Streamlit user interface
- `evaluator.py`: validation, scoring and comparison logic
- `database.py`: SQLite setup and data access
- `tests/test_evaluator.py`: unit tests for scoring logic

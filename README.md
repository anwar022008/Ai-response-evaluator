🤖 AI Response Evaluator & Rubric Testing System

A Python-based Streamlit application for comparing and evaluating two AI-generated responses using a consistent, human-reviewed scoring rubric.

🚀 Project Overview

The AI Response Evaluator helps reviewers compare AI-generated responses based on quality criteria and identify which response performs better.

It records reviewer scores, evaluation rationales, and comparison results for future analysis.

✨ Key Features

- Compare two AI-generated responses.
- Evaluate responses using five criteria:
  - Accuracy
  - Relevance
  - Completeness
  - Clarity
  - Instruction Following
- Score each criterion from 1 to 5.
- Calculate total scores out of 25.
- Identify the winning response or a tie.
- Record reviewer rationales and notes.
- Flag responses that require fact-checking.
- Store evaluation history using SQLite.
- View evaluation analytics and score comparisons.
- Export evaluation history as CSV.

🛠️ Technologies Used

- Python
- Streamlit
- SQLite
- Pandas
- Plotly
- Unittest
- Git and GitHub

📂 Project Structure

AI_response_evaluator/
│
├── app.py
├── database.py
├── evaluator.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   └── evaluation_data.csv
│
└── tests/
    └── test_evaluator.py

⚙️ Installation and Setup

1. Clone the repository

git clone https://github.com/anwar022008/AI-response-evaluator.git

2. Navigate to the project folder

cd AI-response-evaluator

3. Create a virtual environment

python -m venv venv

4. Activate the environment

Windows PowerShell:

.\venv\Scripts\Activate.ps1

5. Install dependencies

pip install -r requirements.txt

6. Run the application

streamlit run app.py

Open the local URL displayed in your terminal, usually:

http://localhost:8501

🧪 Run Tests

python -m unittest discover -s tests -v

📊 Evaluation Methodology

Each response is evaluated using five criteria, with a maximum of five points per criterion.

Maximum score: 25 points

The application compares total scores and identifies the higher-scoring response or a tie.

⚠️ Important Note

This application records human reviewer judgments. It does not independently verify factual accuracy or automatically detect hallucinations. Reviewers should check factual claims against reliable evidence before assigning accuracy scores.

🎯 Project Goals

- Improve consistency in AI response evaluation.
- Support structured human review.
- Identify differences in response quality.
- Maintain evaluation history.
- Support future AI quality assessment workflows.

👩‍💻 Author

Anwar Sha

B.E. Computer Science Engineering Student

Interested in Python Development, AI Evaluation, and AI Quality Assessment.

🔗 GitHub Repository

"AI Response Evaluator" (https://github.com/anwar022008/AI-response-evaluator)

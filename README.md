🤖 AI Response Evaluator & Rubric Testing System

A Python-based Streamlit application designed to compare and evaluate two AI-generated responses using a consistent, human-reviewed scoring rubric.

🚀 Project Overview

The AI Response Evaluator helps reviewers compare two AI-generated answers based on accuracy, relevance, completeness, clarity, and instruction following.

It records evaluation scores, reviewer rationales, and evaluation history to support consistent human evaluation.

✨ Key Features

- Compare two AI-generated responses.
- Score responses using five evaluation criteria.
- Calculate total scores out of 25.
- Identify the higher-scoring response or a tie.
- Record reviewer rationales.
- Flag responses that need fact-checking.
- Store evaluation history using SQLite.
- View evaluation analytics and charts.
- Export evaluation history as CSV.
- Delete saved evaluations.

🛠️ Technologies Used

- Python
- Streamlit
- SQLite
- Pandas
- Plotly
- Git and GitHub

📸 Application Screenshots
## Application Screenshots

### Home Page
![Home](screenshots/home.jpeg)

### Evaluation Results
![Results](screenshots/results.jpeg)

### Evaluation History
![History](screenshots/history.jpeg)

### Analytics Dashboard
![Analytics](screenshots/analytics.jpeg)

Home Page

"Home Page" (screenshots/home.jpeg)

Evaluation Results

"Results" (screenshots/results.jpeg)

Evaluation History

"History" (screenshots/history.jpeg)

Analytics Dashboard

"Analytics" (screenshots/analytics.jpeg)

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
├── screenshots/
│   ├── home.jpeg
│   ├── results.jpeg
│   ├── history.jpeg
│   └── analytics.jpeg
│
└── tests/
    └── test_evaluator.py

⚙️ Installation and Setup

1. Clone the repository

git clone https://github.com/anwar022008/AI-response-evaluator.git
cd AI-response-evaluator

2. Create a virtual environment

python -m venv venv

3. Activate the environment

Windows:

venv\Scripts\activate

4. Install dependencies

pip install -r requirements.txt

5. Run the application

streamlit run app.py

Open the local URL displayed in your terminal.

🧪 Run Tests

python -m unittest discover -s tests -v

🎯 Learning Outcomes

- Python application development
- Database integration using SQLite
- Building interactive dashboards with Streamlit
- Data visualization using Plotly
- Writing and running unit tests
- Version control using Git and GitHub
- Designing structured human-reviewed AI evaluation workflows

⚠️ Important Note

This application records human reviewer scores and rationales. It does not independently verify facts or automatically detect hallucinations.

🔮 Future Improvements

- Claim-level evidence verification.
- Inter-annotator agreement measurement.
- Reviewer disagreement analysis.
- AI-assisted evaluation support.
- Improved evaluation and ranking metrics.

👩‍💻 Author

Anwar Sha

B.E. Computer Science Engineering Student | Python Developer | AI Evaluator

GitHub: https://github.com/anwar022008

---

⭐ If you find this project useful, consider giving the repository a star!

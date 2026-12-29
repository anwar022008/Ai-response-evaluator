"""Streamlit interface for the AI Response Evaluator."""

import pandas as pd
import plotly.express as px
import streamlit as st

import pandas as pd
import plotly.express as px
import streamlit as st

from database import (
    initialize_database,
    save_evaluation,
    get_all_evaluations,
    delete_evaluation
)

from evaluator import (
    CRITERIA,
    compare_responses
)

st.set_page_config(
    page_title="AI Response Evaluator",
    page_icon="🤖",
    layout="wide",
)

initialize_database()

st.title("🤖 AI Response Evaluator")
st.caption(
    "Compare two AI-generated responses using a consistent, human-reviewed rubric."
)

with st.sidebar:
    st.header("About this project")
    st.write(
        "This tool records reviewer scores and rationales. "
        "It does not independently verify facts or automatically detect hallucinations."
    )
    st.divider()
    st.write("**Scoring scale**")
    st.write("1 = Poor · 2 = Weak · 3 = Acceptable · 4 = Good · 5 = Excellent")

evaluate_tab, history_tab, analytics_tab = st.tabs(
    ["📝 New Evaluation", "📚 Evaluation History", "📊 Analytics"]
)

with evaluate_tab:
    st.subheader("Enter the question and responses")

    with st.form("evaluation_form"):
        reviewer = st.text_input("Reviewer name", placeholder="Enter your name")
        question = st.text_area("Prompt / Question", height=90)
        col_a, col_b = st.columns(2)

        with col_a:
            st.markdown("### Response A")
            response_a = st.text_area("Enter Response A", height=190, key="response_a")
        with col_b:
            st.markdown("### Response B")
            response_b = st.text_area("Enter Response B", height=190, key="response_b")

        st.divider()
        st.subheader("Score each response")
        st.caption("Give each criterion a whole-number score from 1 (poor) to 5 (excellent).")

        score_cols = st.columns(2)
        scores_a = {}
        scores_b = {}

        with score_cols[0]:
            st.markdown("#### Response A scores")
            for criterion in CRITERIA:
                scores_a[criterion] = st.number_input(
                    criterion, min_value=1, max_value=5, value=3,
                    step=1, key=f"a_{criterion}"
                )

        with score_cols[1]:
            st.markdown("#### Response B scores")
            for criterion in CRITERIA:
                scores_b[criterion] = st.number_input(
                    criterion, min_value=1, max_value=5, value=3,
                    step=1, key=f"b_{criterion}"
                )

        st.divider()
        st.subheader("Evidence and reviewer rationale")
        rationale_a = st.text_area(
            "Why did Response A receive these scores?",
            placeholder="Mention the specific parts of the response that support your ratings.",
            height=100,
        )
        rationale_b = st.text_area(
            "Why did Response B receive these scores?",
            placeholder="Mention the specific parts of the response that support your ratings.",
            height=100,
        )

        flag_col_a, flag_col_b = st.columns(2)
        with flag_col_a:
            unsupported_a = st.checkbox(
                "Response A contains a claim that needs fact-checking"
            )
        with flag_col_b:
            unsupported_b = st.checkbox(
                "Response B contains a claim that needs fact-checking"
            )

        notes = st.text_area("Additional reviewer notes (optional)", height=70)
        submitted = st.form_submit_button("Compare and save evaluation", type="primary")

    if submitted:
        missing_fields = []
        if not reviewer.strip():
            missing_fields.append("reviewer name")
        if not question.strip():
            missing_fields.append("question")
        if not response_a.strip():
            missing_fields.append("Response A")
        if not response_b.strip():
            missing_fields.append("Response B")
        if not rationale_a.strip():
            missing_fields.append("rationale for Response A")
        if not rationale_b.strip():
            missing_fields.append("rationale for Response B")

        if missing_fields:
            st.error("Please complete: " + ", ".join(missing_fields) + ".")
        else:
            result = compare_responses(scores_a, scores_b)
            record = {
                "reviewer": reviewer.strip(),
                "question": question.strip(),
                "response_a": response_a.strip(),
                "response_b": response_b.strip(),
                "scores_a": scores_a,
                "scores_b": scores_b,
                "total_a": result["total_a"],
                "total_b": result["total_b"],
                "winner": result["winner"],
                "rationale_a": rationale_a.strip(),
                "rationale_b": rationale_b.strip(),
                "unsupported_a": unsupported_a,
                "unsupported_b": unsupported_b,
                "notes": notes.strip(),
            }
            evaluation_id = save_evaluation(record)
            st.success(f"Evaluation #{evaluation_id} saved successfully.")

            metric_a, metric_b, metric_winner = st.columns(3)
            metric_a.metric("Response A", f'{result["total_a"]}/25')
            metric_b.metric("Response B", f'{result["total_b"]}/25')
            metric_winner.metric("Result", result["winner"])

            chart_data = pd.DataFrame({
                "Response": ["Response A", "Response B"],
                "Score": [result["total_a"], result["total_b"]],
            })
            st.plotly_chart(
                px.bar(
                    chart_data, x="Response", y="Score",
                    range_y=[0, 25], text="Score",
                    title="Response score comparison"
                ),
                use_container_width=True,
            )
            st.info(
                "Reminder: the winner is based on the scores entered by the reviewer. "
                "Check factual claims against reliable evidence before assigning accuracy scores."
            )

with history_tab:
    st.subheader("Saved evaluations")
    history = get_all_evaluations()
    if not history:
        st.info("No evaluations have been saved yet. Add one in the New Evaluation tab.")
    else:
        history_df = pd.DataFrame([
            {
                "ID": item["id"],
                "Date": item["created_at"],
                "Reviewer": item["reviewer"],
                "Question": item["question"],
                "Response A": item["total_a"],
                "Response B": item["total_b"],
                "Winner": item["winner"],
                "A needs fact-check": "Yes" if item["unsupported_a"] else "No",
                "B needs fact-check": "Yes" if item["unsupported_b"] else "No",
            }
            for item in history
        ])
        st.dataframe(history_df, use_container_width=True, hide_index=True)
        st.download_button(
            "⬇️ Download evaluation history as CSV",
            data=history_df.to_csv(index=False).encode("utf-8"),
            file_name="ai_evaluation_history.csv",
            mime="text/csv",
        )

        selected_id = st.selectbox(
            "View full evaluation",
            options=[item["id"] for item in history],
            format_func=lambda value: f"Evaluation #{value}",
        )
        selected = next(item for item in history if item["id"] == selected_id)
        st.markdown(f"**Question:** {selected['question']}")
        detail_a, detail_b = st.columns(2)
        with detail_a:
            st.markdown("#### Response A")
            st.write(selected["response_a"])
            st.write(f"**Score:** {selected['total_a']}/25")
            st.write(f"**Rationale:** {selected['rationale_a']}")
            st.write(f"**Needs fact-check:** {'Yes' if selected['unsupported_a'] else 'No'}")
        with detail_b:
            st.markdown("#### Response B")
            st.write(selected["response_b"])
            st.write(f"**Score:** {selected['total_b']}/25")
            st.write(f"**Rationale:** {selected['rationale_b']}")
            st.write(f"**Needs fact-check:** {'Yes' if selected['unsupported_b'] else 'No'}")
        if selected["notes"]:
            st.markdown(f"**Additional notes:** {selected['notes']}")

with analytics_tab:
    st.subheader("Evaluation analytics")
    history = get_all_evaluations()
    if not history:
        st.info("Save at least one evaluation to see analytics.")
    else:
        analytics_df = pd.DataFrame([
            {
                "Evaluation": f"#{item['id']}",
                "Response A": item["total_a"],
                "Response B": item["total_b"],
                "Winner": item["winner"],
            }
            for item in history
        ])
        total_evaluations = len(analytics_df)
        a_wins = int((analytics_df["Winner"] == "Response A").sum())
        b_wins = int((analytics_df["Winner"] == "Response B").sum())
        ties = int((analytics_df["Winner"] == "Tie").sum())

        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Evaluations", total_evaluations)
        m2.metric("Response A wins", a_wins)
        m3.metric("Response B wins", b_wins)
        m4.metric("Ties", ties)

        long_df = analytics_df.melt(
            id_vars=["Evaluation"],
            value_vars=["Response A", "Response B"],
            var_name="Response",
            value_name="Score",
        )
        st.plotly_chart(
            px.bar(
                long_df, x="Evaluation", y="Score", color="Response",
                barmode="group", range_y=[0, 25],
                title="Scores across saved evaluations"
            ),
            use_container_width=True,
        )

import streamlit as st


def generate_insights(df):

    insights = {}

    insights["best_subject"] = (
        df
        .groupby("Subject")["Score"]
        .mean()
        .idxmax()
    )

    insights["attendance"] = round(
        df["Attendance"].mean(),
        1
    )

    insights["correlation"] = round(
        df["StudyHours"].corr(
            df["Score"]
        ),
        2
    )

    insights["improvement"] = (
        df[
            (df["Score"] < 40)
            |
            (df["Attendance"] < 60)
        ]
    )

    insights["top_students"] = (
        df
        .sort_values(
            "Score",
            ascending=False
        )
        .head(5)
    )

    return insights


def show_insights(insights):

    st.subheader("🧠 Automatic Insights")

    c1, c2 = st.columns(2)

    with c1:

        st.markdown(
            f"""
<div class="insight-card">
<h3>🏆 Best Subject</h3>
<p>{insights["best_subject"]}</p>
</div>
""",
            unsafe_allow_html=True
        )

        st.markdown(
            f"""
<div class="insight-card">
<h3>📅 Average Attendance</h3>
<p>{insights["attendance"]}%</p>
</div>
""",
            unsafe_allow_html=True
        )

    with c2:

        st.markdown(
            f"""
<div class="insight-card">
<h3>📈 Study Hours Impact</h3>
<p>{insights["correlation"]}</p>
</div>
""",
            unsafe_allow_html=True
        )

        st.markdown(
            f"""
<div class="insight-card">
<h3>⚠ Needs Improvement</h3>
<p>{len(insights["improvement"])}</p>
</div>
""",
            unsafe_allow_html=True
        )

    st.subheader("🏅 Top 5 Students")

    st.dataframe(
        insights["top_students"]
    )

    with st.expander(
        "Students Needing Improvement"
    ):

        st.dataframe(
            insights["improvement"]
        )
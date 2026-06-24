import streamlit as st

from utils import (
    load_data,
    clean_missing_values,
    calculate_metrics,
    apply_filters,
    detect_missing,
    generate_top_students,
    generate_pass_fail
)

from charts import (
    subject_chart,
    pass_fail_chart,
    score_distribution,
    study_score,
    correlation_chart
)

from insights import (
    generate_insights,
    show_insights
)

from styles import apply_theme


st.set_page_config(
    page_title="Student Performance Dashboard",
    page_icon="📊",
    layout="wide"
)


def main():

    if "theme" not in st.session_state:
        st.session_state.theme = "Dark"

    st.markdown(
        apply_theme(
            st.session_state.theme
        ),
        unsafe_allow_html=True
    )

    st.title(
        "📊 Student Performance Analysis Dashboard"
    )

    st.sidebar.title(
        "Navigation"
    )

    if st.sidebar.toggle(
        "🌙 Dark Mode",
        value=True
    ):
        st.session_state.theme = "Dark"
    else:
        st.session_state.theme = "Light"

    uploaded = st.sidebar.file_uploader(
        "Upload CSV",
        type=["csv"]
    )

    if uploaded is None:

        st.info(
            "Upload a CSV file to continue."
        )

        st.stop()

    df = load_data(
        uploaded
    )

    missing = detect_missing(
        df
    )

    if len(missing) > 0:

        st.warning(
            "⚠ Missing values detected"
        )

        st.dataframe(
            missing
        )

        if st.button(
            "Clean Missing Values"
        ):
            df = clean_missing_values(
                df
            )

            st.success(
                "Missing values cleaned"
            )

    st.subheader(
        "Dataset Preview"
    )

    st.dataframe(
        df.head()
    )

    gender = st.sidebar.selectbox(
        "Gender",
        ["All"] +
        sorted(
            list(
                df["Gender"].unique()
            )
        )
    )

    subject = st.sidebar.selectbox(
        "Subject",
        ["All"] +
        sorted(
            list(
                df["Subject"].unique()
            )
        )
    )

    filtered = apply_filters(
        df,
        gender,
        subject
    )

    filtered = generate_pass_fail(
        filtered
    )

    metrics = calculate_metrics(
        filtered
    )

    st.subheader(
        "KPI Metrics"
    )

    c1, c2, c3, c4, c5 = st.columns(5)

    c1.metric(
        "Students",
        metrics["students"]
    )

    c2.metric(
        "Average",
        metrics["avg_score"]
    )

    c3.metric(
        "Highest",
        metrics["max_score"]
    )

    c4.metric(
        "Lowest",
        metrics["min_score"]
    )

    c5.metric(
        "Attendance",
        f'{metrics["attendance"]}%'
    )

    st.subheader(
        "Charts"
    )

    subject_chart(
        filtered
    )

    pass_fail_chart(
        filtered
    )

    score_distribution(
        filtered
    )

    study_score(
        filtered
    )

    correlation_chart(
        filtered
    )

    insights = generate_insights(
        filtered
    )

    show_insights(
        insights
    )

    csv = filtered.to_csv(
        index=False
    )

    st.download_button(
        "📥 Download Filtered CSV",
        csv,
        "filtered_students.csv",
        "text/csv"
    )


if __name__ == "__main__":
    main()
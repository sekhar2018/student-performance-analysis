import plotly.express as px
import streamlit as st

def subject_chart(df):

```
subject_avg = (
    df.groupby("Subject")["Score"]
    .mean()
    .reset_index()
)

fig = px.bar(
    subject_avg,
    x="Subject",
    y="Score",
    title="Average Subject Marks",
    text_auto=".1f"
)

fig.update_layout(
    height=450
)

st.plotly_chart(
    fig,
    use_container_width=True
)
```

def pass_fail_chart(df):

```
result = (
    df["Result"]
    .value_counts()
    .reset_index()
)

result.columns = [
    "Result",
    "Count"
]

fig = px.pie(
    result,
    names="Result",
    values="Count",
    title="Pass vs Fail"
)

st.plotly_chart(
    fig,
    use_container_width=True
)
```

def score_distribution(df):

```
fig = px.histogram(
    df,
    x="Score",
    nbins=10,
    title="Score Distribution"
)

st.plotly_chart(
    fig,
    use_container_width=True
)
```

def study_score(df):

```
fig = px.scatter(
    df,
    x="StudyHours",
    y="Score",
    color="Gender",
    size="Attendance",
    hover_name="StudentName",
    hover_data=[
        "Subject"
    ],
    title="Study Hours vs Score"
)

fig.update_layout(
    height=550
)

st.plotly_chart(
    fig,
    use_container_width=True
)
```

def correlation_chart(df):

```
numeric = df[
    [
        "Score",
        "Attendance",
        "StudyHours"
    ]
]

fig = px.imshow(
    numeric.corr(),
    text_auto=True,
    title="Correlation Heatmap"
)

st.plotly_chart(
    fig,
    use_container_width=True
)
```

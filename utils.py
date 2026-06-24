import pandas as pd


def load_data(uploaded_file):
    """
    Load CSV file
    """

    if uploaded_file is None:
        return None

    return pd.read_csv(uploaded_file)


def clean_missing_values(df):
    """
    Fill missing numeric values
    """

    numeric = df.select_dtypes(include="number").columns

    for col in numeric:
        df[col] = df[col].fillna(df[col].mean())

    return df


def calculate_metrics(df):

    metrics = {
        "students": len(df),
        "avg_score": round(df["Score"].mean(), 2),
        "max_score": round(df["Score"].max(), 2),
        "min_score": round(df["Score"].min(), 2),
        "attendance": round(df["Attendance"].mean(), 2),
    }

    return metrics


def apply_filters(
        df,
        gender,
        subject
):

    if gender != "All":
        df = df[
            df["Gender"] == gender
        ]

    if subject != "All":
        df = df[
            df["Subject"] == subject
        ]

    return df


def detect_missing(df):

    missing = df.isnull().sum()

    missing = missing[
        missing > 0
    ]

    return missing


def generate_top_students(df):

    return (
        df
        .sort_values(
            "Score",
            ascending=False
        )
        .head(5)
    )


def generate_pass_fail(df):

    df["Result"] = (
        df["Score"] >= 40
    ).map(
        {
            True: "Pass",
            False: "Fail"
        }
    )

    return df
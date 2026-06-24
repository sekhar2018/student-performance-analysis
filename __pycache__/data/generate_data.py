import pandas as pd
import random

rows=[]

subjects=[
"Math",
"Science",
"English",
"Physics",
"Chemistry",
"social",
"Biology"
]

for i in range(10000):

    rows.append({

        "StudentName":
        f"Student_{i}",

        "Gender":
        random.choice(
            ["Male","Female"]
        ),

        "Subject":
        random.choice(
            subjects
        ),

        "Score":
        random.randint(
            30,
            100
        ),

        "Attendance":
        random.randint(
            50,
            100
        ),

        "StudyHours":
        random.randint(
            1,
            10
        )

    })

df=pd.DataFrame(rows)

df.to_csv(
"data/sample_students.csv",
index=False
)

print("CSV Created")
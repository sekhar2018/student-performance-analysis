def apply_theme(mode="Dark"):
    if mode == "Dark":
        return """
        <style>

        .stApp{
            background:#0E1117;
            color:white;
        }

        .metric-card{
            background:#161B22;
            padding:20px;
            border-radius:15px;
            box-shadow:0 4px 15px rgba(0,0,0,0.3);
            transition:0.3s;
        }

        .metric-card:hover{
            transform:translateY(-4px);
        }

        .insight-card{
            background:#1f2937;
            padding:18px;
            border-radius:14px;
            margin-bottom:15px;
        }

        </style>
        """

    return """
    <style>

    .metric-card{
        background:white;
        padding:20px;
        border-radius:15px;

        box-shadow:
        0 4px 12px rgba(0,0,0,.1);
    }

    .metric-card:hover{
        transform:translateY(-4px);
    }

    .insight-card{
        background:#f3f4f6;
        padding:18px;
        border-radius:14px;
        margin-bottom:15px;
    }

    </style>
    """
import pandas as pd

def load_data(file):
    return pd.read_csv(file)

def count_threats(df):
    return len(df)

def classify_severity(title):
    title = title.lower()

    if "ransomware" in title:
        return "HIGH"

    elif "attack" in title or "breach" in title:
        return "MEDIUM"

    elif "phishing" in title or "malware" in title:
        return "LOW"

    return "INFO"
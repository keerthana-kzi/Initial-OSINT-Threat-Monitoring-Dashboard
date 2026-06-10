import streamlit as st
from analyzer import load_data, classify_severity

df = load_data("../data/threat_posts.csv")

st.title("OSINT Threat Monitoring Dashboard")

st.dataframe(df)

st.subheader("Threat Analysis")

for post in df["title"]:
    severity = classify_severity(post)

    st.write("Threat:", post)
    st.write("Severity:", severity)
    st.divider()
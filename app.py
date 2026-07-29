import streamlit as st
import ollama
import pandas as pd

st.title("🤖 AI Incident Management Assistant")

st.write("Paste your ServiceNow incident below.")

incident = st.text_area(
    "Incident Description",
    height=250
)

if st.button("Analyze Incident"):

    if incident.strip() == "":
        st.warning("Please enter an incident.")
    else:

        prompt = f"""
You are an IT Incident Management expert.

Analyse this incident.

Return:

1. Summary

2. Incident Category

3. Severity

4. Possible Root Cause

5. Suggested Resolution

6. Recommended Support Team

Incident:

{incident}
"""

        with st.spinner("Analyzing Incident..."):

            response = ollama.chat(
                model="llama3.1",
                messages=[
                    {
                        "role":"user",
                        "content":prompt
                    }
                ]
            )

        answer = response["message"]["content"]

        st.subheader("AI Analysis")

        st.markdown(answer)
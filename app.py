import streamlit as st
from crew_system import run_crew
st.set_page_config(page_title="AI Career Intelligence",layout="wide")
st.title("🚀 AI Career Intelligence Crew")
st.write("Multi-Agent System powered by CrewAI + Gemini")

job_role=st.text_input("ENter Job Role")

if st.button("Generate Report"):
    if job_role:
        with st.spinner("Agent working...."):
            result=run_crew(job_role)

        st.success("Report Generated!!")
        st.markdown(result)

    else:
        st.warning("Please enter a job role.")
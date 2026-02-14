import os
from dotenv import load_dotenv
from crewai import Agent,Task,Crew
# from crewai.llms import Gemini
from tools import web_search
from memory_store import save_memory,get_memory
import google.generativeai as genai

load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
llm=genai.GenerativeModel("gemini/gemini-2.5-flash")


research_agent=Agent(
    role="Carrer Research Specialist",
    goal="Find required skills for job role.",
    backstory="You are an expert career researcher who analyzes job descriptions and extracts required skills.",
    llm=llm,
    verbose=True
)

salary_agent=Agent(
    role="Salary Analyst",
    goal="Fetch real salary data using web search",
    backstory="You are a compensation analyst who researches salary benchmarks using online sources.",
    tool=[web_search],
    llm=llm,
    verbose=True
)

market_agent=Agent(
    role="Market Analyst",
    goal="Analyze job demand using web search",
    backstory="You are an expert in labor market analysis and industry growth forecasting.",
    tool=[web_search],
    llm=llm,
    verbose=True
)

roadmap_agent=Agent(
    role="Roadmap Planner",
    goal="create learning roadmap.",
    backstory="You are a senior mentor who designs structured 6–12 month learning plans.",
    llm=llm,
    verbose=True
)

report_agent=Agent(
    role="Report Generator",
    goal="Combine all outputs into structured report.",
    backstory="You are a professional technical writer who creates polished, well-structured reports.",
    llm=llm,
    verbose=True
)

def run_crew(job_role):
    memory_context=get_memory()

    task1=Task(
        description=f"List required skills for {job_role}.",
        expected_output="A structured list of required skills categorized into technical and soft skills.",
        agent=research_agent
    )

    task2=Task(
        description=f"Use web search to find salary data for {job_role} in India and globally.",
        expected_output="Salary breakdown including entry, mid, senior level salaries for India and global average.",
        agent=salary_agent
    )

    task3=Task(
        description=f"Use web search to analyze job market trends for {job_role}.",
        expected_output="Market demand analysis including growth trends and future outlook.",
        agent=market_agent
    )

    task4=Task(
        description=f"Create a 6-12 month roadmpa for {job_role}.",
        expected_output="Step-by-step roadmap with learning phases, tools, and project suggestions.",
        agent=roadmap_agent
    )

    task5=Task(
        description=f"""
        Combine all outputs into a professional report.
        Also consider previous context:
        {memory_context}""",
        expected_output="A well-structured professional career report with headings.",
        agent=report_agent
    )

    crew=Crew(
        agents=[research_agent,salary_agent,market_agent,roadmap_agent,report_agent],
        tasks=[task1,task2,task3,task4,task5],
        verbose=True
    )
    result=crew.kickoff()

    save_memory(f"\n\nReport for {job_role}:\n{result}")

    return result
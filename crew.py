from crewai import Agent, Task, Crew, Process, LLM
from crewai_tools import SerperDevTool, FileWriterTool
from dotenv import load_dotenv
import os

load_dotenv()

# Verify API keys are loaded
gemini_key = os.getenv("GEMINI_API_KEY")
serper_key = os.getenv("SERPER_API_KEY")

if not gemini_key:
    raise ValueError("GEMINI_API_KEY not found in environment variables")
if not serper_key:
    raise ValueError("SERPER_API_KEY not found in environment variables")

print(f"✅ Gemini API Key loaded: {gemini_key[:15]}...")

# LLM Configuration - Explicitly set provider to gemini
try:
    gemini_llm = LLM(
        model="gemini-2.5-flash",
        provider="gemini",  # ← Add this explicitly
        api_key=gemini_key,
        temperature=0.7
    )
    print("✅ Gemini LLM initialized successfully")
except Exception as e:
    print(f"❌ Error initializing Gemini LLM: {e}")
    raise

# Define tools
web_search_tool = SerperDevTool(api_key=serper_key)
file_write_tool = FileWriterTool()

# Define Agents - Make sure ALL agents use gemini_llm
researcher = Agent(
    role="Senior Research Analyst",
    goal='Uncover the most relevant, cutting-edge data on the given topic from the web.',
    backstory='An expert in finding hidden gems of information using search tools.',
    tools=[web_search_tool],
    llm=gemini_llm,  # ← Make sure this is set
    verbose=True,
    allow_delegation=False
)

strategist = Agent(
    role='Content Strategist and Outline Architect',
    goal='Create a highly engaging, structured, and logical outline for the article.',
    backstory='Known for turning scattered research into a coherent and compelling narrative plan.',
    llm=gemini_llm,  # ← Make sure this is set
    verbose=True,
    allow_delegation=False
)

writer = Agent(
    role='Technical Blog Writer',
    goal='Draft a full, well-written, and technically accurate article based on the provided outline.',
    backstory='A professional writer focused on clarity and engaging technical communication.',
    tools=[file_write_tool],
    llm=gemini_llm,  # ← Make sure this is set
    verbose=True,
    allow_delegation=False
)

# Define Tasks
research_task = Task(
    description='Find 5 key points and 3 supporting facts about: {topic}.',
    agent=researcher,
    expected_output='A bulleted list of 5 key points and 3 supporting facts, all sourced from the web search tool.'
)

outline_task = Task(
    description='Create a detailed 4-section outline, including a compelling title and an introduction/conclusion structure for: {topic}.',
    agent=strategist,
    context=[research_task],
    expected_output='A comprehensive Markdown-formatted article outline with headings and bullet points for the title, introduction, 4 main sections, and conclusion.'
)

write_task = Task(
    description='Draft the full article based on the outline and research about: {topic}. Write a comprehensive, engaging article.',
    agent=writer,
    context=[outline_task],
    output_file='output_article.md',
    expected_output='The complete, final article text in clean Markdown format, ready for publication.'
)

# Create the Crew
content_crew = Crew(
    agents=[researcher, strategist, writer],
    tasks=[research_task, outline_task, write_task],
    process=Process.sequential,
    verbose=True,
    memory=False,
    cache=False
)

print("✅ Content Crew initialized successfully")
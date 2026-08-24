import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

# Load environment variables
load_dotenv()

# Create the LLM
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)

# Create the prompt
prompt = ChatPromptTemplate.from_template("""
You are an AI-powered Resume Analyzer.

Analyze the candidate's resume against the job description.

Resume:
{resume}

Job Description:
{job_description}

Provide the following:

1. Overall Match Percentage
2. Matching Skills
3. Missing Skills
4. Candidate Strengths
5. Resume Improvement Suggestions
6. Five Interview Questions the candidate should prepare for

Keep the answer clear and structured.
""")

# Create the chain
chain = prompt | llm

resume = input("Enter your resume: ")

job_description = input("Enter the job description: ")

# Send data to the AI
response = chain.invoke({
    "resume": resume,
    "job_description": job_description
})

# Print the result
print(response.content)
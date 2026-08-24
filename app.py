import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
from pypdf import PdfReader


# Load environment variables
load_dotenv()


# Page configuration
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="centered"
)


# Title
st.title("📄 AI Resume Analyzer")
st.write(
    "Upload your resume and compare it with a job description "
    "using an AI-powered analysis."
)


# Create LLM
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)


# Create prompt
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

For the match percentage, give a number between 0 and 100.

Format the first line exactly like this:

MATCH_SCORE: 85

Keep the answer clear and structured.
""")


# Create LangChain chain
chain = prompt | llm


# Resume upload section
st.subheader("📄 Upload Resume")

uploaded_file = st.file_uploader(
    "Choose your resume in PDF format",
    type=["pdf"]
)


# Extract resume text
resume = ""

if uploaded_file:

    reader = PdfReader(uploaded_file)

    for page in reader.pages:

        text = page.extract_text()

        if text:
            resume += text

    st.success("Resume uploaded successfully!")


# Job description section
st.subheader("💼 Job Description")

job_description = st.text_area(
    "Paste the job description here",
    height=250,
    placeholder="Paste the job requirements here..."
)


# Analyze button
st.divider()

analyze_button = st.button(
    "🔍 Analyze Resume",
    use_container_width=True
)


if analyze_button:

    if not resume:

        st.warning(
            "Please upload your resume first."
        )

    elif not job_description:

        st.warning(
            "Please enter the job description."
        )

    else:

        # Call LLM
        with st.spinner(
            "🤖 AI is analyzing your resume..."
        ):

            response = chain.invoke({
                "resume": resume,
                "job_description": job_description
            })


        # Get AI response
        result = response.content


        # Extract match score
        score = None

        for line in result.splitlines():

            if line.startswith("MATCH_SCORE:"):

                try:

                    score = int(
                        line.split(":")[1].strip()
                    )

                except ValueError:

                    score = None

                break


        # Results section
        st.divider()

        st.header("📊 Resume Analysis")


        # Display score
        if score is not None:

            st.metric(
                label="Resume Match Score",
                value=f"{score}%"
            )


        # Remove score from AI response
        clean_result = result

        for line in result.splitlines():

            if line.startswith("MATCH_SCORE:"):

                clean_result = result.replace(
                    line,
                    ""
                )

                break


        # Display AI analysis
        st.markdown(clean_result)


# Footer
st.divider()

st.caption(
    "Built with Python • LangChain • Groq • GPT-OSS-20B • Streamlit"
)
import streamlit as st
from crew import crew1, rank_all_candidates, jd_crew
import tempfile
import os
import json
from pypdf import PdfReader
from dotenv import load_dotenv

load_dotenv()

# 1. Extract text from PDF
def extract_resume_text(file_path):

    reader = PdfReader(file_path)

    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    return text


# 2. Display structured output
def display_agent_output(output):

    try:
        text = str(output).strip()

        if text.startswith("```"):
            text = text.replace("```json", "")
            text = text.replace("```", "").strip()

        data = json.loads(text)

        if isinstance(data, dict):
            for key, value in data.items():

                st.markdown(f"### {key.replace('_', ' ').title()}")

                if isinstance(value, list):
                    for item in value:
                        st.write("•", item)

                elif isinstance(value, dict):
                    st.json(value)

                else:
                    st.write(value)
        else:
            st.json(data)

    except (json.JSONDecodeError, TypeError):
        st.markdown(str(output))


# 3. Main application
def main():

    st.set_page_config(
        page_title="HR Optimization System",
        page_icon="👨‍💼",
        layout="wide"
        )

    st.title("HR Optimization with Multi-Agent System")
    st.write("AI-powered recruitment automation using CrewAI")

    st.subheader("1. Job Description")

    jd_text = st.text_area(
        "Enter Job Description",
        height=250,
        placeholder="Paste the complete job description here..."
    )

    st.subheader("2. Upload Candidate Resumes")

    resume_files = st.file_uploader(
        "Upload Multiple Resumes (PDF)",
        type=["pdf"],
        accept_multiple_files=True
    )

    if st.button("Analyze Candidates", type="primary"):

        if not jd_text.strip():
            st.warning("Please enter a Job Description.")

        elif not resume_files:
            st.warning("Please upload at least one resume.")

        else:
            st.header("📋 Job Description Analysis")

            with st.spinner("Analyzing Job Description..."):
                jd_result = jd_crew.kickoff(
                    inputs={"job_description": jd_text}
                    )

            display_agent_output(jd_result.raw)

            st.header("HR Recruitment Analysis")

            candidate_reports = []

            # Process resumes one by one
            for index, resume_file in enumerate(resume_files):

                st.divider()

                st.subheader(
                    f"Candidate {index + 1}: {resume_file.name}"
                )

                temp_path = None

                try:

                    with st.spinner(f"Analyzing {resume_file.name}..."):

                        # Save uploaded PDF temporarily
                        with tempfile.NamedTemporaryFile(
                            delete=False,
                            suffix=".pdf"
                        ) as temp_file:

                            temp_file.write(resume_file.getbuffer())
                            temp_path = temp_file.name

                        # Extract resume text
                        resume_text = extract_resume_text(temp_path)

                        if not resume_text.strip():
                            st.error("No readable text found in this PDF.")
                            continue

                        # Run CrewAI
                        result = crew1.kickoff(
                            inputs={
                                "job_description": jd_text,
                                "resume_text": resume_text
                            }
                        )

                    st.success(
                        f"Analysis completed for {resume_file.name}"
                    )

                    # Display agent outputs
                    task_names = [
                        "Resume Analysis",
                        "Candidate Matching",
                        "Interview Questions"
                    ]

                    for i, task_output in enumerate(result.tasks_output[1:]):

                        title = (
                            task_names[i]
                            if i < len(task_names)
                            else f"Task {i + 1}"
                        )

                        with st.expander(title, expanded=True):
                            display_agent_output(task_output.raw)

                    # Collect matching report
                    matching_output = result.tasks_output[2].raw

                    candidate_reports.append(
                        f"Candidate: {resume_file.name}\n"
                        f"Matching Report:\n{matching_output}"
                    )

                except Exception as e:

                    st.error(
                        f"Error analyzing {resume_file.name}: {str(e)}"
                    )

                finally:

                    if temp_path and os.path.exists(temp_path):
                        os.remove(temp_path)

            # Final ranking AFTER processing all resumes
            if candidate_reports:

                st.divider()
                st.header("🏆 Final Candidate Ranking")

                try:

                    with st.spinner("Ranking all candidates..."):

                        ranking_result = rank_all_candidates(
                            jd_text,
                            "\n\n".join(candidate_reports)
                        )

                    display_agent_output(ranking_result.raw)

                except Exception as e:

                    st.error(f"Ranking Error: {str(e)}")

if __name__ == "__main__":
    main()

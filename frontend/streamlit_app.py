import streamlit as st
import requests

st.set_page_config(
    page_title="AI Resume Analyzer",
    layout="wide"
)

st.title("🤖 AI Resume Analyzer")

uploaded_file = st.file_uploader(
    "Upload Resume PDF",
    type=["pdf"]
)

job_description = st.text_area(
    "Paste Job Description",
    height=250
)

if st.button("Analyze Resume"):

    if uploaded_file is not None:

        with st.spinner("Analyzing Resume..."):
            try:
                response = requests.post(
                    "http://127.0.0.1:8000/analyze",
                    files={
                        "file": (
                            uploaded_file.name,
                            uploaded_file,
                            "application/pdf"
                        )
                    },
                    data={
                        "job_description": job_description
                    },
                    timeout=60
                )
                response.raise_for_status()
                result = response.json()
            except Exception as exc:
                st.error(f"Failed to connect to backend: {exc}")
                st.stop()

        st.divider()

        st.header("📊 Resume Analysis Report")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "ATS Score",
                f"{result.get('score', 0)}%"
            )

        with col2:
            st.metric(
                "Matching Skills",
                len(result.get("matching_skills", []))
            )

        with col3:
            st.metric(
                "Job Matching",
                result.get("job_matching", "N/A")
            )

        st.subheader("✅ Matching Skills")

        if result.get("matching_skills"):
            for skill in result["matching_skills"]:
                st.success(skill)
        else:
            st.warning("No matching skills found")

        st.subheader("❌ Missing Skills")

        if result.get("missing_skills"):
            for skill in result["missing_skills"]:
                st.error(skill)
        else:
            st.success("No missing skills")

        st.subheader("💪 Strengths")

        if result.get("strengths"):
            for strength in result["strengths"]:
                st.info(strength)

        st.subheader("💡 Suggestions")

        if result.get("suggestions"):
            for suggestion in result["suggestions"]:
                st.warning(suggestion)

    else:
        st.error("Please upload a resume PDF")
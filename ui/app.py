import streamlit as st
import requests

API_URL = "http://localhost:8000/analyze-resume/"

st.set_page_config(page_title="AI Resume Screener", layout="centered")

st.title("📄 AI Resume Screener")
st.write("Upload a resume and paste a job description to analyze the match.")

resume_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

job_description = st.text_area(
    "Paste Job Description",
    height=200,
    placeholder="Looking for a Python developer with NLP and ML experience..."
)

if st.button("Analyze Resume"):
    if resume_file is None or not job_description.strip():
        st.warning("Please upload a resume and provide a job description.")
    else:
        with st.spinner("Analyzing resume..."):
            files = {
                "resume": (resume_file.name, resume_file, "application/pdf")
            }
            data = {
                "job_description": job_description
            }

            try:
                response = requests.post(API_URL, files=files, data=data)
            except requests.exceptions.ConnectionError:
                st.error("Could not connect to the backend API. Is it running?")
                st.stop()

            if response.status_code == 200:
                result = response.json()

                st.success("Analysis Complete")

                # Main Score
                st.metric("Final Match Score", f"{result.get('final_score', 0)}%")
                
                # Breakdown
                col1, col2 = st.columns(2)
                with col1:
                    st.metric("Keyword Match (Hard Skills)", f"{result.get('keyword_score', 0)}%")
                    st.caption("Based on exact skill matches.")
                with col2:
                    st.metric("Semantic Match (Context)", f"{result.get('semantic_score', 0)}%")
                    st.caption("Based on AI understanding of experience.")

                st.divider()

                st.subheader("Section Scores (Semantic)")
                # Handle case where section scores might be missing or different
                section_scores = result.get("section_scores", {})
                if section_scores:
                    cols = st.columns(len(section_scores))
                    for idx, (sec, score) in enumerate(section_scores.items()):
                        with cols[idx]:
                            st.write(f"**{sec.capitalize()}**")
                            st.write(f"{score}%")

                st.divider()
                
                c1, c2 = st.columns(2)
                with c1:
                    st.subheader("✅ Matched Skills")
                    matched = result.get("matched_skills", [])
                    if matched:
                        for s in matched:
                            st.write(f"- {s}")
                    else:
                        st.write("No direct matches found.")
                        
                with c2:
                    st.subheader("⚠️ Missing Skills")
                    missing = result.get("missing_skills_ranked", [])
                    if missing:
                        for skill in missing:
                            st.write(f"- {skill}")
                    else:
                        st.write("No major missing skills detected.")

            else:
                st.error(f"Failed to analyze resume. Status: {response.status_code}")
                st.text(response.text)

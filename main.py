import streamlit as st
from agents.data_researcher import extract_project_info
from agents.bullet_writer import generate_bullets
from agents.humanizer import humanize_bullets

st.set_page_config(
    page_title="CrewAI Resume Bullet Generator",
    page_icon="💼",
    layout="centered"
)

st.markdown("<h1 style='text-align: center; color: #4B0082;'>💼 CrewAI Resume Bullet Generator</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: gray;'>Generate professional resume bullets using multi-agent AI workflow</p>", unsafe_allow_html=True)
st.write("---")

with st.form("project_form"):
    project_name = st.text_input("Project Name")
    role = st.text_input("Your Role in Project")
    technologies = st.text_input("Technologies Used (comma separated)")
    responsibilities = st.text_area("Responsibilities (comma separated)")
    achievements = st.text_area("Achievements / Results (comma separated)")
    ats_keywords = st.text_input("Optional ATS Keywords (comma separated)")
    
    submitted = st.form_submit_button("Generate Bullets")

if submitted:
    if project_name and role and technologies:
        raw_input = {
            "project_name": project_name,
            "role": role,
            "technologies": technologies,
            "responsibilities": responsibilities,
            "achievements": achievements
        }
        ats_list = [k.strip() for k in ats_keywords.split(",")] if ats_keywords else None

        # CrewAI multi-agent workflow with loading spinner
        with st.spinner('Generating your resume bullets... ⏳'):
            project_info = extract_project_info(raw_input)
            bullets = generate_bullets(project_info, ats_list)
            final_bullets = humanize_bullets(bullets)

        if final_bullets:
            st.success("✅ Bullets Generated Successfully!")
            for b in final_bullets:
                st.markdown(f"- {b}")
            
            st.download_button(
                label="Download Bullets as TXT",
                data="\n".join(final_bullets),
                file_name=f"{project_name.replace(' ','_')}_bullets.txt",
                mime="text/plain"
            )
        else:
            st.error("⚠️ Failed to generate bullets. Please try again.")
    else:
        st.warning("Please fill in at least Project Name, Role, and Technologies.")

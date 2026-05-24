import streamlit as st
from PIL import Image

st.set_page_config(
    page_title="Reetu H Jeeral",
    page_icon="✨",
    layout="wide"
)

# LOAD CSS
with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# LOAD PROFILE IMAGE
profile = Image.open("images/profile1.jpg")

# HERO SECTION
col1, col2 = st.columns([1.2,1])

with col1:

    st.markdown("""
    <div style='padding-top:90px;'>

    <div class='main-title'>
    REETU H JEERAL
    </div>

    <div class='main-title gradient-text'>
    AI Developer
    </div>

    <div class='subtitle'>

    Crafting intelligent and interactive
    digital experiences using Python,
    AI and modern technologies.

    </div>

    <br>

    <a href='https://github.com/Reetudev'
    target='_blank'
    class='custom-button'>
    GitHub
    </a>

    """, unsafe_allow_html=True)

    # RESUME DOWNLOAD BUTTON
    with open("resume/resume.pdf", "rb") as pdf_file:
        PDFbyte = pdf_file.read()

    st.download_button(
        label="📄 Download Resume",
        data=PDFbyte,
        file_name="Reetu_H_Jeeral_Resume.pdf",
        mime="application/pdf"
    )

    st.markdown("</div>", unsafe_allow_html=True)

with col2:

    st.markdown("<div class='profile-img'>", unsafe_allow_html=True)
    st.image(profile, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

st.markdown("<hr>", unsafe_allow_html=True)

# ABOUT SECTION
st.markdown("""
<div class='section-title'>
About Me
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class='glass-card'>

I'm a BCA student passionate about
AI, Machine Learning, Streamlit
development and futuristic web technologies.

I love building cinematic and intelligent
digital experiences that combine elegant
design with modern technology.

</div>
""", unsafe_allow_html=True)

st.markdown("<br><br>", unsafe_allow_html=True)

# SKILLS SECTION
st.markdown("""
<div class='section-title'>
Skills
</div>
""", unsafe_allow_html=True)

skills = [
    "Python",
    "C",
    "Java",
    "HTML",
    "CSS",
    "JavaScript",
    "SQL",
    "Machine Learning",
    "Streamlit",
    "GitHub",
    "Docker",
    "Kubernetes",
    "DBMS",
    "Data Structures"
]

skills_html = ""

for skill in skills:
    skills_html += f"<span class='skill-badge'>{skill}</span>"

st.markdown(skills_html, unsafe_allow_html=True)

st.markdown("<hr>", unsafe_allow_html=True)

# PROJECTS SECTION
st.markdown("""
<div class='section-title'>
Featured Projects
</div>
""", unsafe_allow_html=True)

projects = [

    {
        "emoji":"🤖",
        "title":"AI Banking Chatbot",
        "desc":"AI powered banking chatbot with modern dark UI and intelligent response automation.",
        "github":"https://github.com/Reetudev",
        "live":"#"
    },

    {
        "emoji":"📊",
        "title":"Employee Attrition Prediction",
        "desc":"Machine learning project for employee attrition prediction and analytics.",
        "github":"https://github.com/Reetudev",
        "live":"https://attrition-project-5mwjxfsckl7yctrrvuilqk.streamlit.app/"
    },

    {
        "emoji":"🧠",
        "title":"Student Segmentation Project",
        "desc":"Interactive student segmentation project with analytics and visualization.",
        "github":"https://github.com/Reetudev/student-segmentation-project/tree/main",
        "live":"https://student-segmentation-project-5h6ucldtkvpcarnbuzdluu.streamlit.app/"
    },

    {
        "emoji":"☁️",
        "title":"Cloud IDE Project",
        "desc":"Cloud-based coding environment built using Streamlit.",
        "github":"https://github.com/Reetudev/cloud-ide-project/tree/main",
        "live":"https://cloud-ide-project-u7yzcxo4g9zpnihvgq86lw.streamlit.app/"
    }
]

for project in projects:

    st.markdown(f"""
    <div class='glass-card'>

    <div class='project-emoji'>
    {project['emoji']}
    </div>

    <div class='project-title'>
    {project['title']}
    </div>

    <br>

    <div class='project-desc'>
    {project['desc']}
    </div>

    <br>

    <a href='{project['github']}'
    target='_blank'
    class='custom-button'>
    GitHub
    </a>

    <a href='{project['live']}'
    target='_blank'
    class='custom-button'>
    Live Demo
    </a>

    </div>

    <br><br>
    """, unsafe_allow_html=True)

# CONTACT SECTION
st.markdown("<hr>", unsafe_allow_html=True)

st.markdown("""
<div class='section-title'>
Contact
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class='glass-card'>

📧 Email:
reetuhjeeral7@gmail.com

<br><br>

💻 GitHub:
https://github.com/Reetudev

<br><br>

🔗 LinkedIn:
https://www.linkedin.com/in/reetu-h-jeeral-6b6b12328

</div>
""", unsafe_allow_html=True)

# FOOTER
st.markdown("""
<div class='footer'>
Designed and Developed by Reetu H Jeeral ✨
</div>
""", unsafe_allow_html=True)
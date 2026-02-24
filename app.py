import streamlit as st
from utils.llm import query_model
from utils.prompts import roadmap_prompt, interview_prompt, resume_prompt, project_prompt

st.set_page_config(page_title="AI Career Copilot", layout="wide")

# Dark Theme Styling
st.markdown("""
<style>
/* ===== Animated Career Insight Card ===== */

.custom-card {
    background: linear-gradient(135deg, #1e293b, #0f172a);
    padding: 1.5rem;
    border-radius: 20px;
    border: 1px solid #334155;
    box-shadow: 0px 10px 25px rgba(0,0,0,0.5);
    animation: fadeIn 1s ease-in-out;
}

@keyframes fadeIn {
    from { opacity: 0; transform: translateY(10px); }
    to { opacity: 1; transform: translateY(0); }
}

/* REMOVE TOP WHITE SPACE */
.block-container {
    padding-top: 1rem !important;
    padding-bottom: 1rem !important;
}

/* Remove header spacing */
header {visibility: hidden;}
footer {visibility: hidden;}

/* Remove default toolbar spacing */
[data-testid="stToolbar"] {
    display: none;
}


/* ================= GLOBAL ================= */

.stApp {
    background: linear-gradient(135deg, #0f172a, #020617);
    color: white !important;
}

/* Make ALL text white */
html, body, [class*="css"]  {
    color: white !important;
}

/* ================= SIDEBAR ================= */

section[data-testid="stSidebar"] {
    background-color: #0f172a !important;
}

section[data-testid="stSidebar"] * {
    color: white !important;
}

/* ================= INPUT FIELDS ================= */

input, textarea {
    background-color: #1e293b !important;
    color: white !important;
    border-radius: 10px !important;
    border: 1px solid #334155 !important;
    padding: 10px !important;
}

/* Placeholder text */
input::placeholder {
    color: #94a3b8 !important;
}

/* ================= SELECT BOX ================= */

div[data-baseweb="select"] > div {
    background-color: #1e293b !important;
    border-radius: 10px !important;
    border: 1px solid #334155 !important;
    color: white !important;
}

/* ================= BUTTON ================= */

.stButton > button {
    background: linear-gradient(90deg, #6366f1, #8b5cf6);
    color: white !important;
    border-radius: 10px;
    padding: 0.6rem 1.5rem;
    font-weight: 600;
    border: none;
    transition: 0.3s ease;
}

.stButton > button:hover {
    background: linear-gradient(90deg, #4f46e5, #7c3aed);
    transform: scale(1.05);
    box-shadow: 0px 4px 15px rgba(99, 102, 241, 0.5);
}

/* ================= CARD ================= */

.custom-card {
    background-color: #111827;
    padding: 2rem;
    border-radius: 15px;
    box-shadow: 0 10px 30px rgba(0,0,0,0.4);
}

</style>
""", unsafe_allow_html=True)

st.title("🚀 AI Learning & Career Assistance")
st.write("Your Smart AI Assistant for Career Growth")

menu = st.sidebar.selectbox(
    "Choose Feature",
    ["Smart Chat", "Career Roadmap", "Project Ideas", "Resume Analyzer", "Mock Interview"]
)

# Chat with Memory
if menu == "Smart Chat":

    if "messages" not in st.session_state:
        st.session_state.messages = []

    st.markdown('<div class="custom-card">', unsafe_allow_html=True)    

    user_input = st.text_input("Ask something")

    if st.button("Send") and user_input:
        st.session_state.messages.append(("You", user_input))

        with st.spinner("Thinking..."):
            response = query_model(user_input)

        st.session_state.messages.append(("AI", response))
    st.markdown('</div>', unsafe_allow_html=True)    

    for role, msg in st.session_state.messages:
        st.write(f"**{role}:** {msg}")


elif menu == "Career Roadmap":
    st.markdown('<div class="custom-card">', unsafe_allow_html=True)
    goal = st.text_input("Enter your career goal")

    if st.button("Generate Roadmap"):
        with st.spinner("Generating..."):
            prompt = roadmap_prompt(goal)
            response = query_model(prompt)
        st.success(response)
    st.markdown('</div>', unsafe_allow_html=True)    


elif menu == "Project Ideas":
    st.markdown('<div class="custom-card">', unsafe_allow_html=True)
    domain = st.text_input("Enter domain (Healthcare, Finance, AI...)")

    if st.button("Generate Projects"):
        with st.spinner("Generating..."):
            prompt = project_prompt(domain)
            response = query_model(prompt)
        st.success(response)
    st.markdown('</div>', unsafe_allow_html=True)    


elif menu == "Resume Analyzer":
    st.markdown('<div class="custom-card">', unsafe_allow_html=True)

    resume = st.text_area("Paste your resume")

    if st.button("Analyze Resume"):
        with st.spinner("Analyzing..."):
            prompt = resume_prompt(resume)
            response = query_model(prompt)
        st.success(response)
    st.markdown('</div>', unsafe_allow_html=True)    


elif menu == "Mock Interview":
    st.markdown('<div class="custom-card">', unsafe_allow_html=True)
    role = st.text_input("Enter job role")

    if st.button("Generate Questions"):
        with st.spinner("Generating..."):
            prompt = interview_prompt(role)
            response = query_model(prompt)
        st.success(response)
    st.markdown('</div>', unsafe_allow_html=True)    
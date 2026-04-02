import streamlit as st
import random
import time

st.set_page_config(page_title="AI Interview Coach", layout="wide")

# -------------------- CUSTOM CSS --------------------
st.markdown("""
<style>

/* -------------------- BACKGROUND -------------------- */
.stApp {
    background: linear-gradient(
        rgba(0, 0, 0, 0.75),
        rgba(0, 0, 0, 0.75)
    ),
    url("https://images.unsplash.com/photo-1551836022-d5d88e9218df");
    background-size: cover;
    background-position: center;
}

/* -------------------- MAIN TITLE -------------------- */
.main-title {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
    color: black;
}

/* -------------------- SIDEBAR -------------------- */
section[data-testid="stSidebar"] {
    background: linear-gradient(to bottom, #2563eb, #60a5fa);
}

/* Sidebar text */
section[data-testid="stSidebar"] * {
    color: black !important;
}

/* Sidebar dropdown box */
section[data-testid="stSidebar"] div[data-baseweb="select"] {
    background-color: #1e40af !important;  /* Dark blue box */
    border-radius: 8px !important;
    border: 2px solid white !important;
}

/* Selected text inside dropdown */
section[data-testid="stSidebar"] div[data-baseweb="select"] span {
    color: white !important;
    font-weight: bold !important;
}

/* Dropdown options list */
ul[role="listbox"] li {
    background-color: #f1f5f9 !important;  /* Light background for readability */
    color: black !important;
    font-weight: normal !important;
}

/* -------------------- CHAT MESSAGES -------------------- */
[data-testid="stChatMessage"] {
    background-color: rgba(0, 0, 0, 0.7) !important;
    color: black !important;
    padding: 15px;
    border-radius: 12px;
}

/* -------------------- INPUT BOX -------------------- */
input, textarea {
    background-color: rgba(255,255,255,0.9) !important;
    color: black !important;
}

/* -------------------- GENERAL TEXT -------------------- */
h1, h2, h3, h4, h5, h6, p, span, label {
    color: white !important;
}

/* -------------------- BUTTON -------------------- */
div.stButton > button:first-child {
    background-color: #22c55e !important;
    color: white !important;
    font-size: 18px !important;
    border-radius: 10px !important;
    border: none !important;
}

</style>
""", unsafe_allow_html=True)
# -------------------- LOGIN SYSTEM --------------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

def login():
    st.title("🔐 Login to AI Interview Coach")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username == "admin" and password == "1234":
            st.session_state.logged_in = True
            st.success("Login successful!")
            st.rerun()
        else:
            st.error("Invalid credentials")

if not st.session_state.logged_in:
    login()
    st.stop()

# -------------------- SIDEBAR --------------------
st.sidebar.title("🎯 Interview Settings")

mode = st.sidebar.selectbox(
    "Select Interview Type",
    ["HR Interview", "Technical Interview", "Networking Interview"]
)

# Reset button
if st.sidebar.button("🔄 Reset Interview"):
    st.session_state.clear()
    st.rerun()

# -------------------- QUESTIONS --------------------
questions = {
    "HR Interview": [
        "Tell me about yourself.",
        "What are your strengths?",
        "What are your weaknesses?",
        "Why should we hire you?",
        "Where do you see yourself in 5 years?"
    ],
    "Technical Interview": [
        "What is Object Oriented Programming?",
        "Explain recursion.",
        "What is polymorphism?",
        "Difference between stack and queue.",
        "What is time complexity?"
    ],
    "Networking Interview": [
        "What is a router?",
        "Explain TCP vs UDP.",
        "What is DNS?",
        "What is DHCP?",
        "What is VLAN?"
    ]
}

keywords = {
    "Object Oriented Programming": ["class", "object", "inheritance"],
    "recursion": ["function", "call", "base"],
    "router": ["network", "ip"],
}

# -------------------- SESSION STATE --------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "score" not in st.session_state:
    st.session_state.score = 0

if "question_count" not in st.session_state:
    st.session_state.question_count = 0

if "start_time" not in st.session_state:
    st.session_state.start_time = None

# -------------------- TITLE --------------------
st.markdown('<p class="main-title">🤖 AI Interview Coach</p>', unsafe_allow_html=True)

# Show current mode clearly
st.markdown(f"### 🎯 Current Mode: **{mode}**")

# -------------------- PROGRESS BAR --------------------
progress = min(st.session_state.question_count / 10, 1.0)
st.progress(progress)

# -------------------- CHAT HISTORY --------------------
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# -------------------- START INTERVIEW --------------------
if st.button("▶ Start Interview"):
    question = random.choice(questions[mode])
    st.session_state.current_question = question
    st.session_state.question_count += 1
    st.session_state.start_time = time.time()

    st.session_state.messages.append({"role": "assistant", "content": question})

    with st.chat_message("assistant"):
        st.write(question)

# -------------------- USER INPUT --------------------
user_input = st.chat_input("Type your answer...")

if user_input:

    # Time taken
    time_taken = int(time.time() - st.session_state.start_time)

    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.write(user_input)

    # -------------------- SCORING --------------------
    score = min(len(user_input.split()) // 3, 10)

    bonus = 0
    for key in keywords:
        if key.lower() in st.session_state.current_question.lower():
            for word in keywords[key]:
                if word in user_input.lower():
                    bonus += 1

    score = min(score + bonus, 10)
    st.session_state.score += score

    # -------------------- FEEDBACK --------------------
    if score >= 8:
        feedback = "🌟 Excellent answer!"
    elif score >= 5:
        feedback = "👍 Good answer, add more depth."
    else:
        feedback = "⚠ Needs improvement."

    # -------------------- NEXT QUESTION --------------------
    next_question = random.choice(questions[mode])
    st.session_state.current_question = next_question

    response = f"""
⏱ Time Taken: {time_taken} sec  
📊 Score: {score}/10  

{feedback}

👉 Next Question:  
{next_question}
"""

    st.session_state.messages.append({"role": "assistant", "content": response})

    with st.chat_message("assistant"):
        st.write(response)

# -------------------- SIDEBAR STATS --------------------
st.sidebar.subheader("📊 Total Score")
st.sidebar.write(st.session_state.score)

st.sidebar.subheader("📝 Questions Answered")
st.sidebar.write(st.session_state.question_count)
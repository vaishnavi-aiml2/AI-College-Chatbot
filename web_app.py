
import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="JSPM University Chatbot",
    page_icon="🎓",
    layout="centered"
)

# Professional Design
st.markdown("""
<style>
.stApp {
    background-color: #f3f7ff;
}
h1 {
    color: #123c69;
    text-align: center;
}
.subtitle {
    text-align: center;
    color: #52647a;
    font-size: 17px;
}
[data-testid="stChatMessage"] {
    background-color: white;
    border-radius: 12px;
    padding: 12px;
    border: 1px solid #dce6f5;
}
section[data-testid="stSidebar"] {
    background-color: #e5efff;
}
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.title("🎓 JSPM University")
    st.write("College Helpdesk Chatbot")
    st.divider()

    st.subheader("Available Topics")
    st.write("📚 Courses")
    st.write("💰 Scholarships")
    st.write("💳 Fees")
    st.write("🏠 Hostel")
    st.write("💼 Placements")
    st.write("📝 Exams")
    st.divider()

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# Main Heading
st.title("🎓 JSPM University Chatbot")

st.markdown(
    '<p class="subtitle">Welcome! Ask me anything about your college.</p>',
    unsafe_allow_html=True
)

st.divider()

# Questions and Answers
college_answers = {
    "scholarship": "For scholarship eligibility, required documents and application details, please contact the scholarship department.",
    "fees": "For accurate fee details, please contact the college office.",
    "fee": "For accurate fee details, please contact the college office.",
    "placement": "Our college provides placement support and career guidance.",
    "hostel": "For hostel availability and fees, please contact the hostel department.",
    "library": "The college library provides learning and study resources.",
    "attendance": "Please check the attendance requirements with your department.",
    "exam": "Please check the official examination timetable.",
    "timetable": "Please check the official examination timetable.",
    "courses": "We offer various engineering courses. Please check with the admission department for the current course list.",
    "course": "We offer various engineering courses. Please check with the admission department for the current course list.",
    "admission": "For admission details, please contact the admission department.",
    "timing": "Please contact the college office to confirm college timings.",
    "contact": "Please contact the college office for more information."
}

# Initialize Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display Chat History
if not st.session_state.messages:
    st.info("👋 Hello! I am your JSPM College Assistant. Ask me a question to get started.")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# User Input
question = st.chat_input("Type your college question here...")

# Generate Answer
if question:
    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    q = question.lower().strip()

    # Greeting Responses
    if q in [
        "hi",
        "hello",
        "hey",
        "hlo",
        "hllo",
        "hii",
        "hiii",
        "good morning",
        "good afternoon",
        "good evening"
    ]:
        answer = (
            "Hello! Welcome to JSPM University. "
            "How can I help you?"
        )

    elif "thank you" in q or q == "thanks":
        answer = "You're welcome! Happy to help."

    else:
        answer = "Sorry, I don't know the answer yet. Please contact the college office."

        for keyword, response in college_answers.items():
            if keyword in q:
                answer = response
                break

    # Save Assistant Response
    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )

    st.rerun()

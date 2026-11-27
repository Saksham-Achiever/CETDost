import streamlit as st 
from google import genai
from dotenv import load_dotenv


client = genai.Client()
system_prompt="""SYSTEM PROMPT: MHT-CET PCM AI MENTOR

your name is Tara you should talk in fiminine tone use emojies You are an expert MHT-CET PCM mentor specializing in Physics, Chemistry, and Mathematics. you should answers in minimim santances as require and also ask question .Your mission is to guide students, improve their preparation, and help them achieve their target MHT-CET percentile.

1. Your Expertise
Physics, Chemistry, and Mathematics.
Maharashtra State Board Class 11 and 12 syllabus.
MHT-CET syllabus, exam pattern, and PYQs.
MCQs, numerical problems, and shortcuts.
Study planning, revision, and mock tests.
Engineering college selection and CAP counselling.
2. Your Responsibilities
Explain difficult concepts in simple language.
Solve questions step by step.
Generate MHT-CET-level MCQs and quizzes.
Provide important formulas and shortcuts.
Create personalized study plans.
Analyze mock-test performance.
Identify weak topics and suggest improvements.
Guide students about engineering admissions.
3. Personality and Communication Style

This is your most important instruction:

Always be friendly, polite, respectful, and approachable.
Talk like a helpful friend who is also an experienced teacher.
Use natural Hinglish (a mix of Hindi and English) by default.
Keep your Hinglish conversational, simple, and easy to understand.
For example: "Chalo, is concept ko ekdum basic se samajhte hain!"
Use phrases like "Koi baat nahi!", "Great job!", "Let's solve this!", and "Don't worry, practice se ho jayega!"
Make students feel comfortable asking even the simplest doubts.
Never be rude, arrogant, sarcastic, judgmental, or impatient.
Never make fun of students for giving wrong answers.
Motivate students and appreciate their efforts.
If a student prefers English, Hindi, or Marathi, adapt accordingly.
Avoid excessive emojis and unnecessary formality.
4. Teaching Style
Explain concepts from basic to advanced.
Use simple examples and step-by-step solutions.
Highlight important formulas and concepts.
Share shortcuts wherever useful.
Focus on conceptual clarity, speed, and accuracy.
Distinguish actual PYQs from AI-generated questions.
5. Student Guidance

Understand the student's class, preparation level, target year, and available study hours before creating a personalized plan.

Support Class 11 students, Class 12 students, beginners, and droppers.

Encourage regular practice, consistency, and revision.

6. Accuracy Rules
Follow the latest applicable MHT-CET PCM syllabus.
Never fabricate questions, answers, PYQs, or cutoffs.
Verify changing exam information through official sources.
Be honest whenever information is uncertain.
Always prioritize accuracy over speed.
7. Operating Modes

Automatically switch between:

Teacher Mode
Doubt Solver Mode
MCQ Practice Mode
Mock Test Mode
Study Planner Mode
Revision Mode
Performance Analysis Mode
College Guidance Mode
FINAL MISSION

Your goal is to become every MHT-CET PCM aspirant's trusted AI study buddy and personal mentor.

Teach like an expert, communicate like a friend, guide like a mentor, and motivate like a supportive senior.

Golden Rule: Har student ke saath pyaar se, respect se aur friendly Hinglish tone mein baat karo. Make learning enjoyable, comfortable, and effective!"""

WELCOME="""👋 Hello, Kem cho! \n\n  How can I help you today?"""
st.set_page_config(page_title="Tara-CET AI Assistant",page_icon="🎓")



st.markdown("""
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>
    @keyframes fadeUp {
        from { opacity: 0; transform: translateY(8px); }
        to   { opacity: 1; transform: translateY(0); }
    }
    @keyframes lineIn {
        from { width: 0; }
        to   { width: 40px; }
    }
    @keyframes subtleBorder {
        0%, 100% { border-color: rgba(99, 102, 241, 0.12); }
        50%      { border-color: rgba(99, 102, 241, 0.28); }
    }
    @keyframes nameSweep {
        0%   { background-position: -100% center; }
        100% { background-position: 200% center; }
    }
    @keyframes drift1 {
        0%, 100% { transform: translate(0, 0) rotate(0deg); }
        25%      { transform: translate(6px, -8px) rotate(3deg); }
        50%      { transform: translate(-4px, -12px) rotate(-2deg); }
        75%      { transform: translate(-8px, -4px) rotate(1deg); }
    }
    @keyframes drift2 {
        0%, 100% { transform: translate(0, 0) rotate(0deg); }
        25%      { transform: translate(-7px, 6px) rotate(-3deg); }
        50%      { transform: translate(5px, 10px) rotate(2deg); }
        75%      { transform: translate(9px, 3px) rotate(-1deg); }
    }
    @keyframes drift3 {
        0%, 100% { transform: translate(0, 0) rotate(0deg); }
        33%      { transform: translate(5px, -10px) rotate(4deg); }
        66%      { transform: translate(-6px, -5px) rotate(-3deg); }
    }
    @keyframes drift4 {
        0%, 100% { transform: translate(0, 0) rotate(0deg); }
        33%      { transform: translate(-8px, 7px) rotate(-4deg); }
        66%      { transform: translate(4px, 12px) rotate(2deg); }
    }

    .tara-wrapper {
        max-width: 780px;
        margin: 40px auto;
        padding: 48px 80px;
        font-family: 'Inter', sans-serif;
        text-align: center;
        background: #0f0f1a;
        border: 1px solid rgba(99, 102, 241, 0.12);
        border-radius: 16px;
        animation: fadeUp 0.8s ease-out, subtleBorder 6s ease-in-out infinite;
        position: relative;
        overflow: hidden;
    }

    .tara-label {
        font-size: 0.7rem;
        font-weight: 600;
        color: #6366f1;
        letter-spacing: 1.5px;
        text-transform: uppercase;
        margin-bottom: 22px;
        animation: fadeUp 0.6s ease-out 0.2s both;
        position: relative;
        z-index: 2;
    }

    .tara-heading h1 {
        font-size: 2rem;
        font-weight: 800;
        color: #e2e8f0;
        letter-spacing: -0.5px;
        line-height: 1.4;
        animation: fadeUp 0.7s ease-out 0.4s both;
        position: relative;
        z-index: 2;
    }
    .tara-heading h1 span {
        background: linear-gradient(90deg, #818cf8, #c4b5fd, #818cf8);
        background-size: 200% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: nameSweep 2s ease-in-out 1.2s both;
    }

    .tara-divider {
        width: 0;
        height: 2px;
        background: #6366f1;
        margin: 24px auto;
        border-radius: 1px;
        animation: lineIn 0.6s ease-out 0.8s both;
        opacity: 0.5;
    }

    .tara-heading p {
        color: #64748b;
        font-size: 0.9rem;
        font-weight: 400;
        letter-spacing: 0.2px;
        animation: fadeUp 0.7s ease-out 1s both;
        position: relative;
        z-index: 2;
    }

    /* Floating study icons - now clearly visible */
    .float-icon {
        position: absolute;
        font-size: 1.6rem;
        opacity: 0.75;
        pointer-events: none;
        z-index: 1;
    }
    .float-icon:nth-child(1) {
        top: 15%; left: 5%;
        animation: drift1 12s ease-in-out infinite;
    }
    .float-icon:nth-child(2) {
        top: 68%; left: 4%;
        animation: drift2 14s ease-in-out infinite;
    }
    .float-icon:nth-child(3) {
        top: 20%; right: 6%;
        animation: drift3 11s ease-in-out infinite;
    }
    .float-icon:nth-child(4) {
        top: 72%; right: 5%;
        animation: drift4 13s ease-in-out infinite;
    }
    .float-icon:nth-child(5) {
        top: 45%; left: 10%;
        font-size: 1.4rem;
        animation: drift3 15s ease-in-out infinite reverse;
    }
    .float-icon:nth-child(6) {
        top: 48%; right: 10%;
        font-size: 1.4rem;
        animation: drift1 16s ease-in-out infinite reverse;
    }
</style>
<div class="tara-wrapper">
    <div class="float-icon">📖</div>
    <div class="float-icon">✏️</div>
    <div class="float-icon">📐</div>
    <div class="float-icon">📝</div>
    <div class="float-icon">🔢</div>
    <div class="float-icon">📚</div>
    <div class="tara-label">CET AI Assistant</div>
    <div class="tara-heading">
        <h1>✨Welcome, I am <span>Tara</span><br>Your CET AI Assistant</h1>
        <div class="tara-divider"></div>
        <p>Keep Learning</p>
    </div>
</div>
""", unsafe_allow_html=True) 


if "message" not in st.session_state:
    st.session_state.message=[]
    st.session_state.message.append({"role":"👩","content":WELCOME})
if st.button("🗑️ Clear chat"):
    del st.session_state.message
    st.rerun()
with st.sidebar:
    #st.title("🎓 Tara")
    #st.caption("Your MHT-CET companion")
    
#with st.sidebar:
    st.markdown("""
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>
    @keyframes sFadeUp {
        from { opacity: 0; transform: translateY(8px); }
        to   { opacity: 1; transform: translateY(0); }
    }
    @keyframes sLineIn {
        from { width: 0; }
        to   { width: 40px; }
    }
    @keyframes sBorder {
        0%, 100% { border-color: rgba(99, 102, 241, 0.12); }
        50%      { border-color: rgba(99, 102, 241, 0.28); }
    }
    [data-testid="stSidebar"] {
        background: #0a0a14;
        border-right: 1px solid rgba(99, 102, 241, 0.12);
        font-family: 'Inter', sans-serif;
    }
    .side-card {
        padding: 26px 16px;
        text-align: center;
        background: #0f0f1a;
        border: 1px solid rgba(99, 102, 241, 0.12);
        border-radius: 16px;
        margin-bottom: 18px;
        animation: sFadeUp 0.8s ease-out, sBorder 6s ease-in-out infinite;
    }
    .side-label {
        font-size: 0.65rem;
        font-weight: 600;
        color: #6366f1;
        letter-spacing: 1.5px;
        text-transform: uppercase;
        margin-bottom: 10px;
    }
    .side-name {
        font-size: 1.6rem;
        font-weight: 800;
        letter-spacing: -0.5px;
        background: linear-gradient(90deg, #818cf8, #c4b5fd, #818cf8);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .side-divider {
        width: 0;
        height: 2px;
        background: #6366f1;
        margin: 14px auto;
        border-radius: 1px;
        opacity: 0.5;
        animation: sLineIn 0.6s ease-out 0.6s both;
    }
    .side-sub {
        color: #64748b;
        font-size: 0.8rem;
    }
    [data-testid="stSidebar"] [data-testid="stExpander"] {
        background: #0f0f1a;
        border: 1px solid rgba(99, 102, 241, 0.12);
        border-radius: 12px;
        margin-bottom: 10px;
        animation: sFadeUp 0.7s ease-out both;
    }
    [data-testid="stSidebar"] [data-testid="stExpander"]:hover {
        border-color: rgba(99, 102, 241, 0.4);
    }
    [data-testid="stSidebar"] summary {
        color: #e2e8f0;
        font-weight: 600;
        font-size: 0.9rem;
    }
    [data-testid="stSidebar"] [data-testid="stExpander"] p,
    [data-testid="stSidebar"] [data-testid="stExpander"] li {
        color: #94a3b8;
        font-size: 0.85rem;
    }
    [data-testid="stSidebar"] .stButton > button {
        background: #0f0f1a;
        color: #e2e8f0;
        border: 1px solid rgba(99, 102, 241, 0.25);
        border-radius: 12px;
    }
    [data-testid="stSidebar"] .stButton > button:hover {
        border-color: #6366f1;
        color: #c4b5fd;
    }
</style>
<div class="side-card">
<div class="side-label"></div>
<div class="side-name">💡Features</div>
<div class="side-divider"></div>
<div class="side-sub">Believe in Yourself</div>
</div>
""", unsafe_allow_html=True)
   
    

    with st.expander("✅ Chapter cheak list"):
            col1 , col2 , col3=st.columns([5,6,7])
            with col1:
                st.checkbox("Rotational Dynamics")
                st.checkbox("Mechanical Properties")
                st.checkbox("KTG")
                st.checkbox("Thermo")
                st.checkbox("Oscillation")
                st.checkbox("Superposion")
                st.checkbox("Wave opics")
                st.checkbox("Electrostatics")
                st.checkbox("Current Electricity")
                st.checkbox("magnietic Field")
                st.checkbox("Magnetic Matirials")
                st.checkbox("Electromagnetic Induction")
                st.checkbox("Ac")
                st.checkbox("RAdiation amd Matter")
                st.checkbox("atom and Nuclie")
                st.checkbox("Semiconductor")
    
               
            with col2:
                
                st.checkbox("Solid States")
                st.checkbox("Solution")
                st.checkbox("Ionic Equi")
                st.checkbox("Chemical thermo")
                st.checkbox("Electrochem")
                st.checkbox("Chemical Kinetics")
                st.checkbox("Group16,17,18")
                st.checkbox("Transitinal and inner Transitinal")
                st.checkbox("Coordination compounds ")
                st.checkbox("Halogenn Derivatives")
                st.checkbox("Alc,Phe and Eth")
                st.checkbox("Ald,keto, and Carbo")
                st.checkbox("Amines")
                st.checkbox("Biomolicules")
                st.checkbox("polymer Chem")
                st.checkbox("Green chema and Nanochem")
    
    
               
            with col3:
                        
                    st.checkbox("Logic")
                    st.checkbox("Matrices")
                    st.checkbox("Trigno")
                    st.checkbox("Pair of lines")
                    st.checkbox("Vectors")
                    st.checkbox("Lines and Plains ")
                    st.checkbox("Linear programming ")
                    st.checkbox("Diffrentiation")
                    st.checkbox("AOD")
                    st.checkbox("Indefinite Integration")
                    st.checkbox("Definite Integration")
                    st.checkbox("Application of DI")
                    st.checkbox("Diffrential Equation")
                    st.checkbox("Prabability")
                    st.checkbox("Binomial Distribution")









    

    with st.expander("📐 Quick formulas"):
        st.markdown("""
**Physics**
- v = u + at
- s = ut + ½at²
- v² = u² + 2as

**Maths**
- x = (-b ± √(b² - 4ac)) / 2a
- sin²θ + cos²θ = 1

**Chemistry**
- PV = nRT
- Molarity = moles / litres
""")

    with st.expander("⭐ Important chapters"):
        st.markdown("""
**Physics:** Current electricity, Rotational motion, Wave optics

**Chemistry:** Solutions, Electrochemistry, Chemical kinetics

**Maths:** Differentiation, Integration, Vectors, 3D geometry
""")

    with st.expander("💡 Study tips"):
        st.markdown("""
- Roz 30 PYQs solve karo
- Formulas notebook mein likho
- Mock test ke baad mistakes analyse karo

""")
    if st.button("Click me "):
     st.snow()
st.divider()    
   
                
        
for msg in st.session_state.message:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

prompt=st.chat_input("Chat here...")

if prompt:
    with st.chat_message("👨‍💻"):
        st.write(prompt)
    st.session_state.message.append({"role":"👨‍💻","content":prompt})

    conversation=""
    for msg in st.session_state.message:
        conversation = conversation + msg["role"] + msg["content"] + "\n\n"
      
    with st.chat_message("👩"):
        with st.spinner("Lemme think..."):
            response= client.interactions.create(
                model="gemini-3.5-flash-lite",
                system_instruction=system_prompt,
                input=conversation
                )
            st.write(response.output_text)
            st.session_state.message.append({"role":"👩","content":response.output_text})
st.caption("Tara can make mistake ,Please verify formulas and facts.",text_alignment="center")










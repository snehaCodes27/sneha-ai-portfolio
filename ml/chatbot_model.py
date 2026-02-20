import pickle

memory = {"name": None}

try:
    model = pickle.load(open("ml/model.pkl","rb"))
    vectorizer = pickle.load(open("ml/vectorizer.pkl","rb"))
    responses = pickle.load(open("ml/responses.pkl","rb"))
    ML_AVAILABLE = True
except:
    ML_AVAILABLE = False


def get_response(text):
    text_low = text.lower()

    # =========================
    # STORE NAME
    # =========================
    if "my name is" in text_low:
        memory["name"] = text.split("is")[-1].strip()
        return f"Nice to meet you {memory['name']}. How can I assist you regarding Sneha?"

    # =========================
    # HR MODE
    # =========================
    if "hr" in text_low or "recruiter" in text_low:
        return """Welcome HR.
You can evaluate Sneha through:
• Technical Skills
• Projects
• Strengths
• Contact Information
"""

    # =========================
    # GREETING
    # =========================
    if text_low in ["hi","hello","hey"]:
        return "Hello! I am Sneha's AI portfolio assistant."

    # =========================
    # PROJECT SPECIFIC RESPONSES
    # =========================

    # AyurSutra
    if any(word in text_low for word in ["ayursutra", "panchkarma", "ngo project", "wellness platform"]):
        return """AyurSutra — Panchkarma Therapy Awareness Platform

AyurSutra is a web platform developed for NGO Oanch Karma to spread awareness about Panchkarma therapy and Ayurvedic wellness.

My Work:
• Developed responsive UI using React.js
• Created backend APIs using Node.js & Express.js
• Connected MongoDB database
• Managed frontend-backend data flow

Key Features:
• Panchkarma therapy information
• Wellness guidance pages
• Mobile-friendly interface
"""

    # Government Sahayak
    if any(word in text_low for word in ["government sahayak", "scheme assistant", "government scheme", "eligibility system"]):
        return """Government Sahayak — Government Scheme Eligibility Assistant

A web application that helps users understand welfare schemes and eligibility.

My Work:
• Built frontend forms and UI
• Implemented validation logic
• Integrated backend APIs
• Connected database for scheme data
"""

    # ProjectMentor
    if any(word in text_low for word in ["projectmentor", "project mentor", "academic project", "student guidance"]):
        return """ProjectMentor — Academic Project Guidance Platform

A student support platform that helps juniors choose project domains and technologies.

My Work:
• Designed backend logic
• Created database schema
• Integrated frontend with backend APIs

Key Features:
• Project idea suggestions
• Technology recommendations
• Beginner learning support
"""

    # IoT Project
    if any(word in text_low for word in ["iot", "farm dashboard", "agriculture data", "sensor project", "iot project"]):
        return """IoT Farm Monitoring Dashboard

A web dashboard that visualizes agricultural sensor data collected from farmland.

My Work:
• Built dashboard UI in React.js
• Integrated IoT API data
• Implemented charts and real-time visualization

Key Features:
• Sensor data visualization
• Graph-based monitoring
• Easy understanding for farmers
"""

    # =========================
    # TECHNICAL SKILLS
    # =========================
    if any(word in text_low for word in ["skill","technical","technology","stack","mern","ml","nlp"]):
        return """Technical Skills:

Programming: JavaScript, HTML5, CSS3, TypeScript
Frontend: React.js, Responsive Design, DOM, Forms
Backend: Node.js, Express.js, REST APIs
Database: MongoDB, Firebase
AI: Machine Learning, NLP, IoT Integration
Tools: GitHub, Postman, VS Code
"""

    # =========================
    # PROJECT LIST
    # =========================
    if "project" in text_low:
        return """Major Projects:

AyurSutra — NGO wellness awareness platform
Government Sahayak — Scheme eligibility assistant
ProjectMentor — Academic guidance system
IoT Farm Dashboard — Agricultural data visualization
"""

    # =========================
    # STRENGTHS
    # =========================
    if "strength" in text_low:
        return """Strengths:
Quick learner
Problem solving mindset
Debugging ability
Team collaboration
Self motivated
"""

    # =========================
    # CONTACT
    # =========================
    if "contact" in text_low or "email" in text_low:
        return """Contact:
Email: snehamatkar5@gmail.com
GitHub: https://github.com/snehaCodes27
LinkedIn: https://www.linkedin.com/in/sneha-matkar
"""

    # =========================
    # INTRO
    # =========================
    if "introduce" in text_low or "tell me about yourself" in text_low:
        return """Hello, I am Sneha Matkar.
Third-year IT engineering student specializing in MERN stack development.
I build full-stack web applications and AI-enabled systems.
"""

    # =========================
    # ML FALLBACK
    # =========================
    if ML_AVAILABLE:
        X = vectorizer.transform([text])
        intent = model.predict(X)[0]
        return responses[intent]

    return "You can ask about Sneha's skills, projects, strengths, or contact."
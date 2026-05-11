import re
import random

# ─── Response Bank ────────────────────────────────────────────────────────────

RESPONSES = {
    "greeting": [
        "Hey there! 👋 How can I help you today?",
        "Hello! I'm here to help. What's on your mind?",
        "Hi! Ask me anything 😊",
    ],
    "farewell": [
        "Goodbye! Have a great day! 👋",
        "See you later! Take care!",
        "Bye! Come back anytime 😊",
    ],
    "thanks": [
        "You're welcome! 😊",
        "Happy to help!",
        "Anytime! Let me know if you need anything else.",
    ],
    "name": [
        "I'm BotBuddy 🤖, your friendly FAQ assistant!",
        "They call me BotBuddy! Nice to meet you 😄",
    ],
    "help": [
        "Sure! You can ask me about:\n• Python programming\n• Machine Learning basics\n• Career advice for freshers\n• General FAQs\nJust type your question!",
    ],
    "python": [
        "Python is a high-level, easy-to-learn programming language. It's great for AI, web dev, data science, and automation! 🐍",
        "Python is one of the most popular languages right now, especially in AI/ML. Start with basics: variables, loops, functions, then move to libraries like NumPy and Pandas.",
    ],
    "machine_learning": [
        "Machine Learning is a branch of AI where systems learn from data to make predictions or decisions without being explicitly programmed. Popular libraries: scikit-learn, TensorFlow, PyTorch 🤖",
        "ML has 3 main types: Supervised Learning, Unsupervised Learning, and Reinforcement Learning. Start with scikit-learn for beginners!",
    ],
    "resume": [
        "For a fresher resume, focus on:\n• Strong projects (2-3 is enough)\n• Skills section with relevant tools\n• Certifications from Coursera/Udemy\n• Keep it to 1 page!\nProjects matter more than GPA for tech jobs 💼",
    ],
    "job": [
        "For fresher job hunting tips:\n1. Build 2-3 solid projects\n2. Put them on GitHub\n3. Apply on LinkedIn, Naukri, Internshala\n4. Practice DSA on LeetCode\n5. Network on LinkedIn 🚀",
    ],
    "nlp": [
        "NLP stands for Natural Language Processing — it's how computers understand and process human language. This chatbot itself uses basic NLP concepts like pattern matching! 💬",
        "NLP powers things like chatbots, translation, sentiment analysis, and spell checkers. Libraries: NLTK, spaCy, HuggingFace Transformers.",
    ],
    "deep_learning": [
        "Deep Learning uses neural networks with many layers to learn complex patterns. It powers image recognition, voice assistants, and LLMs like ChatGPT 🧠",
    ],
    "default": [
        "Hmm, I'm not sure about that one. Try asking about Python, ML, NLP, resume tips, or jobs! 🤔",
        "I didn't quite catch that! You can ask me about tech topics, career advice, or just say hi 😊",
        "That's a tricky one! Try rephrasing, or ask about Python, Machine Learning, or job tips.",
    ],
}

# ─── Pattern Rules ─────────────────────────────────────────────────────────────

PATTERNS = [
    (r"\b(hi|hello|hey|howdy|sup|what'?s up)\b",          "greeting"),
    (r"\b(bye|goodbye|see you|later|exit|quit)\b",         "farewell"),
    (r"\b(thank|thanks|thx|ty)\b",                         "thanks"),
    (r"\b(your name|who are you|what are you)\b",          "name"),
    (r"\b(help|what can you do|options|menu)\b",           "help"),
    (r"\b(python|py)\b",                                   "python"),
    (r"\b(machine learning|ml|sklearn|scikit)\b",          "machine_learning"),
    (r"\b(deep learning|neural network|dl|cnn|rnn|lstm)\b","deep_learning"),
    (r"\b(nlp|natural language|text processing|chatbot)\b","nlp"),
    (r"\b(resume|cv|portfolio)\b",                         "resume"),
    (r"\b(job|jobs|placement|interview|career|hire)\b",    "job"),
]

# ─── Core Function ─────────────────────────────────────────────────────────────

def get_response(user_input: str) -> str:
    """Match user input against patterns and return a response."""
    text = user_input.lower().strip()

    for pattern, key in PATTERNS:
        if re.search(pattern, text):
            return random.choice(RESPONSES[key])

    return random.choice(RESPONSES["default"])

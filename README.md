# 🤖 BotBuddy – Rule-Based FAQ Chatbot

A simple yet effective FAQ chatbot built with Python and Streamlit. Uses **pattern matching with Regular Expressions (regex)** to understand user queries and respond intelligently.

## 🔥 Features
- Pattern matching using Python `re` module
- Covers topics: Python, ML, NLP, Deep Learning, Resume Tips, Job Hunting
- Clean chat UI built with Streamlit
- Easy to extend with new topics

## 🛠️ Tech Stack
- **Python 3.x**
- **Streamlit** – for the web UI
- **re (regex)** – for NLP pattern matching

## 🚀 How to Run

```bash
# 1. Clone the repo
git clone https://github.com/your-username/botbuddy-chatbot
cd botbuddy-chatbot

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app
streamlit run app.py
```

Then open `http://localhost:8501` in your browser.

## 📁 Project Structure
```
botbuddy-chatbot/
├── chatbot.py        # Core chatbot logic (patterns + responses)
├── app.py            # Streamlit UI
├── requirements.txt  # Dependencies
└── README.md
```

## 💡 How It Works
1. User types a message
2. Input is converted to lowercase and matched against regex patterns
3. If a pattern matches → a random response from that category is returned
4. If no match → a fallback "default" response is shown

## 🧩 How to Add New Topics
In `chatbot.py`:
1. Add responses to the `RESPONSES` dict under a new key
2. Add a regex pattern to the `PATTERNS` list

---
Made with ❤️ using Python

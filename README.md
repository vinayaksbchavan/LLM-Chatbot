# 🤖 LLM Chatbot using LangChain & Groq

A conversational AI chatbot built with LangChain and Groq's free LLM API. The chatbot remembers the full conversation history and responds like a human assistant.

## 📌 Overview
This project demonstrates how to build a simple but powerful chatbot using a Large Language Model (LLM). It uses Groq's free API to run Llama 3.3 model and LangChain to manage conversation memory.

## 🚀 Tech Stack
- **Language:** Python
- **LLM:** Llama 3.3 70B (via Groq API)
- **Framework:** LangChain
- **API:** Groq (Free)

## ✨ Features
- Conversational AI with memory (remembers previous messages)
- Fast responses using Groq's inference engine
- Simple command line interface
- Easy to extend and customize

## 🛠️ How to Run

**Step 1 — Get free Groq API key**
- Go to [console.groq.com](https://console.groq.com)
- Sign up for free and create an API key

**Step 2 — Clone the repo**
```bash
git clone https://github.com/vinayaksbchavan/LLM-Chatbot.git
cd LLM-Chatbot
```

**Step 3 — Install dependencies**
```bash
pip install -r requirements.txt
```

**Step 4 — Setup environment**
- Create a `.env` file in the project folder
- Add your Groq API key:
```
GROQ_API_KEY=your_api_key_here
```

**Step 5 — Run**
```bash
python app.py
```

## 💬 Example
```
🤖 AI Chatbot is ready! Type 'exit' to quit.

You: hi
Bot: Hi! Nice to meet you. How can I help you today?

You: explain machine learning
Bot: Machine learning is a subset of AI that enables computers to learn from data...

You: exit
Bye!
```

## 👤 Author
https://www.linkedin.com/in/vinayak-chavanit/
**Vinayak Chavan**  
MSc Data Science & Big Data Analytics — MIT World Peace University  
[LinkedIn](https://www.linkedin.com/in/vinayaksbchavan) | [GitHub](https://github.com/vinayaksbchavan)

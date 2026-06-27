# 🧠 Groq Streamlit AI Suite

![Groq AI Suite Banner](assets/repo_banner.png)

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/streamlit-v1.0%2B-ff4b4b.svg)](https://streamlit.io/)
[![Groq API](https://img.shields.io/badge/Groq-Llama%203.3-orange.svg)](https://groq.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A powerful, lightweight, and modern collection of artificial intelligence applications built with **Streamlit** and powered by the blazing-fast **Groq Cloud API** (utilizing the `llama-3.3-70b-versatile` model).

This repository contains two main applications to help you process text and hold natural conversational interactions.

---

## 🚀 Key Features

1. **AI Text Summarizer & Q&A Tool (`app.py`)**
   - **Instant Summarization**: Paste articles, notes, or long documents and generate neat, structured summaries in seconds.
   - **Interactive Q&A**: Ask custom questions based strictly on the text provided, perfect for studying or quick document analysis.
2. **Session-Memory Chatbot (`groq-streamlit-chatbot/app.py`)**
   - **Continuous Chat**: A sleek, ChatGPT-like conversational assistant.
   - **Context Retention**: Maintains complete conversation history in Streamlit session state, allowing for natural, context-aware dialogues.
3. **Command Line Playground (`chat.py`)**
   - A minimalist script to quickly test model completions directly from your terminal.

---

## 📁 Repository Structure

```text
.
├── assets/
│   └── repo_banner.png        # Repository cover banner
├── groq-streamlit-chatbot/
│   ├── app.py                 # Interactive chatbot UI
│   └── requirements.txt       # Sub-app dependencies
├── .gitignore                 # Standard git ignore definitions
├── app.py                     # AI Text Summarizer & Q&A UI
├── chat.py                    # Terminal chat tester
├── requirements.txt           # Main suite dependencies
└── README.md                  # Project documentation (this file)
```

---

## 🛠️ Setup & Installation

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
cd YOUR_REPO_NAME
```

### 2. Create a Virtual Environment

It is recommended to run Python applications inside a virtual environment to manage dependencies:

```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

Install the required Python packages:

```bash
pip install -r requirements.txt
```

---

## 🔑 Groq API Key Configuration

To ensure maximum security, **your API key is never hardcoded**. The applications support three convenient ways to load your API Key:

### Option A: Local Streamlit Secrets (Recommended for Local Dev)
Create a `.streamlit` folder at the root of the project (or inside `groq-streamlit-chatbot/`), then create a `secrets.toml` file:

```toml
# .streamlit/secrets.toml
GROQ_API_KEY = "your_actual_groq_api_key_here"
```

> [!NOTE]
> `.streamlit/secrets.toml` is automatically ignored by Git (listed in `.gitignore`) so you won't accidentally leak it online.

### Option B: Environment Variable
Export the API key in your terminal session before launching the application:

```bash
# Windows (cmd)
set GROQ_API_KEY=your_actual_groq_api_key_here

# Windows (PowerShell)
$env:GROQ_API_KEY="your_actual_groq_api_key_here"

# macOS/Linux
export GROQ_API_KEY="your_actual_groq_api_key_here"
```

### Option C: Sidebar Input Fallback
If the application detects no API key via secrets or environment variables, a secure text input will appear automatically in the sidebar when running the app. You can safely paste your key there to activate the application session.

---

## 🏃 Running the Applications

### 📝 AI Text Summarizer & Q&A

Run the root application from the main directory:

```bash
streamlit run app.py
```

### 🤖 Chatbot (with Memory)

Navigate to the sub-folder or run it directly:

```bash
streamlit run groq-streamlit-chatbot/app.py
```

### 💻 Command Line Tester

Simply run the script with your python interpreter:

```bash
python chat.py
```

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

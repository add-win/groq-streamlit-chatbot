# 🤖 Groq Streamlit Chatbot

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/streamlit-v1.0%2B-ff4b4b.svg)](https://streamlit.io/)
[![Groq API](https://img.shields.io/badge/Groq-Llama%203.3-orange.svg)](https://groq.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A lightweight, modern, and responsive AI chatbot application built with **Streamlit** and powered by the blazing-fast **Groq Cloud API** (utilizing the `llama-3.3-70b-versatile` model).

This chatbot maintains continuous conversation history in Streamlit session state, allowing for natural, context-aware dialogues.

---

## 🚀 Features

- **Continuous Chat**: A sleek, ChatGPT-like conversational assistant.
- **Context Retention**: Maintains complete conversation history in Streamlit session state.
- **Blazing Fast**: Powered by Groq's high-speed Llama 3.3-70b-versatile inference engine.
- **Secure Key Handling**: Support for multiple API key configuration methods, ensuring keys are never hardcoded.

---

## 📁 Repository Structure

```text
.
├── .devcontainer/             # Dev container configuration
├── .gitignore                 # Standard git ignore definitions
├── app.py                     # Main interactive chatbot UI
├── requirements.txt           # Main dependencies
└── README.md                  # Project documentation (this file)
```

---

## 🛠️ Setup & Installation

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/groq-streamlit-chatbot.git
cd groq-streamlit-chatbot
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

To ensure maximum security, **your API key is never hardcoded**. The application supports two convenient ways to load your API Key:

### Option A: Local Streamlit Secrets (Recommended for Local Dev)
Create a `.streamlit` folder at the root of the project, then create a `secrets.toml` file:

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

---

## 🏃 Running the Application

Start the chatbot application from the main directory:

```bash
streamlit run app.py
```

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

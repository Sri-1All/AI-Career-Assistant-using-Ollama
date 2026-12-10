# CareerAI – AI Career Assistant

**CareerAI** is an AI-powered career assistance application designed to help users improve their technical knowledge, prepare for interviews, and build stronger resumes. It uses **Large Language Models (LLMs)** through Ollama to provide interactive, context-aware responses across different career-related tasks.

Built with Python and Streamlit, CareerAI brings multiple career preparation tools together in a single, user-friendly interface.

## ✨ Features

### 1. Programming Tutor
- Understand programming concepts with clear explanations.
- Get assistance with coding questions and debugging.
- Learn technical topics through interactive conversations.

### 2. Technical Interview Preparation
- Practice technical interview questions.
- Understand programming and computer science concepts.
- Get explanations to strengthen technical knowledge.

### 3. Resume Assistant
- Improve resume content and descriptions.
- Get suggestions for presenting technical skills and projects.
- Create clear, professional and ATS-friendly resume content.

### 4. HR Interview Preparation
- Practice frequently asked HR interview questions.
- Improve the clarity and structure of answers.
- Prepare natural and confident interview responses.

### 5. Chat History Management
- Automatically save conversations.
- Access previous conversations.
- Rename and delete chat sessions.
- Start new conversations for different topics.

## 🧠 Large Language Model (LLM)

CareerAI uses **Qwen 2.5 (1.5B)**, a lightweight Large Language Model, running locally through **Ollama**.

The LLM processes user queries and generates relevant responses based on the selected career assistance feature.

**How it works:**
1. The user submits a question through the Streamlit interface.
2. The application sends the conversation and relevant system instructions to the LLM.
3. Ollama runs the Qwen 2.5 model locally and generates a response.
4. The generated response is displayed in the chat interface.
5. Conversation history is saved for future access.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application logic and backend |
| Streamlit | Interactive web interface |
| Ollama | Local LLM execution |
| Qwen 2.5 (1.5B) | Language model for response generation |
| CSS | Interface styling |
| JSON | Local conversation history storage |
| Git & GitHub | Version control and source code management |

## 📸 Application Screenshots

### Main Dashboard
<!-- Add your dashboard screenshot here -->
![CareerAI Dashboard](screenshots/dashboard.png)

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.12 or later
- Ollama installed on your system
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/Sri-1All/AI-Career-Assistant-using-Ollama.git
```

```bash
cd AI-Career-Assistant-using-Ollama
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Install and Run the LLM

Download Ollama from [https://ollama.com/](https://ollama.com/).

Pull the Qwen 2.5 model:

```bash
ollama pull qwen2.5:1.5b
```

Make sure the Ollama service is running before starting the application.

### 6. Launch CareerAI

```bash
streamlit run app.py
```

The application will open in your browser, usually at:

`http://localhost:8501`

## 📁 Project Structure

```text
AI-Career-Assistant-using-Ollama/
│
├── .streamlit/
│   └── config.toml
│
├── assets/
│   └── logo.png
│
├── config/
│   └── settings.py
│
├── data/
│   └── chat_history.json
│
├── utils/
│   ├── chat_storage.py
│   └── llm.py
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 🎯 Project Objective

The objective of CareerAI is to make career preparation more accessible by combining programming assistance, technical interview practice, resume improvement, and HR interview preparation into one AI-powered platform.

## 👩‍💻 Developed By

**Srividya A**


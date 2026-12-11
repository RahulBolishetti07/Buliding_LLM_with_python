# 📚 AI-Powered Study Assistant

An interactive AI-powered Study Assistant developed using **Python, Gradio, and Google Gemini API**. This application helps students understand complex topics through simple explanations or detailed academic responses.

Users can choose between two AI personalities — **Friendly** and **Academic** — for a personalized learning experience.

## 🚀 Features

- 🤖 **AI-Powered Learning:** Generates intelligent answers using Google Gemini API.
- 😊 **Friendly Mode:** Explains complex topics in simple language using real-world examples and analogies.
- 🎓 **Academic Mode:** Provides structured, detailed, and professional explanations.
- ⚡ **Real-Time Responses:** Generates answers based on user questions.
- 💻 **Interactive UI:** Simple and user-friendly interface built with Gradio.
- 🧹 **Clear Option:** Easily clear questions and responses.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Gradio | User interface |
| Google Gemini API | AI response generation |
| Google GenAI SDK | Gemini integration |
| Google Colab | Development environment |

## 📸 Application Screenshots

### Study Assistant Interface

![Study Assistant Interface](study-assistant-demo.webp)

The application allows users to enter questions, select their preferred personality, and receive AI-generated explanations.

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/RahulBolishetti07/Buliding_LLM_with_python.git
```

### 2. Navigate to the Project Folder

```bash
cd Buliding_LLM_with_python
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Gemini API Key

Get your API key from [Google AI Studio](https://aistudio.google.com/).

**Windows PowerShell:**

```powershell
$env:GEMINI_API_KEY="YOUR_API_KEY"
```

**Linux / macOS:**

```bash
export GEMINI_API_KEY="YOUR_API_KEY"
```

**Important:** Never upload your API key to GitHub.

### 5. Run the Application

```bash
python app.py
```

Open the local Gradio URL displayed in your terminal.

## 📂 Project Structure

```text
Buliding_LLM_with_python/
│
├── app.py
├── Study_Assistant.ipynb
├── requirements.txt
├── README.md
├── .gitignore
└── study-assistant-demo.webp
```

## 🧠 How It Works

1. User enters a question in the input textbox.
2. User selects Friendly or Academic personality.
3. The application selects the corresponding system prompt.
4. The question and system prompt are sent to Google Gemini API.
5. Gemini generates an AI-powered response.
6. The response is displayed in the Gradio interface.

## 🎯 Project Objective

The objective of this project is to make learning easier and more interactive using Generative AI.

This project demonstrates practical knowledge of:

- Large Language Models (LLMs)
- Generative AI Integration
- Prompt Engineering
- Python Programming
- API Integration
- Interactive AI Application Development

## 🔮 Future Enhancements

- Voice-based question input.
- Conversation history.
- PDF upload and document-based question answering.
- Retrieval-Augmented Generation (RAG).
- Public web application deployment.

## 👨‍💻 Author

**Rahul Bolishetti**

B.Tech – Computer Science and Engineering

[GitHub](https://github.com/RahulBolishetti07) | [LinkedIn](https://www.linkedin.com/in/rahul-bolishetti-a085ab363)

---

⭐ If you find this project useful, consider giving this repository a star!

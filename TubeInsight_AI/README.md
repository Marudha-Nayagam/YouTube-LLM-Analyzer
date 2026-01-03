# 🎥 TubeInsight AI – YouTube Video Analyzer using LLMs

TubeInsight AI is an **AI-powered Streamlit application** that analyzes YouTube videos using Large Language Models (LLMs).  
It automatically fetches video transcripts, restores punctuation, and generates intelligent responses such as **summaries, insights, or answers** based on user prompts.

---

## 🚀 Features

- 📺 Extract transcripts from YouTube videos  
- ✍️ Restore punctuation using a deep learning model  
- 🤖 Analyze content with Google Gemini LLM  
- 🧠 Support custom prompts: summaries, insights, Q&A  
- 🌐 Interactive Streamlit interface  
- 🔐 Secure API key management via `.env`

---

## 🛠️ Tech Stack

- **Python** – Core programming language  
- **Streamlit** – Web application framework  
- **Google Gemini (Generative AI)** – Large Language Model  
- **youtube-transcript-api** – Extract video transcripts  
- **deepmultilingualpunctuation** – Punctuation restoration  
- **python-dotenv** – Environment variable management  
- **Conda** – Virtual environment management  

---

## 📁 Project Structure

```text
TubeInsightAI/
│
├── app.py                 # Main Streamlit application
├── .env                   # API keys (ignored by GitHub)
├── .gitignore             # Git ignore rules
├── requirements.txt       # Python dependencies
└── README.md              # Project documentation

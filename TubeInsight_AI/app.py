import streamlit as st
import os
import google.generativeai as genai
from youtube_transcript_api import YouTubeTranscriptApi
from deepmultilingualpunctuation import PunctuationModel
from dotenv import load_dotenv


# Load variables from .env file
load_dotenv(override=True)


# ------------------ Page Config ------------------
st.set_page_config(
    page_title="TubeInsight AI",
    page_icon="🎥",
    layout="centered"
)

st.title("🎥 TubeInsight AI")
st.caption("AI-powered YouTube Video Analyzer using LLMs")

# ------------------ API Key ------------------

api_key = os.getenv("GOOGLE_API_KEY")


if not api_key:
    st.error("❌ GOOGLE_API_KEY not found. Please set it as an environment variable.")
    st.stop()

genai.configure(api_key=api_key)

# ------------------ Helper Functions ------------------
def get_video_id(url):
    return url.split("watch?v=")[-1]


@st.cache_resource
def load_punctuation_model():
    return PunctuationModel()


def fetch_transcript(video_id):
    api = YouTubeTranscriptApi()
    transcript = api.fetch(video_id)
    return " ".join(line.text for line in transcript)


# ------------------ User Inputs ------------------
youtube_url = st.text_input(
    "📺 Enter YouTube Video URL",
    placeholder="https://www.youtube.com/watch?v=xxxx"
)

user_prompt = st.text_area(
    "🧠 Enter your prompt",
    placeholder="Summarize this video in 5 bullet points"
)

analyze_btn = st.button("🚀 Analyze Video")

# ------------------ Main Logic ------------------
if analyze_btn:

    if not youtube_url or not user_prompt:
        st.warning("Please provide both YouTube URL and prompt.")
        st.stop()

    with st.spinner("Fetching transcript..."):
        try:
            video_id = get_video_id(youtube_url)
            transcript_text = fetch_transcript(video_id)
        except Exception as e:
            st.error(f"Failed to fetch transcript: {e}")
            st.stop()

    with st.spinner("Restoring punctuation..."):
        punct_model = load_punctuation_model()
        clean_transcript = punct_model.restore_punctuation(transcript_text)

    final_prompt = f"""
    {user_prompt}

    YouTube Transcript:
    {clean_transcript}
    """

    with st.spinner("Generating AI response..."):
        llm = genai.GenerativeModel("models/gemini-flash-latest")
        response = llm.generate_content(final_prompt)

    st.success("✅ Done!")
    st.subheader("📌 AI Response")
    st.write(response.text)

    with st.expander("📄 View Clean Transcript"):
        st.write(clean_transcript)

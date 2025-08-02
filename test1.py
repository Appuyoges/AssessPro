import streamlit as st
import os
import google.generativeai as genai
import fitz  # PyMuPDF
from googletrans import Translator
import speech_recognition as sr
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time

# Configuration
GOOGLE_API_KEY = "AIzaSyCI5bwpY7sOpXMsR7Oo-rJyW6m8uFeQvGI"
genai.configure(api_key=GOOGLE_API_KEY)

def configure_model():
    generation_config = {
        "temperature": 1.0,
        "top_p": 0.95,
        "top_k": 40,
        "max_output_tokens": 2048,
        "response_mime_type": "text/plain",
    }

    model = genai.GenerativeModel(
        model_name="gemini-2.0-flash-exp", generation_config=generation_config
    )

    return model

@st.cache_resource
def load_model():
    return configure_model()

def extract_text_from_pdf(pdf_file):
    doc = fitz.open(stream=pdf_file.read(), filetype="pdf")
    text = ""
    for page in doc:
        text += page.get_text()
    return text

def summarize_text(model, text):
    chat_session = model.start_chat()
    response = chat_session.send_message(text)
    return response.text

def translate_text(text, target_lang):
    translator = Translator()
    translation = translator.translate(text, dest=target_lang)
    return translation.text

def recognize_speech():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        st.write("Say something...")
        audio = r.listen(source)
        
    try:
        query = r.recognize_google(audio)
        st.write(f"You said: {query}")
        return query
    except sr.UnknownValueError:
        st.error("Sorry, I did not understand the audio.")
    except sr.RequestError as e:
        st.error(f"Could not request results; {e}")
    
    return None

def get_google_search_results(query, num_results=5):
    chrome_options = Options()
    chrome_options.add_argument("--headless")

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
    
    search_url = f"https://www.google.com/search?q={query}&num={num_results}"
    driver.get(search_url)
    
    time.sleep(2)
    
    search_results = driver.find_elements(By.CSS_SELECTOR, 'div.g')
    
    links = []
    for result in search_results:
        link = result.find_element(By.TAG_NAME, 'a').get_attribute('href')
        links.append(link)
        
        if len(links) >= num_results:
            break
    
    driver.quit()
    
    return links

def get_youtube_videos_via_selenium(query):
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    
    search_url = f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}"
    driver.get(search_url)
    
    try:
        WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'video-title')))
    except:
        st.error("Videos did not load in time.")
        driver.quit()
        return []
    
    videos = []
    video_elements = driver.find_elements(By.ID, 'video-title')
    for video in video_elements[:30]:
        video_title = video.get_attribute('title')
        video_url = video.get_attribute('href')
        if video_url:
            videos.append({'title': video_title, 'url': video_url})
    
    driver.quit()
    
    return videos

def main():
    st.set_page_config(page_title="AI-Powered Multi-Tool", page_icon=":brain:")

    # Sidebar menu for navigation
    menu = ["PDF Summarizer & Translator", "Search Tool", "EduTrek - AI Tutor"]
    choice = st.sidebar.selectbox("Choose a tool", menu)

    if choice == "PDF Summarizer & Translator":
        st.title("PDF Summarizer & Translator")
        
        uploaded_file = st.file_uploader("Upload a PDF file", type="pdf")

        if uploaded_file is not None:
            extracted_text = extract_text_from_pdf(uploaded_file)
            st.text_area("Extracted Text", extracted_text, height=200)

            model = load_model()

            summary_input = st.text_area("Text to Summarize", extracted_text, height=200)

            if st.button("Summarize"):
                summary_text = summarize_text(model, summary_input)
                st.session_state["summary_text"] = summary_text
                st.text_area("Summary", summary_text, height=200)

            languages = {
                'Tamil': 'ta', 'Bengali': 'bn', 'Gujarati': 'gu', 'Hindi': 'hi',
                'Kannada': 'kn', 'Malayalam': 'ml', 'Marathi': 'mr', 'Nepali': 'ne',
                'Punjabi': 'pa', 'Telugu': 'te', 'Assamese': 'as', 'Oriya': 'or',
                'Urdu': 'ur', 'Sanskrit': 'sa', 'Kashmiri': 'ks', 'Sindhi': 'sd',
                'Konkani': 'kok', 'Maithili': 'mai', 'Manipuri': 'mni', 'Bodo': 'brx'
            }
            selected_language = st.selectbox("Select language for translation:", list(languages.keys()))

            if st.button("Translate"):
                if "summary_text" in st.session_state:
                    translation_text = translate_text(st.session_state["summary_text"], languages[selected_language])
                    st.session_state["translation_text"] = translation_text
                    st.text_area(f"Translation in {selected_language}", translation_text, height=200)
                else:
                    st.warning("Please summarize the text first.")

    elif choice == "Search Tool":
        st.title("Search Tool")

        input_method = st.radio("Choose input method:", ('Text', 'Voice'))
        query = None

        if input_method == 'Voice':
            if st.button("Click and Speak"):
                query = recognize_speech()
        else:
            query = st.text_input("Enter a search query:")

        search_type = st.radio("Choose a search type:", ('Google', 'YouTube'))

        if query:
            if search_type == 'Google':
                st.write(f"Searching Google for '{query}'...")
                links = get_google_search_results(query)
                if links:
                    st.write(f"Top {len(links)} results:")
                    for i, link in enumerate(links, start=1):
                        st.markdown(f"**Result {i}:** [View Link]({link})\nURL: `{link}`")
                else:
                    st.write("No results found.")

            elif search_type == 'YouTube':
                st.write(f"Searching YouTube for '{query}'...")
                videos = get_youtube_videos_via_selenium(query)
                if videos:
                    st.write(f"Top {len(videos)} results:")
                    for video in videos:
                        st.markdown(f"**Title:** {video['title']}\n[Watch Video]({video['url']})\nURL: `{video['url']}`")
                else:
                    st.write("No results found.")

    elif choice == "EduTrek - AI Tutor":
        st.title("EduTrek - AI Tutor")

        model = load_model()

        if "chat_session" not in st.session_state:
            st.session_state.chat_session = model.start_chat(history=[])

        language = st.selectbox(
            "Select Language", [
                "English", "Tamil", "Bengali", "Gujarati", "Hindi", "Kannada", "Malayalam", "Marathi",
                "Nepali", "Punjabi", "Telugu", "Assamese", "Oriya", "Urdu", "Sanskrit", "Kashmiri", "Sindhi",
                "Konkani", "Maithili", "Manipuri", "Bodo"
            ]
        )

        for message in st.session_state.chat_session.history:
            with st.chat_message(message.role):
                st.markdown(message.parts[0].text)

        input_method = st.radio("Choose input method:", ('Text', 'Voice'))
        user_prompt = None

        if input_method == 'Voice':
            if st.button("Click and Speak"):
                user_prompt = recognize_speech()
        else:
            user_prompt = st.chat_input("Ask EduTrek .......")

        if user_prompt:
            st.chat_message("user").markdown(user_prompt)
            language_prompt = f"Provide instructions in {language}: {user_prompt} , give me content as much as possible"
            gemini_response = st.session_state.chat_session.send_message(language_prompt)
            with st.chat_message("assistant"):
                st.markdown(gemini_response.text)

if __name__ == "__main__":
    main()

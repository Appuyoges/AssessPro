import os
import google.generativeai as genai
import speech_recognition as sr
import pyttsx3

# Configure the API key for Google Generative AI
genai.configure(api_key="AIzaSyBGFBMhc8xlMGY27UREhxPsNgTkamg0SIk")

# Configuration for generation
generation_config = {
    "temperature": 1,
    "top_p": 0.95,
    "top_k": 40,
    "max_output_tokens": 8192,
    "response_mime_type": "text/plain",
}

# Create a model instance
model = genai.GenerativeModel(
    model_name="gemini-2.0-flash-exp",
    generation_config=generation_config,
)

# Initialize TTS engine
tts_engine = pyttsx3.init()

# Function for Speech-to-Text
def speech_to_text():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        try:
            audio = recognizer.listen(source, timeout=10)  # Listen for 10 seconds
            text = recognizer.recognize_google(audio)
            print(f"Recognized Speech: {text}")
            return text.lower()  # Normalize input to lowercase for better handling
        except sr.UnknownValueError:
            print("Could not understand audio")
            return None
        except sr.RequestError as e:
            print(f"Error with speech recognition service: {e}")
            return None

# Function for Text-to-Speech
def text_to_speech(text):
    print("Speaking response...")
    tts_engine.say(text)
    tts_engine.runAndWait()

# Continuous interaction
print("Say 'stop' anytime to end the session.")
while True:
    # Get user input via Speech-to-Text
    user_input = speech_to_text()
    
    # Exit condition
    if user_input and "stop" in user_input:
        print("Session ended by user.")
        text_to_speech("Goodbye! Have a great day!")
        break

    if user_input:
        # Prepare the prompt
        prompt = (
            "Your name is AssessPro. You are a personal assistant. "
            "Generate content in a short, simple, and speech-friendly format. "
            "Avoid using complex or technical language and blod letters,. Be concise and friendly."
            f"User: {user_input}\n"
            "Assistant:"
        )

        # Generate a single response
        response = model.generate_content(prompt)

        # Print and speak the AI's response
        ai_response = response.text.strip()
        print("AI Response:", ai_response)
        text_to_speech(ai_response)
    else:
        print("No input detected. Please try again.")

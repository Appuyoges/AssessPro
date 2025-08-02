import streamlit as st
import google.generativeai as genai

def get_skills(area_of_interest):
    """
    Fetch relevant skills for a given area of interest using Google Gemini API.
    """
    # Configure the Gemini API
    genai.configure(api_key="AIzaSyCnt1xZeaIo6KCWAzkI1gpd7etq01ymnHE")

    # Create the model configuration
    generation_config = {
        "temperature": 1,
        "top_p": 0.95,
        "top_k": 40,
        "max_output_tokens": 2000,
        "response_mime_type": "text/plain",
    }

    # Initialize the model
    model = genai.GenerativeModel(
        model_name="gemini-2.0-flash-exp",
        generation_config=generation_config,
    )

    # Start a chat session
    chat_session = model.start_chat(
        history=[]
    )

    # Construct the prompt
    prompt = (
        f"I want to excel in {area_of_interest}. "
        "Please provide a detailed list of the skills I need to learn and any tools or technologies I should be familiar with. "
        "Generate short and precise content."
    )

    # Send the prompt and get the response
    response = chat_session.send_message(prompt)
    return response.text

# Streamlit Application
st.title("Skills Recommendation System")

# Input field for area of interest
area_of_interest = st.text_input("Enter your area of interest:")

if st.button("Get Skills"):
    if area_of_interest.strip():
        st.write("Fetching skills... Please wait.")
        try:
            # Get skills using the Gemini API
            skills = get_skills(area_of_interest)
            st.subheader(f"Skills for '{area_of_interest}':")
            st.write(skills)
        except Exception as e:
            st.error(f"An error occurred: {e}")
    else:
        st.warning("Please enter an area of interest.")
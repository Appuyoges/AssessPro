from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from werkzeug.utils import secure_filename
import google.generativeai as genai
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter

# Initialize Flask app
app = Flask(__name__)

# Enable CORS
CORS(app)

# Configuration for file uploads
UPLOAD_FOLDER = './uploads'
ALLOWED_EXTENSIONS = {'pdf', 'txt'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Ensure the uploads folder exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Configure the Gemini API
genai.configure(api_key="AIzaSyCxk-d_sYhAlG0LPTl3QMt-K-m-PT5CtCQ")  # Replace with your valid API key
generation_config = {
    "temperature": 1,
    "top_p": 0.95,
    "top_k": 40,
    "max_output_tokens": 8192,
}
model = genai.GenerativeModel(
    model_name="gemini-1.5-flash",
    generation_config=generation_config,
)

# Helper Functions
def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def process_study_material(file_path):
    try:
        if file_path.endswith(".pdf"):
            loader = PyPDFLoader(file_path)
        else:
            loader = TextLoader(file_path)
        documents = loader.load()
        splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
        split_docs = splitter.split_documents(documents)
        return "\n".join(doc.page_content for doc in split_docs)
    except Exception as e:
        print(f"Error processing study material: {e}")
        return ""

# API Endpoint
@app.route('/generate-questions', methods=['POST'])
def generate_questions():
    try:
        # Extract form data
        skill = request.form.get('skill')
        audience = request.form.get('audience')
        question_type = request.form.get('questionType')
        num_questions = int(request.form.get('numQuestions', 0))
        study_material = ""

        # Handle file upload
        if 'studyMaterial' in request.files:
            file = request.files['studyMaterial']
            if file and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(file_path)
                study_material = process_study_material(file_path)

        # Create the prompt
        prompt = (
            f"Generate {num_questions} {question_type} questions on {skill} for "
            f"{'basic and intermediate' if audience == 'school students' else 'advanced'} level. "
            f"Base them on the provided study material if available: {study_material}. "
            "Provide questions and an answer key."
        )

        # Start a chat session and send the prompt
        chat_session = model.start_chat()
        response = chat_session.send_message({"parts": [{"text": prompt}]})

        return jsonify({"questions": response.text.strip()}), 200

    except Exception as e:
        print(f"Error: {e}")
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)

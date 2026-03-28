import os
from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename
from dotenv import load_dotenv

# Load custom utils
from utils.pdf_extractor import extract_text_from_pdf
from utils.nlp_processor import extract_skills
from utils.matcher import match_skills
from utils.llm_helper import get_improvement_suggestions

load_dotenv()

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/match', methods=['POST'])
def match_resume():
    if 'resume' not in request.files:
        return jsonify({'error': 'No resume file provided'}), 400
    
    file = request.files['resume']
    job_description = request.form.get('job_description', '')

    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400

    if not job_description:
        return jsonify({'error': 'Job description is required'}), 400

    if file and file.filename.endswith('.pdf'):
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        try:
            # 1. Extract text from PDF
            resume_text = extract_text_from_pdf(filepath)
            
            # 2. Extract skills and entities using NLP
            resume_skills = extract_skills(resume_text)
            
            # 3. Match with Job Description using Vector DB (FAISS)
            match_score, matched_skills, missing_skills = match_skills(resume_skills, job_description)
            
            # 4. Get suggestions using LLM (OpenAI)
            suggestions = get_improvement_suggestions(resume_text, job_description, missing_skills)
            
            # Cleanup
            os.remove(filepath)
            
            return jsonify({
                'score': match_score,
                'matched_skills': matched_skills,
                'missing_skills': missing_skills,
                'suggestions': suggestions,
                'extracted_skills_raw': resume_skills[:20] # Limit to top 20 for UI
            })
            
        except Exception as e:
            if os.path.exists(filepath):
                os.remove(filepath)
            return jsonify({'error': str(e)}), 500
    else:
        return jsonify({'error': 'Invalid file format. Please upload a PDF.'}), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)

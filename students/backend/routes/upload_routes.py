from flask import Blueprint, request, jsonify
from services.firebase_service import FirebaseService
from services.pdf_service import PDFService
from utils.validators import validate_file

upload_bp = Blueprint('upload', __name__)

@upload_bp.route('/upload', methods=['POST'])
def upload_notes():
    try:
        file = request.files['file']
        user_id = request.form['user_id']
        subject = request.form['subject']
        topic = request.form['topic']
        
        # Validate
        if not validate_file(file):
            return jsonify({'error': 'Invalid file'}), 400
        
        # Upload
        result = FirebaseService.upload_file(file, user_id, subject, topic)
        return jsonify(result), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500
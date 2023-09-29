import json
import os
from flask import Flask, jsonify, request
from werkzeug.utils import secure_filename
from flask_cors import CORS

from main import Main

main = Main()
app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 4 * 1024 * 1024
CORS(app)

ALLOWED_EXTENSIONS = set(['txt', 'pdf', 'doc', 'docx'])
UPLOAD_FOLDER = 'C:/Users/Akrem/Desktop/PFE/Ai/resume-parser/uploaded_cvs'


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route('/parse', methods=['POST'])
def analyze_cv():
    if 'cv' not in request.files:
        resp = jsonify({'message': 'No file part in the request'})
        resp.status_code = 400
        return resp
    file = request.files['cv']
    if file.filename == '':
        resp = jsonify({'message': 'No file selected for uploading'})
        resp.status_code = 400
        return resp
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        file.save(os.path.join(UPLOAD_FOLDER, filename))
        resp = jsonify(main.parse_cv(os.path.join(UPLOAD_FOLDER, filename)))
        resp.status_code = 201
        return resp
    else:
        resp = jsonify({'message': 'Allowed file types are txt, pdf, doc or docx'})
        resp.status_code = 400
        return resp


@app.route('/skills', methods=['POST'])
def analyze_skills():
    text = request.form.get('text')
    if text is None:
        resp = jsonify({'message': 'No file part in the request'})
        resp.status_code = 400
        return resp
    else:
        resp = jsonify(main.parse_skill(text))
        resp.status_code = 201
        return resp


app.run(port=8001)

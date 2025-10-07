import os
from flask import Flask, render_template, request, url_for
import face

app = Flask(__name__)

UPLOAD_FOLDER = 'static/uploads'
KNOWN_FOLDER = 'static/images'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')
@app.route('/recognize', methods=['POST'])
def recognize():
    if 'image' not in request.files:
        return "No file part", 400

    file = request.files['image']
    if file.filename == '':
        return "No selected file", 400

    # Save uploaded file to upload directory
    upload_path = f'static/uploads/{file.filename}'
    file.save(upload_path)

    # Call recognition
    name, matched_path = face.recognize_face(upload_path)

    return render_template(
        'recognize.html',
        name=name,
        uploaded_image=upload_path,
        matched_image=matched_path
    )


if __name__ == '__main__':
    app.run(debug=False, use_reloader=False,threaded=True)


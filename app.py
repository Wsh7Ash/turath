from flask import Flask, render_template, request, redirect, url_for, send_from_directory, jsonify
from flask_sqlalchemy import SQLAlchemy
from werkzeug.utils import secure_filename
import os
from datetime import datetime
import json

app = Flask(__name__)
app.config['SECRET_KEY'] = 'turath-secret-key-2024'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///turath.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'tiff', 'tif'}

db = SQLAlchemy(app)

# Ensure upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# Database Models
class Manuscript(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    script_type = db.Column(db.String(50))  # Ruq'ah, Diwani, Naskh
    origin = db.Column(db.String(100))  # Jordan, KSA, Qatar
    image_path = db.Column(db.String(500), nullable=False)
    uploaded_at = db.Column(db.DateTime, default=datetime.utcnow)
    transcriptions = db.relationship('Transcription', backref='manuscript', lazy=True, cascade='all, delete-orphan')

class Transcription(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    manuscript_id = db.Column(db.Integer, db.ForeignKey('manuscript.id'), nullable=False)
    contributor = db.Column(db.String(100))
    arabic_text = db.Column(db.Text, nullable=False)
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    confidence_score = db.Column(db.Float)

# Routes
@app.route('/')
def index():
    manuscripts = Manuscript.query.order_by(Manuscript.uploaded_at.desc()).all()
    return render_template('index.html', manuscripts=manuscripts)

@app.route('/upload', methods=['GET', 'POST'])
def upload():
    if request.method == 'POST':
        if 'file' not in request.files:
            return redirect(request.url)
        
        file = request.files['file']
        if file.filename == '':
            return redirect(request.url)
        
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"{timestamp}_{filename}"
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(file_path)
            
            manuscript = Manuscript(
                title=request.form['title'],
                script_type=request.form.get('script_type', 'Naskh'),
                origin=request.form.get('origin', 'Jordan'),
                image_path=filename
            )
            db.session.add(manuscript)
            db.session.commit()
            
            return redirect(url_for('index'))
    
    return render_template('upload.html')

@app.route('/manuscript/<int:id>')
def view_manuscript(id):
    manuscript = Manuscript.query.get_or_404(id)
    return render_template('manuscript.html', manuscript=manuscript)

@app.route('/transcribe/<int:id>', methods=['GET', 'POST'])
def transcribe(id):
    manuscript = Manuscript.query.get_or_404(id)
    
    if request.method == 'POST':
        transcription = Transcription(
            manuscript_id=id,
            contributor=request.form.get('contributor', 'Anonymous'),
            arabic_text=request.form['arabic_text'],
            notes=request.form.get('notes', ''),
            confidence_score=float(request.form.get('confidence', 0.0))
        )
        db.session.add(transcription)
        db.session.commit()
        
        return redirect(url_for('view_manuscript', id=id))
    
    return render_template('transcribe.html', manuscript=manuscript)

@app.route('/api/manuscripts')
def api_manuscripts():
    manuscripts = Manuscript.query.all()
    return jsonify([{
        'id': m.id,
        'title': m.title,
        'script_type': m.script_type,
        'origin': m.origin,
        'image_path': m.image_path,
        'transcription_count': len(m.transcriptions)
    } for m in manuscripts])

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, host='0.0.0.0', port=5000)

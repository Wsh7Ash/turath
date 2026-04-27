# تراث (Turath) - Arabic Manuscript OCR & Transcription

An open-source platform for digitizing and transcribing historical Arabic manuscripts from libraries across the Arab world.

## 🎯 Mission

Preserve Arabic cultural heritage by creating a collaborative platform where volunteers worldwide can transcribe scanned manuscripts from institutions like:
- University of Jordan Library
- King Fahd National Library (KSA)
- Qatar Digital Library

## ✨ Features

- **Image Upload**: Support for various image formats (PNG, JPG, TIFF)
- **Script Type Support**: Ruq'ah, Diwani, Naskh, and Thuluth scripts
- **Collaborative Transcription**: Volunteer contributors create ground-truth transcriptions
- **Origin Tracking**: Track manuscript sources across different countries
- **Confidence Scoring**: Contributors rate their transcription confidence
- **Bilingual Interface**: Arabic-first UI with RTL support

## 🛠 Tech Stack

- **Backend**: Flask (Python)
- **Database**: SQLite
- **OCR Engine**: Kraken OCR (integration ready)
- **Data Labeling**: Label Studio compatible
- **Frontend**: Bootstrap 5 with Arabic fonts (Amiri)

## 🚀 Getting Started

### Installation

```bash
# Install dependencies
pip install -r requirements.txt

# Create uploads directory
mkdir uploads
```

### Running the Application

```bash
python app.py
```

The application will be available at `http://localhost:5000`

## 📁 Project Structure

```
turath/
├── app.py                 # Flask application
├── requirements.txt       # Python dependencies
├── turath.db             # SQLite database (auto-created)
├── uploads/              # Uploaded manuscript images
└── templates/            # HTML templates
    ├── base.html
    ├── index.html
    ├── upload.html
    ├── manuscript.html
    └── transcribe.html
```

## 🤝 Contributing

This project welcomes contributions from:
- Digital humanities scholars
- Arabic calligraphy experts
- ML engineers (for OCR model improvements)
- Graduate students in Oriental studies

## 🌍 Global Impact

By contributing transcriptions, you help:
- Train better Arabic OCR models
- Make historical manuscripts searchable
- Preserve cultural heritage for future generations
- Enable research in Arabic studies

## 📄 License

MIT License - Open source for cultural preservation

## 🔮 Future Roadmap

- [ ] Integrate Kraken OCR for automatic transcription
- [ ] Add Label Studio integration for advanced labeling
- [ ] Implement ML model training pipeline
- [ ] Add batch upload functionality
- [ ] Create API for external applications
- [ ] Add version control for transcriptions

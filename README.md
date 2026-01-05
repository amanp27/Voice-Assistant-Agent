# 🎙️ Google Ecosystem Voice Assistant

A production-ready bidirectional voice conversation system powered entirely by Google's AI ecosystem - Google Cloud Speech-to-Text, Google Gemini, and Google Cloud Text-to-Speech.

## 🌟 Overview

This project implements a full-stack voice assistant using only Google technologies, enabling natural voice interaction with Google's AI models.

## 🔧 Tech Stack

- **Speech-to-Text**: Google Cloud Speech-to-Text API
- **Language Model**: Google Gemini 1.5 Flash
- **Text-to-Speech**: Google Cloud Text-to-Speech API
- **Backend**: FastAPI + WebSocket
- **Frontend**: Vanilla JavaScript + Web Audio API
- **Audio Processing**: pydub + ffmpeg

## 📋 Requirements

- Python 3.13.9
- Google Cloud Account with billing enabled
- Google Cloud Service Account JSON credentials
- Google Gemini API key
- ffmpeg

## 🏗️ Project Structure

```
Google-Voice-Assistant/
├── app.py                  # FastAPI application
├── backend.py              # Google STT, Gemini, Google TTS services
├── config.py               # Configuration
├── prompts.py              # System prompts
├── models.py               # Data models
├── index.html              # Frontend UI (same as before)
├── requirements.txt        # Dependencies
├── .env                    # Environment variables
├── .env.example            # Environment template
├── conversations/          # Stored conversations (auto-created)
└── audio_files/            # Audio recordings (auto-created)
```

## 🚀 Setup Guide

### Step 1: Google Cloud Setup

#### 1.1 Create Google Cloud Project

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing one
3. Enable billing for the project

#### 1.2 Enable Required APIs

Enable these APIs in your project:
- Cloud Speech-to-Text API
- Cloud Text-to-Speech API
- Vertex AI API (for Gemini)

```bash
# Using gcloud CLI
gcloud services enable speech.googleapis.com
gcloud services enable texttospeech.googleapis.com
gcloud services enable aiplatform.googleapis.com
```

Or enable manually:
1. Go to [API Library](https://console.cloud.google.com/apis/library)
2. Search for each API and click "Enable"

#### 1.3 Create Service Account

1. Go to [IAM & Admin > Service Accounts](https://console.cloud.google.com/iam-admin/serviceaccounts)
2. Click "Create Service Account"
3. Name: `voice-assistant-service`
4. Grant roles:
   - Cloud Speech Client
   - Cloud Text-to-Speech Client
   - Vertex AI User
5. Click "Create Key" → Choose JSON
6. Download the JSON file

#### 1.4 Get Gemini API Key

1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Click "Create API Key"
3. Copy the key

### Step 2: Install Dependencies

```bash
# Create virtual environment
python -m venv myenv
source myenv/bin/activate  # Windows: myenv\Scripts\activate

# Install packages
pip install -r requirements.txt
```

### Step 3: Install ffmpeg

**Ubuntu/Debian:**
```bash
sudo apt-get update
sudo apt-get install ffmpeg
```

**macOS:**
```bash
brew install ffmpeg
```

**Windows:**
Download from https://ffmpeg.org/download.html

### Step 4: Configure Environment

1. Copy template:
```bash
cp .env.example .env
```

2. Edit `.env`:
```env
GOOGLE_APPLICATION_CREDENTIALS=/path/to/your/service-account-key.json
GEMINI_API_KEY=your_gemini_api_key_here
```

### Step 5: Run Application

```bash
python app.py
```

Open browser: **http://127.0.0.1:8000**

## 🎮 How to Use

1. **Page loads** → Connection auto-establishes
2. **Press and HOLD** the microphone button 🎤
3. **Speak** while holding
4. **Release** to send
5. **Wait** for Google AI response
6. Click **"END CONVERSATION"** to save

## ⚙️ Configuration

### Voice Options

Edit `config.py` to change TTS voice:

```python
# Female voices
TTS_VOICE_NAME = "en-US-Neural2-F"  # Default
TTS_VOICE_NAME = "en-US-Neural2-E"

# Male voices
TTS_VOICE_NAME = "en-US-Neural2-A"
TTS_VOICE_NAME = "en-US-Neural2-C"
TTS_VOICE_NAME = "en-US-Neural2-D"
```

### STT Settings

```python
STT_LANGUAGE = "en-US"  # Change for other languages
STT_MODEL = "default"   # or "latest_long" for longer audio
```

### Gemini Model

```python
GEMINI_MODEL = "gemini-1.5-flash"  # Fast and efficient
# Or use: "gemini-1.5-pro" for more advanced responses
```

## 🌍 Multi-Language Support

Google supports 125+ languages. Update in `config.py`:

```python
# Spanish
STT_LANGUAGE = "es-ES"
TTS_LANGUAGE = "es-ES"
TTS_VOICE_NAME = "es-ES-Neural2-A"

# French
STT_LANGUAGE = "fr-FR"
TTS_LANGUAGE = "fr-FR"
TTS_VOICE_NAME = "fr-FR-Neural2-A"

# Hindi
STT_LANGUAGE = "hi-IN"
TTS_LANGUAGE = "hi-IN"
TTS_VOICE_NAME = "hi-IN-Neural2-A"
```

Full language list: https://cloud.google.com/text-to-speech/docs/voices

## 💰 Pricing (Google Cloud)

### Free Tier (Monthly)
- **Speech-to-Text**: 60 minutes free
- **Text-to-Speech**: 1 million characters free (Neural2 voices)
- **Gemini**: Free tier available

### After Free Tier
- **STT**: $0.006 per 15 seconds
- **TTS**: $16 per 1 million characters (Neural2)
- **Gemini 1.5 Flash**: Free or very low cost

Estimate: ~$0.10 per 10-minute conversation

## 🔐 Security Best Practices

1. **Never commit** `.env` or service account JSON to Git
2. **Restrict** service account permissions to minimum required
3. **Rotate** API keys regularly
4. **Use** Secret Manager in production
5. **Enable** VPC Service Controls for enterprise

## 📊 API Endpoints

Same as before:

- `GET /` - Frontend UI
- `WebSocket /ws/voice` - Real-time communication
- `GET /api/conversations` - List conversations
- `GET /api/conversation/{session_id}` - Get conversation
- `GET /api/download/{session_id}` - Download JSON
- `GET /api/download-audio/{session_id}` - Download audio

## 🐛 Troubleshooting

### Google Cloud Authentication Error
```
Error: Could not automatically determine credentials
```
**Fix**: Ensure `GOOGLE_APPLICATION_CREDENTIALS` path is correct

### API Not Enabled Error
```
Error: API has not been used in project
```
**Fix**: Enable required APIs in Google Cloud Console

### Quota Exceeded Error
```
Error: Quota exceeded for quota metric
```
**Fix**: Check [Quotas page](https://console.cloud.google.com/iam-admin/quotas) and request increase

### Gemini API Error
```
Error: 404 models/gemini-pro is not found
```
**Fix**: Use `gemini-1.5-flash` instead of `gemini-pro`

## 🆚 Google vs OpenAI Comparison

| Feature | Google | OpenAI (Previous) |
|---------|--------|----------|
| **STT** | Google Cloud Speech | AssemblyAI |
| **LLM** | Gemini 1.5 Flash | GPT-4o-mini |
| **TTS** | Google Cloud TTS | OpenAI TTS |
| **Setup** | More complex (GCP) | Simpler (API keys only) |
| **Pricing** | Free tier available | Pay per use |
| **Voices** | 400+ voices, 125+ languages | 6 voices, multi-language |
| **Integration** | Single ecosystem | Multiple providers |

## 🚀 Production Deployment

### Using Google Cloud Run

```bash
# Build container
gcloud builds submit --tag gcr.io/YOUR_PROJECT_ID/voice-assistant

# Deploy
gcloud run deploy voice-assistant \
  --image gcr.io/YOUR_PROJECT_ID/voice-assistant \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated
```

### Environment Variables

Set in Cloud Run:
- `GOOGLE_APPLICATION_CREDENTIALS`: Use Secret Manager
- `GEMINI_API_KEY`: Use Secret Manager

## 📚 Additional Resources

- [Google Cloud Speech-to-Text Docs](https://cloud.google.com/speech-to-text/docs)
- [Google Cloud Text-to-Speech Docs](https://cloud.google.com/text-to-speech/docs)
- [Google Gemini API Docs](https://ai.google.dev/docs)
- [Voice Samples](https://cloud.google.com/text-to-speech/docs/voices)

## 🎓 Learning Resources

### Key Google Concepts:
1. **Service Accounts**: Machine-to-machine authentication
2. **IAM Roles**: Permission management
3. **API Quotas**: Usage limits and monitoring
4. **Vertex AI**: Google's AI platform
5. **Neural2 Voices**: Advanced TTS technology

## 📝 Cost Optimization Tips

1. Use `gemini-1.5-flash` instead of Pro (faster + cheaper)
2. Enable audio compression for storage
3. Cache common responses
4. Set up billing alerts
5. Use Standard voices instead of Neural2 if cost is critical

## 🤝 Contributing

Contributions welcome! Areas to improve:
- Add streaming STT for real-time transcription
- Implement voice activity detection
- Add conversation analytics
- Multi-language auto-detection

## 📄 License

Educational and commercial use permitted.

---

**Built with ❤️ using Google's AI Ecosystem**
import os
from dotenv import load_dotenv

load_dotenv()

# API Keys
GOOGLE_APPLICATION_CREDENTIALS = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Audio Settings
SAMPLE_RATE = 16000
CHUNK_SIZE = 1024
CHANNELS = 1

# Google STT Settings
STT_LANGUAGE = "en-US"
STT_MODEL = "default"

# Google Gemini Settings
GEMINI_MODEL = "models/gemini-1.5-flash-latest"

# Google TTS Settings
TTS_LANGUAGE = "en-US"
TTS_VOICE_NAME = "en-US-Neural2-F"  # Female voice
# Other options: en-US-Neural2-A, en-US-Neural2-C (Male), en-US-Neural2-D, en-US-Neural2-E, en-US-Neural2-F (Female)

# Session Settings
CONVERSATION_DIR = "conversations"
AUDIO_DIR = "audio_files"

# WebSocket Settings
WS_HEARTBEAT_INTERVAL = 30
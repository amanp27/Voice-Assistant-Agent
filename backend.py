import io
import json
import base64
from datetime import datetime
from pathlib import Path
from google.cloud import speech
from google.cloud import texttospeech
import google.generativeai as genai
import config
import prompts
from models import Message, ConversationSession

class SpeechToText:
    def __init__(self):
        self.client = speech.SpeechClient()
        
    def transcribe(self, audio_data: bytes) -> str:
        """Convert audio bytes to text using Google Cloud Speech-to-Text"""
        try:
            # Skip WAV header (44 bytes) to get raw PCM data
            if len(audio_data) > 44 and audio_data[:4] == b'RIFF':
                pcm_data = audio_data[44:]  # Remove WAV header
            else:
                pcm_data = audio_data
            
            # Minimum audio length check (at least 0.5 seconds)
            min_bytes = config.SAMPLE_RATE * 2 * 0.5  # 16000 * 2 bytes * 0.5 sec = 16000 bytes
            if len(pcm_data) < min_bytes:
                print(f"Audio too short: {len(pcm_data)} bytes, need at least {min_bytes}")
                return ""
            
            audio = speech.RecognitionAudio(content=pcm_data)
            config_stt = speech.RecognitionConfig(
                encoding=speech.RecognitionConfig.AudioEncoding.LINEAR16,
                sample_rate_hertz=config.SAMPLE_RATE,
                language_code=config.STT_LANGUAGE,
                enable_automatic_punctuation=True,
                use_enhanced=True,  # Better accuracy
                model="latest_short"  # Optimized for short audio
            )
            
            print(f"Transcribing: {len(pcm_data)} bytes")
            response = self.client.recognize(config=config_stt, audio=audio)
            
            if response.results:
                transcript = response.results[0].alternatives[0].transcript
                print(f"Result: {transcript}")
                return transcript
            
            print("No speech detected")
            return ""
            
        except Exception as e:
            print(f"STT Error: {e}")
            return ""

class LLMProcessor:
    def __init__(self):
        genai.configure(api_key=config.GEMINI_API_KEY)
        self.model = genai.GenerativeModel(
            model_name=config.GEMINI_MODEL,
            generation_config={
                "temperature": 0.7,
                "top_p": 0.9,
                "top_k": 40,
                "max_output_tokens": 100,  # Short responses only
            },
            system_instruction=prompts.SYSTEM_PROMPT
        )
        self.chat = None
        
    def start_conversation(self):
        """Initialize a new conversation"""
        self.chat = self.model.start_chat(history=[])
        
    def get_response(self, user_input: str, conversation_history: list = None) -> str:
        """Get response from Google Gemini"""
        try:
            if not self.chat:
                self.start_conversation()
            
            response = self.chat.send_message(user_input)
            return response.text
            
        except Exception as e:
            print(f"LLM Error: {e}")
            import traceback
            traceback.print_exc()
            return "I'm having trouble processing that. Could you try again?"

class TextToSpeech:
    def __init__(self):
        self.client = texttospeech.TextToSpeechClient()
        
    def synthesize(self, text: str) -> bytes:
        """Convert text to speech using Google Cloud Text-to-Speech"""
        try:
            synthesis_input = texttospeech.SynthesisInput(text=text)
            
            voice = texttospeech.VoiceSelectionParams(
                language_code=config.TTS_LANGUAGE,
                name=config.TTS_VOICE_NAME
            )
            
            audio_config = texttospeech.AudioConfig(
                audio_encoding=texttospeech.AudioEncoding.MP3,
                speaking_rate=config.TTS_SPEAKING_RATE,
                pitch=config.TTS_PITCH
            )
            
            response = self.client.synthesize_speech(
                input=synthesis_input, 
                voice=voice, 
                audio_config=audio_config
            )
            
            return response.audio_content
            
        except Exception as e:
            print(f"TTS Error: {e}")
            return b""

class ConversationManager:
    def __init__(self):
        self.sessions = {}
        Path(config.CONVERSATION_DIR).mkdir(exist_ok=True)
        Path(config.AUDIO_DIR).mkdir(exist_ok=True)
        
    def create_session(self) -> str:
        """Create new conversation session"""
        session_id = datetime.now().strftime("%Y%m%d_%H%M%S")
        session = ConversationSession(
            session_id=session_id,
            start_time=datetime.now(),
            messages=[Message(
                role="assistant",
                content=prompts.WELCOME_MESSAGE,
                type="welcome"
            )]
        )
        self.sessions[session_id] = session
        return session_id
    
    def add_message(self, session_id: str, role: str, content: str):
        """Add message to session"""
        if session_id in self.sessions:
            self.sessions[session_id].messages.append(
                Message(role=role, content=content)
            )
    
    def end_session(self, session_id: str):
        """End session and save conversation"""
        if session_id in self.sessions:
            self.sessions[session_id].end_time = datetime.now()
            self._save_conversation(session_id)
    
    def _save_conversation(self, session_id: str):
        """Save conversation to JSON file"""
        if session_id not in self.sessions:
            return
        
        session = self.sessions[session_id]
        file_path = Path(config.CONVERSATION_DIR) / f"{session_id}.json"
        
        data = {
            "session_id": session.session_id,
            "start_time": session.start_time.isoformat(),
            "end_time": session.end_time.isoformat() if session.end_time else None,
            "messages": [
                {
                    "role": msg.role,
                    "content": msg.content,
                    "type": msg.type
                }
                for msg in session.messages
            ]
        }
        
        with open(file_path, 'w') as f:
            json.dump(data, f, indent=2)
    
    def get_conversation(self, session_id: str) -> dict:
        """Get conversation data"""
        file_path = Path(config.CONVERSATION_DIR) / f"{session_id}.json"
        if file_path.exists():
            with open(file_path, 'r') as f:
                return json.load(f)
        return None
    
    def save_audio(self, session_id: str, audio_data: bytes, speaker: str):
        """Save audio chunk to file"""
        audio_path = Path(config.AUDIO_DIR) / session_id
        audio_path.mkdir(exist_ok=True)
        
        timestamp = datetime.now().strftime("%H%M%S_%f")
        file_path = audio_path / f"{speaker}_{timestamp}.mp3"
        
        with open(file_path, 'wb') as f:
            f.write(audio_data)
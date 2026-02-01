import os
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), '../config/.env'))

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
GROQ_API_KEY = os.getenv('GROQ_API_KEY')
WAKE_WORD = os.getenv('WAKE_WORD', 'veronica')
IDIOMA = os.getenv('IDIOMA', 'es-ES')
VOZ_TTS = os.getenv('VOZ_TTS')
LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
# Cambiar la ruta del modelo de Vosk a una ruta absoluta
MODEL_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), '../vosk-model-es/vosk-model-small-es-0.42'))

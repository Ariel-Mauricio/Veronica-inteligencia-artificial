from modules.tts_local import TTSLocal

def test_tts():
    tts = TTSLocal()
    tts.speak("Prueba de síntesis de voz. Hola, ¿me escuchas?")

if __name__ == "__main__":
    test_tts()
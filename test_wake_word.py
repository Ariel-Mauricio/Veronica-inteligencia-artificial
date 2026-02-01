from modules.wake_word import WakeWordListener
from jarvis_core.config import WAKE_WORD

def test_wake_word():
    print(f"Diga '{WAKE_WORD}' para probar la detección del wake word.")
    listener = WakeWordListener()
    if listener.listen():
        print(f"Wake word '{WAKE_WORD}' detectado correctamente.")
    else:
        print(f"No se detectó el wake word '{WAKE_WORD}'.")

if __name__ == "__main__":
    test_wake_word()
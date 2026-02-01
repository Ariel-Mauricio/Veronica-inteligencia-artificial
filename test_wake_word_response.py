from modules.wake_word import WakeWordListener

def test_wake_word_response():
    listener = WakeWordListener()
    print("Prueba: Di 'Jarvis' para activar.")
    listener.run()

if __name__ == "__main__":
    test_wake_word_response()
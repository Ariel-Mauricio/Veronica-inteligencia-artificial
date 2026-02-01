import sounddevice as sd

def test_microphone():
    print("Hablando al micrófono durante 5 segundos...")
    try:
        duration = 5  # segundos
        samplerate = 16000
        print("Grabando...")
        recording = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1, dtype='int16')
        sd.wait()
        print("Grabación completada. Tamaño de datos:", len(recording))
    except Exception as e:
        print("Error al capturar audio:", e)

if __name__ == "__main__":
    test_microphone()
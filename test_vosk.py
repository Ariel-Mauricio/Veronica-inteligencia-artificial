import vosk
import sounddevice as sd
import queue
import json

# Configuración del modelo y el micrófono
model_path = "vosk-model-es/vosk-model-small-es-0.42"
model = vosk.Model(model_path)
samplerate = 16000
q = queue.Queue()

def callback(indata, frames, time, status):
    if status:
        print(f"Error del micrófono: {status}")
    q.put(bytes(indata))

print("Prueba de reconocimiento de voz. Diga 'Jarvis'.")

try:
    with sd.RawInputStream(samplerate=samplerate, blocksize=8000, dtype='int16', channels=1, callback=callback):
        rec = vosk.KaldiRecognizer(model, samplerate)
        while True:
            try:
                data = q.get()
                if rec.AcceptWaveform(data):
                    result = json.loads(rec.Result())
                    text = result.get('text', '')
                    print(f"Texto detectado: {text}")
                    if "jarvis" in text.lower():
                        print("¡Palabra clave 'Jarvis' detectada!")
                else:
                    print("No se detectó texto claro.")
            except Exception as e:
                print(f"Error procesando audio: {e}")
except KeyboardInterrupt:
    print("Detenido por el usuario.")
except Exception as e:
    print(f"Error crítico: {e}")
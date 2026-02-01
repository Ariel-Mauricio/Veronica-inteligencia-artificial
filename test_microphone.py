import sounddevice as sd
import numpy as np

# Configuración del micrófono
samplerate = 16000  # Frecuencia de muestreo

def callback(indata, frames, time, status):
    if status:
        print(f"Error del micrófono: {status}")
    volume_norm = np.linalg.norm(indata) * 10
    print(f"Nivel de volumen: {volume_norm}")

print("Probando el micrófono. Hable para verificar el nivel de volumen.")
with sd.InputStream(callback=callback, channels=1, samplerate=samplerate):
    sd.sleep(5000)  # Escuchar durante 5 segundos
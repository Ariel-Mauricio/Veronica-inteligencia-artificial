"""
Script de prueba rápida para verificar que todos los componentes funcionan
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

print("=== Prueba de componentes de Jarvis ===\n")

# Test 1: TTS
print("1. Probando TTS (Text-to-Speech)...")
try:
    from modules.tts_local import TTSLocal
    tts = TTSLocal()
    tts.speak("Prueba de voz. Jarvis está funcionando correctamente.")
    print("   ✓ TTS funcionando\n")
except Exception as e:
    print(f"   ✗ Error en TTS: {e}\n")

# Test 2: Intérprete de comandos
print("2. Probando intérprete de comandos...")
try:
    from modules.ia_api import JarvisIA
    ia = JarvisIA()
    
    comandos_test = [
        "abre spotify",
        "cierra chrome", 
        "bloquea la pantalla",
        "hola"
    ]
    
    for cmd in comandos_test:
        resultado = ia.interpretar(cmd)
        print(f"   Comando: '{cmd}'")
        print(f"   Resultado: {resultado}\n")
    
    print("   ✓ Intérprete funcionando\n")
except Exception as e:
    print(f"   ✗ Error en intérprete: {e}\n")

# Test 3: Dispositivos de audio
print("3. Probando dispositivos de audio...")
try:
    import sounddevice as sd
    devices = sd.query_devices()
    print("   Dispositivos encontrados:")
    for i, d in enumerate(devices):
        if d['max_input_channels'] > 0:
            print(f"   - [{i}] {d['name']} (entrada)")
    print("   ✓ Dispositivos de audio disponibles\n")
except Exception as e:
    print(f"   ✗ Error con audio: {e}\n")

# Test 4: Modelo Vosk
print("4. Verificando modelo Vosk...")
try:
    from jarvis_core.config import MODEL_PATH
    import vosk
    if os.path.exists(MODEL_PATH):
        print(f"   Ruta del modelo: {MODEL_PATH}")
        model = vosk.Model(MODEL_PATH)
        print("   ✓ Modelo Vosk cargado correctamente\n")
    else:
        print(f"   ✗ Modelo no encontrado en: {MODEL_PATH}\n")
except Exception as e:
    print(f"   ✗ Error con Vosk: {e}\n")

print("=== Pruebas completadas ===")
print("\nSi todas las pruebas pasaron, ejecuta:")
print("python -m jarvis_core.main")

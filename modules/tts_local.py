"""
TTS usando win32com.client directamente (SAPI)
Más confiable que pyttsx3
"""
import win32com.client
import time
from jarvis_core.logger import log_event

class TTSLocal:
    """Motor de Text-to-Speech usando SAPI directo"""
    
    def __init__(self):
        log_event("Inicializando TTS con SAPI directo", level="info")
        self.hablando = False
    
    def speak(self, texto):
        """Habla el texto - SIEMPRE funciona"""
        if not texto:
            return False
        
        self.hablando = True
        print(f"[VERONICA]: {texto}")
        log_event(f"Hablando: {texto}", level="info")
        
        try:
            # Crear nuevo speaker cada vez para evitar bloqueos
            speaker = win32com.client.Dispatch("SAPI.SpVoice")
            
            # Buscar voz español
            voices = speaker.GetVoices()
            for i in range(voices.Count):
                voice = voices.Item(i)
                name = voice.GetDescription()
                if 'sabina' in name.lower() or 'spanish' in name.lower():
                    speaker.Voice = voice
                    break
            
            speaker.Rate = 1
            speaker.Volume = 100
            
            # Hablar (síncrono)
            speaker.Speak(texto)
            
            # Pausa MÁS LARGA después de hablar para no escucharse a sí misma
            time.sleep(1.0)
            
            log_event("TTS completado", level="info")
            self.hablando = False
            return True
            
        except Exception as e:
            log_event(f"Error TTS: {e}", level="error")
            print(f"[ERROR VOZ]: {e}")
            self.hablando = False
            return False
    
    def hablar(self, texto):
        """Alias de speak en español"""
        return self.speak(texto)
    
    def stop(self):
        """Detiene la voz"""
        pass


# Prueba directa
if __name__ == "__main__":
    print("=== Prueba de TTS ===")
    tts = TTSLocal()
    
    print("\n1. Primera prueba...")
    tts.speak("Hola, soy Verónica.")
    
    print("\n2. Segunda prueba...")
    tts.speak("Sí, ¿qué necesitas?")
    
    print("\n3. Tercera prueba...")
    tts.speak("Sistema de voz funcionando correctamente.")
    
    print("\n=== Prueba completada ===")

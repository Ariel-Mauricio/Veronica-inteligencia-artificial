import vosk
import sounddevice as sd
import queue
import json
import sys
from jarvis_core.logger import log_event
from jarvis_core.config import MODEL_PATH

# Desactivar logs de Vosk
vosk.SetLogLevel(-1)

class STTLocal:
    """Speech-to-Text local usando Vosk"""
    
    def __init__(self, model_path=MODEL_PATH):
        log_event("Inicializando STT", level="info")
        self.model_path = model_path
        self.model = None
        self.samplerate = 16000
        self.device = None
        self.q = queue.Queue()
        
        self._load_model()
        self._configure_device()
    
    def _load_model(self):
        """Carga el modelo de Vosk"""
        try:
            log_event(f"Cargando modelo Vosk: {self.model_path}", level="info")
            self.model = vosk.Model(self.model_path)
            log_event("Modelo Vosk cargado", level="info")
        except Exception as e:
            log_event(f"Error cargando modelo Vosk: {e}", level="error")
            raise
    
    def _configure_device(self):
        """Configura el dispositivo de audio"""
        try:
            devices = sd.query_devices()
            for i, device in enumerate(devices):
                if device['max_input_channels'] > 0:
                    self.device = i
                    log_event(f"STT usando dispositivo: {device['name']}", level="info")
                    return
        except Exception as e:
            log_event(f"Error configurando audio: {e}", level="error")
    
    def _callback(self, indata, frames, time, status):
        self.q.put(bytes(indata))
    
    def transcribe(self, segundos=5):
        """Transcribe audio por los segundos especificados"""
        import time as t
        
        # Esperar antes de escuchar (evita capturar eco de Verónica)
        t.sleep(0.5)
        
        log_event(f"Escuchando por {segundos} segundos...", level="info")
        print(f"[Escuchando {segundos}s...]")
        
        try:
            # Limpiar cola completamente
            while not self.q.empty():
                try:
                    self.q.get_nowait()
                except:
                    break
            
            with sd.RawInputStream(
                samplerate=self.samplerate,
                blocksize=8000,
                dtype='int16',
                channels=1,
                callback=self._callback,
                device=self.device
            ):
                rec = vosk.KaldiRecognizer(self.model, self.samplerate)
                texto_acumulado = ""
                
                iteraciones = int(self.samplerate / 8000 * segundos)
                
                for _ in range(iteraciones):
                    data = self.q.get()
                    if rec.AcceptWaveform(data):
                        result = json.loads(rec.Result())
                        texto = result.get('text', '')
                        if texto:
                            texto_acumulado += texto + " "
                
                # Resultado final
                final = json.loads(rec.FinalResult())
                texto_final = final.get('text', '')
                if texto_final:
                    texto_acumulado += texto_final
                
                texto_acumulado = texto_acumulado.strip()
                
                if texto_acumulado:
                    log_event(f"Transcripción: '{texto_acumulado}'", level="info")
                    print(f"[Escuchado]: {texto_acumulado}")
                
                return texto_acumulado
                
        except Exception as e:
            log_event(f"Error en transcripción: {e}", level="error")
            return ""

import vosk
import sounddevice as sd
import queue
import json
from jarvis_core.logger import log_event
from jarvis_core.config import WAKE_WORD, MODEL_PATH

# Desactivar logs de Vosk
vosk.SetLogLevel(-1)

class WakeWordListener:
    """Detector de palabra clave (wake word)"""
    
    def __init__(self, model_path=MODEL_PATH):
        log_event("Inicializando WakeWordListener", level="info")
        self.model_path = model_path
        self.model = None
        self.samplerate = 16000
        self.device = None
        self.q = queue.Queue()
        self.wake_word = WAKE_WORD.lower()
        
        self._load_model()
        self._configure_device()
        log_event(f"Wake word configurada: '{self.wake_word}'", level="info")
    
    def _load_model(self):
        """Carga el modelo Vosk"""
        try:
            log_event(f"Cargando modelo: {self.model_path}", level="info")
            self.model = vosk.Model(self.model_path)
            log_event("Modelo cargado correctamente", level="info")
        except Exception as e:
            log_event(f"Error cargando modelo: {e}", level="error")
            raise
    
    def _configure_device(self):
        """Configura el dispositivo de audio de entrada"""
        try:
            devices = sd.query_devices()
            for i, device in enumerate(devices):
                if device['max_input_channels'] > 0:
                    self.device = i
                    log_event(f"Dispositivo de entrada: {device['name']}", level="info")
                    return
            log_event("No se encontró dispositivo de entrada", level="error")
        except Exception as e:
            log_event(f"Error configurando dispositivo: {e}", level="error")
    
    def _callback(self, indata, frames, time, status):
        if status:
            log_event(f"Audio status: {status}", level="warning")
        self.q.put(bytes(indata))
    
    def listen(self):
        """Escucha continuamente hasta detectar la wake word"""
        import time
        
        log_event("Esperando wake word...", level="info")
        print(f"\n[Esperando 'Verónica'...]")
        
        try:
            # Limpiar cola completamente
            while not self.q.empty():
                try:
                    self.q.get_nowait()
                except:
                    break
            
            # Pequeña pausa para que no capture eco
            time.sleep(0.3)
            
            with sd.RawInputStream(
                samplerate=self.samplerate,
                blocksize=8000,
                dtype='int16',
                channels=1,
                callback=self._callback,
                device=self.device
            ):
                rec = vosk.KaldiRecognizer(self.model, self.samplerate)
                
                while True:
                    data = self.q.get()
                    
                    if rec.AcceptWaveform(data):
                        result = json.loads(rec.Result())
                        text = result.get('text', '').lower().strip()
                        
                        # Ignorar textos muy cortos o ruido
                        if not text or len(text) < 3:
                            continue
                        
                        # Buscar wake word - SOLO "veronica" exacto
                        if 'veronica' in text or 'verónica' in text:
                            print(f"[Detectado]: {text}")
                            log_event("¡Wake word detectada!", level="info")
                            # Limpiar cola antes de retornar
                            while not self.q.empty():
                                try:
                                    self.q.get_nowait()
                                except:
                                    break
                            return True
                        
        except Exception as e:
            log_event(f"Error en listen: {e}", level="error")
            return False

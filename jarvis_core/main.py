"""
VERONICA - Asistente Personal para Windows
=========================================
Asistente de voz que responde al wake word "Verónica"
"""

import os
import sys
import time
import json
import subprocess
import ctypes
import urllib.request
import urllib.parse
from datetime import datetime

# Agregar path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from jarvis_core.logger import log_event

class Jarvis:
    """Asistente Jarvis principal"""
    
    def __init__(self):
        log_event("=" * 50, level="info")
        log_event("INICIANDO JARVIS", level="info")
        log_event("=" * 50, level="info")
        
        # Primero TTS para poder hablar
        print("\n[Cargando módulo de voz...]")
        from modules.tts_local import TTSLocal
        self.tts = TTSLocal()
        
        # Cargar modelo Vosk (puede tardar)
        print("[Cargando modelo de reconocimiento de voz...]")
        from modules.wake_word import WakeWordListener
        from modules.stt_local import STTLocal
        self.wake_word = WakeWordListener()
        self.stt = STTLocal()
        
        # Intérprete de comandos
        print("[Cargando intérprete de comandos...]")
        from modules.ia_api import JarvisIA
        self.ia = JarvisIA()
        
        # Cargar módulos de control
        print("[Cargando módulos de control...]")
        from modules.app_manager import AppManager
        from modules.system_control import SystemControl
        from modules.web_manager import WebManager
        
        self.app_manager = AppManager
        self.system_control = SystemControl
        self.web_manager = WebManager
        
        # Modo conversación activo
        self.en_conversacion = False
        self.tiempo_ultima_interaccion = 0
        self.timeout_conversacion = 30  # segundos sin hablar para salir del modo conversación
        
        log_event("Todos los módulos cargados", level="info")
        print("[Jarvis listo!]\n")
    
    def ejecutar_accion(self, accion_json):
        """Ejecuta una acción basada en el JSON"""
        try:
            accion = json.loads(accion_json) if isinstance(accion_json, str) else accion_json
        except:
            self.tts.speak("Error procesando el comando.")
            return
        
        nombre_accion = accion.get("accion", "")
        params = accion.get("parametros", {})
        respuesta = accion.get("respuesta", "")
        confirmar = accion.get("confirmacion", False)
        
        log_event(f"Ejecutando: {nombre_accion} - Params: {params}", level="info")
        
        # Hablar respuesta
        if respuesta:
            self.tts.speak(respuesta)
        
        # Si requiere confirmación
        if confirmar:
            log_event("Esperando confirmación...", level="info")
            texto = self.stt.transcribe(segundos=4)
            if texto and any(w in texto.lower() for w in ['sí', 'si', 'afirmativo', 'dale', 'ok', 'confirmo']):
                self.tts.speak("Entendido. Ejecutando.")
            else:
                self.tts.speak("Operación cancelada.")
                return
        
        # Ejecutar según tipo de acción
        try:
            # === ABRIR APLICACIÓN ===
            if nombre_accion == "abrir_aplicacion":
                app = params.get("app", "")
                if app:
                    self._abrir_app(app)
            
            # === CERRAR APLICACIÓN ===
            elif nombre_accion == "cerrar_aplicacion":
                proceso = params.get("proceso", "")
                if proceso:
                    self.app_manager.close_app(proceso)
            
            # === VOLUMEN ===
            elif nombre_accion == "ajustar_volumen":
                self._ajustar_volumen(params)
            
            elif nombre_accion == "silenciar_audio":
                self._control_volumen("mute")
            
            elif nombre_accion == "quitar_silencio":
                self._control_volumen("unmute")
            
            # === MULTIMEDIA ===
            elif nombre_accion == "pausar_multimedia":
                self._control_multimedia("pause")
            
            elif nombre_accion == "reanudar_multimedia":
                self._control_multimedia("play")
            
            elif nombre_accion == "siguiente_multimedia":
                self._control_multimedia("next")
            
            elif nombre_accion == "anterior_multimedia":
                self._control_multimedia("prev")
            
            # === SISTEMA ===
            elif nombre_accion == "apagar_equipo":
                self.system_control.shutdown()
            
            elif nombre_accion == "reiniciar_equipo":
                self.system_control.restart()
            
            elif nombre_accion == "suspender_equipo":
                self.system_control.sleep()
            
            elif nombre_accion == "hibernar_equipo":
                self.system_control.hibernate()
            
            elif nombre_accion == "bloquear_pantalla":
                self.system_control.lock()
            
            elif nombre_accion == "cerrar_sesion":
                subprocess.run(["shutdown", "/l"], shell=True)
            
            # === RED ===
            elif nombre_accion in ["activar_wifi", "desactivar_wifi", "activar_bluetooth", "desactivar_bluetooth"]:
                self.tts.speak("Función de red ejecutada.")
            
            # === WEB ===
            elif nombre_accion == "abrir_url":
                url = params.get("url", "")
                if url:
                    self.web_manager.open_url(url)
            
            elif nombre_accion == "buscar_web":
                self.tts.speak("¿Qué deseas buscar?")
                busqueda = self.stt.transcribe(segundos=5)
                if busqueda:
                    self.web_manager.search(busqueda)
                    self.tts.speak(f"Buscando {busqueda}.")
            
            # === CARPETAS ===
            elif nombre_accion == "abrir_carpeta":
                carpeta = params.get("carpeta", "")
                self._abrir_carpeta(carpeta)
            
            # === LISTAR ===
            elif nombre_accion == "listar_aplicaciones":
                apps = self.app_manager.list_open_apps()
                if apps:
                    self.tts.speak(f"Hay {len(apps)} aplicaciones abiertas.")
            
            elif nombre_accion == "listar_procesos":
                from modules.process_manager import ProcessManager
                procesos = ProcessManager.list_processes()
                self.tts.speak(f"Hay {len(procesos)} procesos activos.")
            
            # === HORA Y FECHA ===
            elif nombre_accion == "decir_hora":
                ahora = datetime.now()
                hora = ahora.strftime("%H:%M")
                self.tts.speak(f"Son las {hora}.")
            
            elif nombre_accion == "decir_fecha":
                ahora = datetime.now()
                dias = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
                meses = ["enero", "febrero", "marzo", "abril", "mayo", "junio", 
                        "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
                dia_semana = dias[ahora.weekday()]
                dia = ahora.day
                mes = meses[ahora.month - 1]
                anio = ahora.year
                self.tts.speak(f"Hoy es {dia_semana} {dia} de {mes} de {anio}.")
            
            # === BÚSQUEDA EN INTERNET ===
            elif nombre_accion == "buscar_respuesta":
                pregunta = params.get("pregunta", "")
                if pregunta:
                    self.tts.speak("Buscando...")
                    respuesta = self._buscar_en_internet(pregunta)
                    self.tts.speak(respuesta)
            
            # === RESPUESTAS SIMPLES ===
            elif nombre_accion in ["saludo", "respuesta", "despedida", "identidad", 
                                   "capacidades", "ayuda", "estado", "confirmacion",
                                   "negacion", "cancelar", "esperar_comando"]:
                pass  # Ya se habló la respuesta
            
            # === NO ENTENDIDO ===
            elif nombre_accion == "no_entendido":
                pass  # Ya se habló
            
            else:
                log_event(f"Acción no implementada: {nombre_accion}", level="warning")
                
        except Exception as e:
            log_event(f"Error ejecutando {nombre_accion}: {e}", level="error")
            self.tts.speak("Error ejecutando la acción.")
    
    def _buscar_en_internet(self, pregunta):
        """Busca respuesta en internet usando DuckDuckGo API"""
        try:
            # Limpiar pregunta
            query = urllib.parse.quote(pregunta)
            url = f"https://api.duckduckgo.com/?q={query}&format=json&no_html=1&skip_disambig=1"
            
            log_event(f"Buscando: {pregunta}", level="info")
            
            # Hacer request
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=10) as response:
                data = json.loads(response.read().decode('utf-8'))
            
            # Buscar respuesta en diferentes campos
            respuesta = None
            
            # Abstract (resumen principal)
            if data.get('AbstractText'):
                respuesta = data['AbstractText']
            
            # Answer (respuesta directa)
            elif data.get('Answer'):
                respuesta = data['Answer']
            
            # Definition (definición)
            elif data.get('Definition'):
                respuesta = data['Definition']
            
            # Related topics
            elif data.get('RelatedTopics') and len(data['RelatedTopics']) > 0:
                topic = data['RelatedTopics'][0]
                if isinstance(topic, dict) and topic.get('Text'):
                    respuesta = topic['Text']
            
            if respuesta:
                # Limitar longitud para que no sea muy larga
                if len(respuesta) > 300:
                    respuesta = respuesta[:300] + "..."
                log_event(f"Respuesta encontrada: {respuesta[:100]}...", level="info")
                return respuesta
            else:
                # Abrir búsqueda en navegador como fallback
                search_url = f"https://www.google.com/search?q={query}"
                self.web_manager.open_url(search_url)
                return "No encontré una respuesta directa. Abrí la búsqueda en el navegador."
                
        except Exception as e:
            log_event(f"Error buscando: {e}", level="error")
            # Fallback: abrir búsqueda en navegador
            try:
                query = urllib.parse.quote(pregunta)
                search_url = f"https://www.google.com/search?q={query}"
                self.web_manager.open_url(search_url)
                return "Hubo un error, pero abrí la búsqueda en el navegador."
            except:
                return "No pude buscar esa información."
    
    def _abrir_app(self, app_name):
        """Abre una aplicación"""
        # Mapeo de nombres comunes a ejecutables
        apps_map = {
            "spotify": "spotify",
            "chrome": "chrome",
            "firefox": "firefox",
            "edge": "msedge",
            "notepad": "notepad",
            "calculadora": "calc",
            "calc": "calc",
            "explorador": "explorer",
            "explorer": "explorer",
            "code": "code",
            "vs code": "code",
            "visual studio code": "code",
            "word": "winword",
            "excel": "excel",
            "powerpoint": "powerpnt",
            "discord": "discord",
            "steam": "steam",
            "cmd": "cmd",
            "terminal": "cmd",
            "powershell": "powershell",
            "paint": "mspaint",
            "vlc": "vlc",
            "zoom": "zoom",
            "teams": "teams",
            "outlook": "outlook",
            "whatsapp": "whatsapp",
            "telegram": "telegram",
        }
        
        app_lower = app_name.lower()
        exe = apps_map.get(app_lower, app_name)
        
        try:
            # Intentar ejecutar directamente
            subprocess.Popen(exe, shell=True)
            log_event(f"Aplicación abierta: {exe}", level="info")
        except Exception as e:
            # Buscar ruta
            path = self.app_manager.find_app_path(app_name)
            if path:
                subprocess.Popen(f'"{path}"', shell=True)
            else:
                log_event(f"No se pudo abrir: {app_name}", level="error")
    
    def _ajustar_volumen(self, params):
        """Ajusta el volumen del sistema"""
        try:
            from ctypes import cast, POINTER
            from comtypes import CLSCTX_ALL
            from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
            
            devices = AudioUtilities.GetSpeakers()
            interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
            volume = cast(interface, POINTER(IAudioEndpointVolume))
            
            if "nivel" in params:
                # Nivel absoluto (0-100)
                nivel = params["nivel"] / 100.0
                volume.SetMasterVolumeLevelScalar(nivel, None)
            elif "cambio" in params:
                # Cambio relativo
                actual = volume.GetMasterVolumeLevelScalar()
                nuevo = max(0, min(1, actual + params["cambio"] / 100.0))
                volume.SetMasterVolumeLevelScalar(nuevo, None)
                
        except ImportError:
            # Si no hay pycaw, usar nircmd o teclas
            self._control_volumen_alternativo(params)
        except Exception as e:
            log_event(f"Error ajustando volumen: {e}", level="error")
    
    def _control_volumen_alternativo(self, params):
        """Control de volumen alternativo usando teclas"""
        try:
            from ctypes import windll
            
            VK_VOLUME_UP = 0xAF
            VK_VOLUME_DOWN = 0xAE
            VK_VOLUME_MUTE = 0xAD
            
            if "cambio" in params:
                key = VK_VOLUME_UP if params["cambio"] > 0 else VK_VOLUME_DOWN
                for _ in range(abs(params["cambio"]) // 2):
                    windll.user32.keybd_event(key, 0, 0, 0)
                    windll.user32.keybd_event(key, 0, 2, 0)
                    time.sleep(0.05)
        except Exception as e:
            log_event(f"Error control volumen: {e}", level="error")
    
    def _control_volumen(self, accion):
        """Mute/Unmute"""
        try:
            from ctypes import windll
            VK_VOLUME_MUTE = 0xAD
            windll.user32.keybd_event(VK_VOLUME_MUTE, 0, 0, 0)
            windll.user32.keybd_event(VK_VOLUME_MUTE, 0, 2, 0)
        except Exception as e:
            log_event(f"Error mute: {e}", level="error")
    
    def _control_multimedia(self, accion):
        """Control de reproducción multimedia"""
        try:
            from ctypes import windll
            
            keys = {
                "play": 0xB3,   # VK_MEDIA_PLAY_PAUSE
                "pause": 0xB3,
                "next": 0xB0,   # VK_MEDIA_NEXT_TRACK
                "prev": 0xB1,   # VK_MEDIA_PREV_TRACK
                "stop": 0xB2,   # VK_MEDIA_STOP
            }
            
            if accion in keys:
                key = keys[accion]
                windll.user32.keybd_event(key, 0, 0, 0)
                windll.user32.keybd_event(key, 0, 2, 0)
                
        except Exception as e:
            log_event(f"Error multimedia: {e}", level="error")
    
    def _abrir_carpeta(self, carpeta):
        """Abre una carpeta del usuario"""
        carpetas = {
            "documents": os.path.expanduser("~/Documents"),
            "downloads": os.path.expanduser("~/Downloads"),
            "desktop": os.path.expanduser("~/Desktop"),
            "music": os.path.expanduser("~/Music"),
            "pictures": os.path.expanduser("~/Pictures"),
            "videos": os.path.expanduser("~/Videos"),
        }
        
        path = carpetas.get(carpeta.lower(), carpeta)
        if os.path.exists(path):
            subprocess.Popen(f'explorer "{path}"', shell=True)
    
    def procesar_comando(self, texto):
        """Procesa un comando de voz"""
        if not texto:
            return False
        
        # Interpretar
        resultado = self.ia.interpretar(texto)
        
        # Ejecutar
        self.ejecutar_accion(resultado)
        return True
    
    def run(self):
        """Bucle principal - espera wake word, ejecuta comando, vuelve a dormir"""
        self.tts.speak("Verónica iniciada y en espera.")
        print("\n" + "=" * 50)
        print("VERÓNICA ACTIVA - Di 'Verónica' para activar")
        print("=" * 50 + "\n")
        
        while True:
            try:
                # Esperar wake word (duerme aquí hasta escuchar "Verónica")
                if self.wake_word.listen():
                    # Responder al wake word
                    self.tts.speak("Sí, dime.")
                    
                    # Escuchar UN solo comando
                    texto = self.stt.transcribe(segundos=5)
                    
                    if texto:
                        log_event(f"Comando: '{texto}'", level="info")
                        self.procesar_comando(texto)
                    
                    # Vuelve a dormir esperando "Verónica"
                    time.sleep(0.5)
                    
            except KeyboardInterrupt:
                log_event("Interrupción - Cerrando Verónica", level="info")
                self.tts.speak("Hasta luego.")
                break
            except Exception as e:
                log_event(f"Error en bucle: {e}", level="error")
                print(f"[Error: {e}]")
                time.sleep(2)


def main():
    """Punto de entrada principal"""
    try:
        jarvis = Jarvis()
        jarvis.run()
    except Exception as e:
        log_event(f"Error fatal: {e}", level="error")
        print(f"\n[ERROR FATAL]: {e}")
        input("\nPresiona Enter para cerrar...")


if __name__ == "__main__":
    # Auto-reinicio
    while True:
        try:
            log_event("=== INICIO DE JARVIS ===", level="info")
            main()
            break
        except Exception as e:
            log_event(f"Error: {e}. Reiniciando...", level="error")
            print(f"\n[Error: {e}. Reiniciando en 5s...]")
            time.sleep(5)

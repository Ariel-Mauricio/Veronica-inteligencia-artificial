import json
import re
import datetime
from jarvis_core.logger import log_event
from modules.app_manager import AppManager

# ============================================================
# DICCIONARIO COMPLETO DE COMANDOS EN ESPAÑOL
# ============================================================

COMANDOS = {
    # ==================== ABRIR APLICACIONES ====================
    "abre spotify": {"accion": "abrir_aplicacion", "params": {"app": "spotify"}, "resp": "Abriendo Spotify, señor."},
    "abrir spotify": {"accion": "abrir_aplicacion", "params": {"app": "spotify"}, "resp": "Abriendo Spotify, señor."},
    "pon spotify": {"accion": "abrir_aplicacion", "params": {"app": "spotify"}, "resp": "Abriendo Spotify, señor."},
    "abre chrome": {"accion": "abrir_aplicacion", "params": {"app": "chrome"}, "resp": "Abriendo Chrome, señor."},
    "abrir chrome": {"accion": "abrir_aplicacion", "params": {"app": "chrome"}, "resp": "Abriendo Chrome, señor."},
    "abre el navegador": {"accion": "abrir_aplicacion", "params": {"app": "chrome"}, "resp": "Abriendo navegador, señor."},
    "abre navegador": {"accion": "abrir_aplicacion", "params": {"app": "chrome"}, "resp": "Abriendo navegador, señor."},
    "abre firefox": {"accion": "abrir_aplicacion", "params": {"app": "firefox"}, "resp": "Abriendo Firefox, señor."},
    "abre edge": {"accion": "abrir_aplicacion", "params": {"app": "msedge"}, "resp": "Abriendo Edge, señor."},
    "abre notepad": {"accion": "abrir_aplicacion", "params": {"app": "notepad"}, "resp": "Abriendo Bloc de notas, señor."},
    "abre bloc de notas": {"accion": "abrir_aplicacion", "params": {"app": "notepad"}, "resp": "Abriendo Bloc de notas, señor."},
    "abre el bloc de notas": {"accion": "abrir_aplicacion", "params": {"app": "notepad"}, "resp": "Abriendo Bloc de notas, señor."},
    "abre calculadora": {"accion": "abrir_aplicacion", "params": {"app": "calc"}, "resp": "Abriendo Calculadora, señor."},
    "abre la calculadora": {"accion": "abrir_aplicacion", "params": {"app": "calc"}, "resp": "Abriendo Calculadora, señor."},
    "abre explorador": {"accion": "abrir_aplicacion", "params": {"app": "explorer"}, "resp": "Abriendo Explorador, señor."},
    "abre el explorador": {"accion": "abrir_aplicacion", "params": {"app": "explorer"}, "resp": "Abriendo Explorador, señor."},
    "abre explorador de archivos": {"accion": "abrir_aplicacion", "params": {"app": "explorer"}, "resp": "Abriendo Explorador, señor."},
    "abre visual studio code": {"accion": "abrir_aplicacion", "params": {"app": "code"}, "resp": "Abriendo Visual Studio Code, señor."},
    "abre vs code": {"accion": "abrir_aplicacion", "params": {"app": "code"}, "resp": "Abriendo VS Code, señor."},
    "abre code": {"accion": "abrir_aplicacion", "params": {"app": "code"}, "resp": "Abriendo VS Code, señor."},
    "abre word": {"accion": "abrir_aplicacion", "params": {"app": "winword"}, "resp": "Abriendo Word, señor."},
    "abre excel": {"accion": "abrir_aplicacion", "params": {"app": "excel"}, "resp": "Abriendo Excel, señor."},
    "abre powerpoint": {"accion": "abrir_aplicacion", "params": {"app": "powerpnt"}, "resp": "Abriendo PowerPoint, señor."},
    "abre discord": {"accion": "abrir_aplicacion", "params": {"app": "discord"}, "resp": "Abriendo Discord, señor."},
    "abre steam": {"accion": "abrir_aplicacion", "params": {"app": "steam"}, "resp": "Abriendo Steam, señor."},
    "abre whatsapp": {"accion": "abrir_aplicacion", "params": {"app": "whatsapp"}, "resp": "Abriendo WhatsApp, señor."},
    "abre telegram": {"accion": "abrir_aplicacion", "params": {"app": "telegram"}, "resp": "Abriendo Telegram, señor."},
    "abre paint": {"accion": "abrir_aplicacion", "params": {"app": "mspaint"}, "resp": "Abriendo Paint, señor."},
    "abre cmd": {"accion": "abrir_aplicacion", "params": {"app": "cmd"}, "resp": "Abriendo terminal, señor."},
    "abre terminal": {"accion": "abrir_aplicacion", "params": {"app": "cmd"}, "resp": "Abriendo terminal, señor."},
    "abre powershell": {"accion": "abrir_aplicacion", "params": {"app": "powershell"}, "resp": "Abriendo PowerShell, señor."},
    "abre configuración": {"accion": "abrir_aplicacion", "params": {"app": "ms-settings:"}, "resp": "Abriendo Configuración, señor."},
    "abre ajustes": {"accion": "abrir_aplicacion", "params": {"app": "ms-settings:"}, "resp": "Abriendo Configuración, señor."},
    "abre panel de control": {"accion": "abrir_aplicacion", "params": {"app": "control"}, "resp": "Abriendo Panel de control, señor."},
    "abre administrador de tareas": {"accion": "abrir_aplicacion", "params": {"app": "taskmgr"}, "resp": "Abriendo Administrador de tareas, señor."},
    "abre vlc": {"accion": "abrir_aplicacion", "params": {"app": "vlc"}, "resp": "Abriendo VLC, señor."},
    "abre zoom": {"accion": "abrir_aplicacion", "params": {"app": "zoom"}, "resp": "Abriendo Zoom, señor."},
    "abre teams": {"accion": "abrir_aplicacion", "params": {"app": "teams"}, "resp": "Abriendo Teams, señor."},
    "abre outlook": {"accion": "abrir_aplicacion", "params": {"app": "outlook"}, "resp": "Abriendo Outlook, señor."},
    "abre photoshop": {"accion": "abrir_aplicacion", "params": {"app": "photoshop"}, "resp": "Abriendo Photoshop, señor."},
    
    # ==================== CERRAR APLICACIONES ====================
    "cierra spotify": {"accion": "cerrar_aplicacion", "params": {"proceso": "spotify"}, "resp": "Cerrando Spotify, señor."},
    "cerrar spotify": {"accion": "cerrar_aplicacion", "params": {"proceso": "spotify"}, "resp": "Cerrando Spotify, señor."},
    "cierra chrome": {"accion": "cerrar_aplicacion", "params": {"proceso": "chrome"}, "resp": "Cerrando Chrome, señor."},
    "cerrar chrome": {"accion": "cerrar_aplicacion", "params": {"proceso": "chrome"}, "resp": "Cerrando Chrome, señor."},
    "cierra el navegador": {"accion": "cerrar_aplicacion", "params": {"proceso": "chrome"}, "resp": "Cerrando navegador, señor."},
    "cierra firefox": {"accion": "cerrar_aplicacion", "params": {"proceso": "firefox"}, "resp": "Cerrando Firefox, señor."},
    "cierra edge": {"accion": "cerrar_aplicacion", "params": {"proceso": "msedge"}, "resp": "Cerrando Edge, señor."},
    "cierra notepad": {"accion": "cerrar_aplicacion", "params": {"proceso": "notepad"}, "resp": "Cerrando Bloc de notas, señor."},
    "cierra bloc de notas": {"accion": "cerrar_aplicacion", "params": {"proceso": "notepad"}, "resp": "Cerrando Bloc de notas, señor."},
    "cierra discord": {"accion": "cerrar_aplicacion", "params": {"proceso": "discord"}, "resp": "Cerrando Discord, señor."},
    "cierra steam": {"accion": "cerrar_aplicacion", "params": {"proceso": "steam"}, "resp": "Cerrando Steam, señor."},
    "cierra word": {"accion": "cerrar_aplicacion", "params": {"proceso": "winword"}, "resp": "Cerrando Word, señor."},
    "cierra excel": {"accion": "cerrar_aplicacion", "params": {"proceso": "excel"}, "resp": "Cerrando Excel, señor."},
    "cierra vs code": {"accion": "cerrar_aplicacion", "params": {"proceso": "code"}, "resp": "Cerrando VS Code, señor."},
    "cierra visual studio code": {"accion": "cerrar_aplicacion", "params": {"proceso": "code"}, "resp": "Cerrando VS Code, señor."},
    "cierra todo": {"accion": "cerrar_todo", "params": {}, "resp": "Cerrando todas las aplicaciones, señor."},
    
    # ==================== CONTROL DE VOLUMEN ====================
    "sube el volumen": {"accion": "ajustar_volumen", "params": {"cambio": 10}, "resp": "Subiendo volumen, señor."},
    "subir volumen": {"accion": "ajustar_volumen", "params": {"cambio": 10}, "resp": "Subiendo volumen, señor."},
    "sube volumen": {"accion": "ajustar_volumen", "params": {"cambio": 10}, "resp": "Subiendo volumen, señor."},
    "más volumen": {"accion": "ajustar_volumen", "params": {"cambio": 10}, "resp": "Subiendo volumen, señor."},
    "volumen arriba": {"accion": "ajustar_volumen", "params": {"cambio": 10}, "resp": "Subiendo volumen, señor."},
    "baja el volumen": {"accion": "ajustar_volumen", "params": {"cambio": -10}, "resp": "Bajando volumen, señor."},
    "bajar volumen": {"accion": "ajustar_volumen", "params": {"cambio": -10}, "resp": "Bajando volumen, señor."},
    "baja volumen": {"accion": "ajustar_volumen", "params": {"cambio": -10}, "resp": "Bajando volumen, señor."},
    "menos volumen": {"accion": "ajustar_volumen", "params": {"cambio": -10}, "resp": "Bajando volumen, señor."},
    "volumen abajo": {"accion": "ajustar_volumen", "params": {"cambio": -10}, "resp": "Bajando volumen, señor."},
    "silencia": {"accion": "silenciar_audio", "params": {}, "resp": "Silenciando audio, señor."},
    "silencio": {"accion": "silenciar_audio", "params": {}, "resp": "Silenciando audio, señor."},
    "silenciar": {"accion": "silenciar_audio", "params": {}, "resp": "Silenciando audio, señor."},
    "mute": {"accion": "silenciar_audio", "params": {}, "resp": "Silenciando audio, señor."},
    "quita el silencio": {"accion": "quitar_silencio", "params": {}, "resp": "Quitando silencio, señor."},
    "activa el sonido": {"accion": "quitar_silencio", "params": {}, "resp": "Activando sonido, señor."},
    "volumen al máximo": {"accion": "ajustar_volumen", "params": {"nivel": 100}, "resp": "Volumen al máximo, señor."},
    "volumen al mínimo": {"accion": "ajustar_volumen", "params": {"nivel": 10}, "resp": "Volumen al mínimo, señor."},
    "volumen a la mitad": {"accion": "ajustar_volumen", "params": {"nivel": 50}, "resp": "Volumen al 50%, señor."},
    
    # ==================== MULTIMEDIA ====================
    "pausa": {"accion": "pausar_multimedia", "params": {}, "resp": "Pausando reproducción, señor."},
    "pausar": {"accion": "pausar_multimedia", "params": {}, "resp": "Pausando reproducción, señor."},
    "pausa la música": {"accion": "pausar_multimedia", "params": {}, "resp": "Pausando música, señor."},
    "para la música": {"accion": "pausar_multimedia", "params": {}, "resp": "Pausando música, señor."},
    "reproducir": {"accion": "reanudar_multimedia", "params": {}, "resp": "Reanudando reproducción, señor."},
    "play": {"accion": "reanudar_multimedia", "params": {}, "resp": "Reanudando reproducción, señor."},
    "continúa": {"accion": "reanudar_multimedia", "params": {}, "resp": "Continuando reproducción, señor."},
    "reanuda": {"accion": "reanudar_multimedia", "params": {}, "resp": "Reanudando reproducción, señor."},
    "siguiente canción": {"accion": "siguiente_multimedia", "params": {}, "resp": "Siguiente canción, señor."},
    "siguiente": {"accion": "siguiente_multimedia", "params": {}, "resp": "Siguiente, señor."},
    "canción anterior": {"accion": "anterior_multimedia", "params": {}, "resp": "Canción anterior, señor."},
    "anterior": {"accion": "anterior_multimedia", "params": {}, "resp": "Anterior, señor."},
    
    # ==================== CONTROL DEL SISTEMA ====================
    "apaga el equipo": {"accion": "apagar_equipo", "params": {}, "resp": "¿Confirma apagar el equipo, señor?", "confirmar": True},
    "apagar equipo": {"accion": "apagar_equipo", "params": {}, "resp": "¿Confirma apagar el equipo, señor?", "confirmar": True},
    "apaga la computadora": {"accion": "apagar_equipo", "params": {}, "resp": "¿Confirma apagar el equipo, señor?", "confirmar": True},
    "apagar computadora": {"accion": "apagar_equipo", "params": {}, "resp": "¿Confirma apagar el equipo, señor?", "confirmar": True},
    "apaga el pc": {"accion": "apagar_equipo", "params": {}, "resp": "¿Confirma apagar el equipo, señor?", "confirmar": True},
    "apagar": {"accion": "apagar_equipo", "params": {}, "resp": "¿Confirma apagar el equipo, señor?", "confirmar": True},
    "reinicia el equipo": {"accion": "reiniciar_equipo", "params": {}, "resp": "¿Confirma reiniciar el equipo, señor?", "confirmar": True},
    "reiniciar equipo": {"accion": "reiniciar_equipo", "params": {}, "resp": "¿Confirma reiniciar el equipo, señor?", "confirmar": True},
    "reinicia la computadora": {"accion": "reiniciar_equipo", "params": {}, "resp": "¿Confirma reiniciar el equipo, señor?", "confirmar": True},
    "reiniciar": {"accion": "reiniciar_equipo", "params": {}, "resp": "¿Confirma reiniciar el equipo, señor?", "confirmar": True},
    "suspende el equipo": {"accion": "suspender_equipo", "params": {}, "resp": "Suspendiendo equipo, señor."},
    "suspender equipo": {"accion": "suspender_equipo", "params": {}, "resp": "Suspendiendo equipo, señor."},
    "suspender": {"accion": "suspender_equipo", "params": {}, "resp": "Suspendiendo equipo, señor."},
    "dormir": {"accion": "suspender_equipo", "params": {}, "resp": "Suspendiendo equipo, señor."},
    "hiberna": {"accion": "hibernar_equipo", "params": {}, "resp": "Hibernando equipo, señor."},
    "hibernar": {"accion": "hibernar_equipo", "params": {}, "resp": "Hibernando equipo, señor."},
    "bloquea la pantalla": {"accion": "bloquear_pantalla", "params": {}, "resp": "Bloqueando pantalla, señor."},
    "bloquear pantalla": {"accion": "bloquear_pantalla", "params": {}, "resp": "Bloqueando pantalla, señor."},
    "bloquea el equipo": {"accion": "bloquear_pantalla", "params": {}, "resp": "Bloqueando pantalla, señor."},
    "bloquear": {"accion": "bloquear_pantalla", "params": {}, "resp": "Bloqueando pantalla, señor."},
    "cierra sesión": {"accion": "cerrar_sesion", "params": {}, "resp": "¿Confirma cerrar sesión, señor?", "confirmar": True},
    "cerrar sesión": {"accion": "cerrar_sesion", "params": {}, "resp": "¿Confirma cerrar sesión, señor?", "confirmar": True},
    
    # ==================== RED Y CONECTIVIDAD ====================
    "activa el wifi": {"accion": "activar_wifi", "params": {}, "resp": "Activando WiFi, señor."},
    "activar wifi": {"accion": "activar_wifi", "params": {}, "resp": "Activando WiFi, señor."},
    "enciende el wifi": {"accion": "activar_wifi", "params": {}, "resp": "Activando WiFi, señor."},
    "desactiva el wifi": {"accion": "desactivar_wifi", "params": {}, "resp": "Desactivando WiFi, señor."},
    "desactivar wifi": {"accion": "desactivar_wifi", "params": {}, "resp": "Desactivando WiFi, señor."},
    "apaga el wifi": {"accion": "desactivar_wifi", "params": {}, "resp": "Desactivando WiFi, señor."},
    "activa bluetooth": {"accion": "activar_bluetooth", "params": {}, "resp": "Activando Bluetooth, señor."},
    "activar bluetooth": {"accion": "activar_bluetooth", "params": {}, "resp": "Activando Bluetooth, señor."},
    "enciende bluetooth": {"accion": "activar_bluetooth", "params": {}, "resp": "Activando Bluetooth, señor."},
    "desactiva bluetooth": {"accion": "desactivar_bluetooth", "params": {}, "resp": "Desactivando Bluetooth, señor."},
    "desactivar bluetooth": {"accion": "desactivar_bluetooth", "params": {}, "resp": "Desactivando Bluetooth, señor."},
    "apaga bluetooth": {"accion": "desactivar_bluetooth", "params": {}, "resp": "Desactivando Bluetooth, señor."},
    "conecta vpn": {"accion": "activar_vpn", "params": {}, "resp": "Conectando VPN, señor."},
    "activa vpn": {"accion": "activar_vpn", "params": {}, "resp": "Activando VPN, señor."},
    
    # ==================== INFORMACIÓN Y HORA ====================
    "qué hora es": {"accion": "decir_hora", "params": {}, "resp": ""},
    "dime la hora": {"accion": "decir_hora", "params": {}, "resp": ""},
    "hora": {"accion": "decir_hora", "params": {}, "resp": ""},
    "qué día es": {"accion": "decir_fecha", "params": {}, "resp": ""},
    "qué fecha es": {"accion": "decir_fecha", "params": {}, "resp": ""},
    "dime la fecha": {"accion": "decir_fecha", "params": {}, "resp": ""},
    "fecha": {"accion": "decir_fecha", "params": {}, "resp": ""},
    "qué día es hoy": {"accion": "decir_fecha", "params": {}, "resp": ""},
    
    # ==================== WEB ====================
    "abre youtube": {"accion": "abrir_url", "params": {"url": "https://www.youtube.com"}, "resp": "Abriendo YouTube, señor."},
    "abrir youtube": {"accion": "abrir_url", "params": {"url": "https://www.youtube.com"}, "resp": "Abriendo YouTube, señor."},
    "abre google": {"accion": "abrir_url", "params": {"url": "https://www.google.com"}, "resp": "Abriendo Google, señor."},
    "abrir google": {"accion": "abrir_url", "params": {"url": "https://www.google.com"}, "resp": "Abriendo Google, señor."},
    "abre gmail": {"accion": "abrir_url", "params": {"url": "https://mail.google.com"}, "resp": "Abriendo Gmail, señor."},
    "abre el correo": {"accion": "abrir_url", "params": {"url": "https://mail.google.com"}, "resp": "Abriendo correo, señor."},
    "abre github": {"accion": "abrir_url", "params": {"url": "https://github.com"}, "resp": "Abriendo GitHub, señor."},
    "abre facebook": {"accion": "abrir_url", "params": {"url": "https://www.facebook.com"}, "resp": "Abriendo Facebook, señor."},
    "abre twitter": {"accion": "abrir_url", "params": {"url": "https://twitter.com"}, "resp": "Abriendo Twitter, señor."},
    "abre instagram": {"accion": "abrir_url", "params": {"url": "https://www.instagram.com"}, "resp": "Abriendo Instagram, señor."},
    "abre netflix": {"accion": "abrir_url", "params": {"url": "https://www.netflix.com"}, "resp": "Abriendo Netflix, señor."},
    "abre amazon": {"accion": "abrir_url", "params": {"url": "https://www.amazon.com"}, "resp": "Abriendo Amazon, señor."},
    "abre mercado libre": {"accion": "abrir_url", "params": {"url": "https://www.mercadolibre.com"}, "resp": "Abriendo Mercado Libre, señor."},
    "abre chat gpt": {"accion": "abrir_url", "params": {"url": "https://chat.openai.com"}, "resp": "Abriendo ChatGPT, señor."},
    "abre chatgpt": {"accion": "abrir_url", "params": {"url": "https://chat.openai.com"}, "resp": "Abriendo ChatGPT, señor."},
    "busca en google": {"accion": "buscar_web", "params": {}, "resp": "¿Qué desea buscar, señor?"},
    "buscar en google": {"accion": "buscar_web", "params": {}, "resp": "¿Qué desea buscar, señor?"},
    
    # ==================== PROCESOS ====================
    "lista los procesos": {"accion": "listar_procesos", "params": {}, "resp": "Listando procesos activos, señor."},
    "listar procesos": {"accion": "listar_procesos", "params": {}, "resp": "Listando procesos activos, señor."},
    "qué aplicaciones hay abiertas": {"accion": "listar_aplicaciones", "params": {}, "resp": "Listando aplicaciones abiertas, señor."},
    "qué está abierto": {"accion": "listar_aplicaciones", "params": {}, "resp": "Listando aplicaciones abiertas, señor."},
    "aplicaciones abiertas": {"accion": "listar_aplicaciones", "params": {}, "resp": "Listando aplicaciones abiertas, señor."},
    
    # ==================== ARCHIVOS ====================
    "crea un archivo": {"accion": "crear_archivo", "params": {}, "resp": "¿Cómo desea llamar al archivo, señor?"},
    "crear archivo": {"accion": "crear_archivo", "params": {}, "resp": "¿Cómo desea llamar al archivo, señor?"},
    "elimina archivo": {"accion": "eliminar_archivo", "params": {}, "resp": "¿Qué archivo desea eliminar, señor?"},
    "borrar archivo": {"accion": "eliminar_archivo", "params": {}, "resp": "¿Qué archivo desea eliminar, señor?"},
    "crea una carpeta": {"accion": "crear_carpeta", "params": {}, "resp": "¿Cómo desea llamar a la carpeta, señor?"},
    "crear carpeta": {"accion": "crear_carpeta", "params": {}, "resp": "¿Cómo desea llamar a la carpeta, señor?"},
    "abre mis documentos": {"accion": "abrir_carpeta", "params": {"carpeta": "documents"}, "resp": "Abriendo Documentos, señor."},
    "abre descargas": {"accion": "abrir_carpeta", "params": {"carpeta": "downloads"}, "resp": "Abriendo Descargas, señor."},
    "abre escritorio": {"accion": "abrir_carpeta", "params": {"carpeta": "desktop"}, "resp": "Abriendo Escritorio, señor."},
    
    # ==================== DESARROLLO ====================
    "inicializa git": {"accion": "inicializar_git", "params": {}, "resp": "Inicializando repositorio Git, señor."},
    "crea un proyecto": {"accion": "crear_proyecto", "params": {}, "resp": "¿Qué tipo de proyecto desea crear, señor?"},
    "crear proyecto": {"accion": "crear_proyecto", "params": {}, "resp": "¿Qué tipo de proyecto desea crear, señor?"},
    "ejecuta comando": {"accion": "ejecutar_comando", "params": {}, "resp": "¿Qué comando desea ejecutar, señor?"},
    
    # ==================== PRODUCTIVIDAD ====================
    "toma una nota": {"accion": "tomar_nota", "params": {}, "resp": "¿Qué desea anotar, señor?"},
    "tomar nota": {"accion": "tomar_nota", "params": {}, "resp": "¿Qué desea anotar, señor?"},
    "crear recordatorio": {"accion": "crear_recordatorio", "params": {}, "resp": "¿Qué desea recordar, señor?"},
    "recuérdame": {"accion": "crear_recordatorio", "params": {}, "resp": "¿Qué desea que le recuerde, señor?"},
    "inicia cronómetro": {"accion": "iniciar_cronometro", "params": {}, "resp": "Iniciando cronómetro, señor."},
    "iniciar cronómetro": {"accion": "iniciar_cronometro", "params": {}, "resp": "Iniciando cronómetro, señor."},
    
    # ==================== CONVERSACIÓN ====================
    "hola": {"accion": "saludo", "params": {}, "resp": "Hola. ¿En qué puedo ayudarte?"},
    "hola verónica": {"accion": "saludo", "params": {}, "resp": "Hola. A tus órdenes."},
    "hola veronica": {"accion": "saludo", "params": {}, "resp": "Hola. A tus órdenes."},
    "buenos días": {"accion": "saludo", "params": {}, "resp": "Buenos días. ¿Cómo puedo ayudarte?"},
    "buenas tardes": {"accion": "saludo", "params": {}, "resp": "Buenas tardes. ¿En qué te ayudo?"},
    "buenas noches": {"accion": "saludo", "params": {}, "resp": "Buenas noches. ¿Qué necesitas?"},
    "gracias": {"accion": "respuesta", "params": {}, "resp": "De nada."},
    "muchas gracias": {"accion": "respuesta", "params": {}, "resp": "Con gusto."},
    "gracias verónica": {"accion": "respuesta", "params": {}, "resp": "Para eso estoy."},
    "gracias veronica": {"accion": "respuesta", "params": {}, "resp": "Para eso estoy."},
    "adiós": {"accion": "despedida", "params": {}, "resp": "Hasta luego. Estaré aquí cuando me necesites."},
    "hasta luego": {"accion": "despedida", "params": {}, "resp": "Hasta pronto."},
    "chao": {"accion": "despedida", "params": {}, "resp": "Hasta luego."},
    "quién eres": {"accion": "identidad", "params": {}, "resp": "Soy Verónica, tu asistente personal. Estoy aquí para ayudarte."},
    "cómo te llamas": {"accion": "identidad", "params": {}, "resp": "Me llamo Verónica, tu asistente virtual."},
    "qué eres": {"accion": "identidad", "params": {}, "resp": "Soy una asistente virtual diseñada para ayudarte."},
    "qué puedes hacer": {"accion": "capacidades", "params": {}, "resp": "Puedo abrir y cerrar aplicaciones, controlar el volumen, navegar en internet, decirte la hora, subir o bajar el volumen, apagar o reiniciar el equipo, y mucho más."},
    "qué sabes hacer": {"accion": "capacidades", "params": {}, "resp": "Puedo abrir aplicaciones como Chrome, Spotify, o cualquier programa. Controlar el volumen, silenciar, decirte la hora y fecha, buscar en Google, abrir YouTube, apagar o reiniciar la computadora, y más."},
    "ayuda": {"accion": "ayuda", "params": {}, "resp": "Puedes pedirme que abra aplicaciones, controle el volumen, busque en internet, o te diga la hora. ¿Qué necesitas?"},
    "cómo estás": {"accion": "estado", "params": {}, "resp": "Funcionando perfectamente. Gracias por preguntar."},
    "todo bien": {"accion": "respuesta", "params": {}, "resp": "Me alegra escucharlo."},
    "bien hecho": {"accion": "respuesta", "params": {}, "resp": "Gracias."},
    "muy bien": {"accion": "respuesta", "params": {}, "resp": "Gracias."},
    "perfecto": {"accion": "respuesta", "params": {}, "resp": "Me alegra."},
    "ok": {"accion": "respuesta", "params": {}, "resp": "Entendido."},
    "vale": {"accion": "respuesta", "params": {}, "resp": "Entendido."},
    "de acuerdo": {"accion": "respuesta", "params": {}, "resp": "Muy bien."},
    "sí": {"accion": "confirmacion", "params": {}, "resp": "Entendido."},
    "no": {"accion": "negacion", "params": {}, "resp": "De acuerdo. Cancelando."},
    "cancela": {"accion": "cancelar", "params": {}, "resp": "Operación cancelada."},
    "cancelar": {"accion": "cancelar", "params": {}, "resp": "Cancelado."},
    "olvídalo": {"accion": "cancelar", "params": {}, "resp": "Olvidado."},
    "nada": {"accion": "cancelar", "params": {}, "resp": "Entendido. Estaré aquí cuando me necesites."},
    
    # ==================== FRASES DE ACCIÓN ====================
    "haz esto": {"accion": "esperar_comando", "params": {}, "resp": "¿Qué deseas que haga?"},
    "hazlo": {"accion": "esperar_comando", "params": {}, "resp": "¿Qué necesitas?"},
    "necesito que": {"accion": "esperar_comando", "params": {}, "resp": "Dime."},
    "podrías": {"accion": "esperar_comando", "params": {}, "resp": "¿Qué necesitas?"},
    "puedes": {"accion": "esperar_comando", "params": {}, "resp": "Sí. ¿Qué deseas?"},
    "quiero que": {"accion": "esperar_comando", "params": {}, "resp": "Entendido. ¿Qué necesitas?"},
    "ejecuta": {"accion": "esperar_comando", "params": {}, "resp": "¿Qué ejecuto?"},
}

class JarvisIA:
    """Intérprete de comandos local en español"""
    
    def __init__(self):
        log_event("JarvisIA inicializado", level="info")
    
    def _normalizar(self, texto):
        """Normaliza texto para comparación"""
        texto = texto.lower().strip()
        # Eliminar tildes
        reemplazos = {'á': 'a', 'é': 'e', 'í': 'i', 'ó': 'o', 'ú': 'u', 'ñ': 'n'}
        for k, v in reemplazos.items():
            texto = texto.replace(k, v)
        # Eliminar caracteres especiales
        texto = re.sub(r'[^\w\s]', '', texto)
        return texto
    
    def _buscar_comando(self, texto):
        """Busca el comando más similar"""
        texto_norm = self._normalizar(texto)
        
        # Búsqueda exacta
        for cmd, data in COMANDOS.items():
            if self._normalizar(cmd) == texto_norm:
                return data.copy()
        
        # Búsqueda por contenido
        mejor = None
        mejor_score = 0
        
        for cmd, data in COMANDOS.items():
            cmd_norm = self._normalizar(cmd)
            
            # Si el comando está en el texto
            if cmd_norm in texto_norm:
                score = len(cmd_norm) * 2
                if score > mejor_score:
                    mejor_score = score
                    mejor = data.copy()
            
            # Si las palabras coinciden
            palabras_cmd = set(cmd_norm.split())
            palabras_texto = set(texto_norm.split())
            coincidencias = palabras_cmd & palabras_texto
            
            if len(coincidencias) >= len(palabras_cmd) * 0.6:
                score = len(coincidencias)
                if score > mejor_score:
                    mejor_score = score
                    mejor = data.copy()
        
        return mejor
    
    def _extraer_app(self, texto):
        """Extrae nombre de aplicación del texto"""
        texto_lower = texto.lower()
        
        patrones = [
            r'(?:abre|abrir|ejecuta|inicia|pon)\s+(?:la\s+)?(?:aplicacion\s+)?(.+)',
            r'(?:cierra|cerrar|termina|mata)\s+(?:la\s+)?(?:aplicacion\s+)?(.+)',
        ]
        
        for patron in patrones:
            match = re.search(patron, texto_lower)
            if match:
                return match.group(1).strip()
        return None
    
    def interpretar(self, texto):
        """Interpreta un comando y devuelve JSON"""
        log_event(f"Interpretando: '{texto}'", level="info")
        
        if not texto:
            return json.dumps({
                "accion": "no_entendido",
                "respuesta": "No he escuchado nada."
            })
        
        texto_lower = texto.lower()
        
        # PRIMERO: Detectar preguntas para buscar en internet
        inicios_pregunta = [
            'que es', 'qué es', 'que son', 'qué son',
            'quien es', 'quién es', 'quien fue', 'quién fue', 'quien era', 'quién era',
            'cuando', 'cuándo', 'cuando fue', 'cuándo fue', 'cuando es', 'cuándo es',
            'donde', 'dónde', 'donde esta', 'dónde está', 'donde queda', 'dónde queda',
            'como funciona', 'cómo funciona', 'como se hace', 'cómo se hace',
            'por que', 'por qué', 'porque es', 'porque se',
            'cual es', 'cuál es', 'cuales son', 'cuáles son',
            'cuanto mide', 'cuánto mide', 'cuanto pesa', 'cuánto pesa', 'cuantos hay', 'cuántos hay',
            'explica', 'explicame', 'explícame', 'define', 'defineme',
            'dime que es', 'dime qué es', 'dime quien', 'dime quién',
            'busca', 'investiga', 'averigua',
            'sabes que es', 'sabes qué es', 'conoces'
        ]
        
        es_pregunta = False
        for inicio in inicios_pregunta:
            if texto_lower.startswith(inicio):
                es_pregunta = True
                break
        
        if es_pregunta:
            log_event(f"Pregunta detectada: '{texto}'", level="info")
            return json.dumps({
                "accion": "buscar_respuesta",
                "parametros": {"pregunta": texto},
                "respuesta": ""
            })
        
        # SEGUNDO: Buscar comando conocido
        comando = self._buscar_comando(texto)
        
        if comando:
            resultado = {
                "accion": comando["accion"],
                "parametros": comando.get("params", {}),
                "respuesta": comando.get("resp", "Entendido, señor."),
                "confirmacion": comando.get("confirmar", False)
            }
            
            # Procesar hora/fecha
            if comando["accion"] == "decir_hora":
                ahora = datetime.datetime.now()
                resultado["respuesta"] = f"Son las {ahora.strftime('%H:%M')}, señor."
            elif comando["accion"] == "decir_fecha":
                ahora = datetime.datetime.now()
                dias = ['lunes', 'martes', 'miércoles', 'jueves', 'viernes', 'sábado', 'domingo']
                meses = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 
                        'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre']
                dia_semana = dias[ahora.weekday()]
                mes = meses[ahora.month - 1]
                resultado["respuesta"] = f"Hoy es {dia_semana}, {ahora.day} de {mes} de {ahora.year}, señor."
            
            log_event(f"Comando encontrado: {resultado}", level="info")
            return json.dumps(resultado)
        
        # Intentar extraer aplicación
        app = self._extraer_app(texto)
        if app:
            texto_lower = texto.lower()
            if any(w in texto_lower for w in ['abre', 'abrir', 'ejecuta', 'inicia', 'pon']):
                return json.dumps({
                    "accion": "abrir_aplicacion",
                    "parametros": {"app": app},
                    "respuesta": f"Abriendo {app}."
                })
            elif any(w in texto_lower for w in ['cierra', 'cerrar', 'termina']):
                return json.dumps({
                    "accion": "cerrar_aplicacion",
                    "parametros": {"proceso": app},
                    "respuesta": f"Cerrando {app}."
                })
        
        # No entendido
        log_event(f"Comando no reconocido: '{texto}'", level="warning")
        return json.dumps({
            "accion": "no_entendido",
            "respuesta": "No he entendido. ¿Puedes repetirlo?"
        })


if __name__ == "__main__":
    ia = JarvisIA()
    tests = [
        "abre spotify",
        "cierra chrome",
        "qué hora es",
        "sube el volumen",
        "hola",
        "apaga el equipo",
        "abre youtube"
    ]
    for t in tests:
        print(f"\n'{t}' -> {ia.interpretar(t)}")

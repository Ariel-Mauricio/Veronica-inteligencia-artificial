import time
from jarvis_core.logger import log_event

class Productivity:
    @staticmethod
    def take_note(text, file_path):
        with open(file_path, 'a') as f:
            f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} - {text}\n")
        log_event(f"Nota guardada: {text}")

    @staticmethod
    def set_reminder(text, when):
        # Placeholder: Integrar con sistema de notificaciones o calendar
        log_event(f"Recordatorio programado: {text} para {when}")
        return True

    @staticmethod
    def start_timer(seconds):
        log_event(f"Cronómetro iniciado: {seconds} segundos")
        time.sleep(seconds)
        log_event(f"Cronómetro finalizado")
        return True

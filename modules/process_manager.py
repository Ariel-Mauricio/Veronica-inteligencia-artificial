import psutil
from jarvis_core.logger import log_event

class ProcessManager:
    @staticmethod
    def list_processes():
        procesos = []
        for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_info']):
            try:
                info = proc.info
                procesos.append(info)
            except Exception:
                continue
        log_event(f"Procesos listados: {len(procesos)}")
        return procesos

    @staticmethod
    def kill_process(pid):
        try:
            proc = psutil.Process(pid)
            proc.terminate()
            log_event(f"Proceso terminado: {pid}")
            return True
        except Exception as e:
            log_event(f"Error terminando proceso {pid}: {e}", level="error")
            return False

    @staticmethod
    def get_resource_usage():
        cpu = psutil.cpu_percent(interval=1)
        ram = psutil.virtual_memory().percent
        log_event(f"Uso CPU: {cpu}%, RAM: {ram}%")
        return {"cpu": cpu, "ram": ram}

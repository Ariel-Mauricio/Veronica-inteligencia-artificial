import subprocess
from jarvis_core.logger import log_event

class DevManager:
    @staticmethod
    def run_command(cmd, cwd=None):
        try:
            result = subprocess.run(cmd, shell=True, cwd=cwd, capture_output=True, text=True)
            log_event(f"Comando ejecutado: {cmd} | Salida: {result.stdout}")
            return result.stdout
        except Exception as e:
            log_event(f"Error ejecutando comando: {cmd} | {e}", level="error")
            return None

    @staticmethod
    def init_git_repo(path):
        return DevManager.run_command("git init", cwd=path)

    @staticmethod
    def create_project(framework, path):
        if framework == "laravel":
            return DevManager.run_command("composer create-project laravel/laravel .", cwd=path)
        elif framework == "vue":
            return DevManager.run_command("npm create vue@latest .", cwd=path)
        elif framework == "react":
            return DevManager.run_command("npx create-react-app .", cwd=path)
        elif framework == "node":
            return DevManager.run_command("npm init -y", cwd=path)
        else:
            return None

import os
import shutil
from jarvis_core.logger import log_event

class FileManager:
    @staticmethod
    def create_file(path):
        with open(path, 'w') as f:
            f.write("")
        log_event(f"Archivo creado: {path}")

    @staticmethod
    def delete_file(path):
        os.remove(path)
        log_event(f"Archivo eliminado: {path}")

    @staticmethod
    def move_file(src, dst):
        shutil.move(src, dst)
        log_event(f"Archivo movido: {src} -> {dst}")

    @staticmethod
    def copy_file(src, dst):
        shutil.copy2(src, dst)
        log_event(f"Archivo copiado: {src} -> {dst}")

    @staticmethod
    def rename_file(src, dst):
        os.rename(src, dst)
        log_event(f"Archivo renombrado: {src} -> {dst}")

    @staticmethod
    def create_folder(path):
        os.makedirs(path, exist_ok=True)
        log_event(f"Carpeta creada: {path}")

    @staticmethod
    def delete_folder(path):
        shutil.rmtree(path)
        log_event(f"Carpeta eliminada: {path}")

    @staticmethod
    def list_files(path, ext=None):
        files = [f for f in os.listdir(path) if os.path.isfile(os.path.join(path, f))]
        if ext:
            files = [f for f in files if f.endswith(ext)]
        log_event(f"Archivos listados en {path}: {files}")
        return files

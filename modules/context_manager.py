import json
import os
from jarvis_core.logger import log_event

class ContextManager:
    def __init__(self, file_path='context.json'):
        self.file_path = file_path
        self.context = self.load_context()

    def load_context(self):
        if os.path.exists(self.file_path):
            with open(self.file_path, 'r') as f:
                return json.load(f)
        return {}

    def save_context(self):
        with open(self.file_path, 'w') as f:
            json.dump(self.context, f)
        log_event("Contexto guardado")

    def set(self, key, value):
        self.context[key] = value
        self.save_context()

    def get(self, key, default=None):
        return self.context.get(key, default)

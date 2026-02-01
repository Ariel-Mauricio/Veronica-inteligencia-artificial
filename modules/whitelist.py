import json
from jarvis_core.logger import log_event

class Whitelist:
    def __init__(self, file_path='whitelist.json'):
        self.file_path = file_path
        self.actions = self.load_whitelist()

    def load_whitelist(self):
        try:
            with open(self.file_path, 'r') as f:
                return json.load(f)
        except Exception:
            return []

    def is_allowed(self, action):
        allowed = action in self.actions
        log_event(f"Acción '{action}' {'permitida' if allowed else 'denegada'} por whitelist")
        return allowed

    def add_action(self, action):
        if action not in self.actions:
            self.actions.append(action)
            self.save()

    def save(self):
        with open(self.file_path, 'w') as f:
            json.dump(self.actions, f)
        log_event("Whitelist actualizada")

import pyautogui
import time
from jarvis_core.logger import log_event

class Automation:
    @staticmethod
    def create_macro(actions):
        for action in actions:
            if action['type'] == 'click':
                pyautogui.click(action['x'], action['y'])
            elif action['type'] == 'write':
                pyautogui.write(action['text'])
            elif action['type'] == 'wait':
                time.sleep(action['seconds'])
        log_event(f"Macro ejecutada: {actions}")

    @staticmethod
    def repeat_task(func, times, *args, **kwargs):
        for _ in range(times):
            func(*args, **kwargs)
        log_event(f"Tarea repetida {times} veces: {func.__name__}")

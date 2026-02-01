import logging
import os
from datetime import datetime

LOG_DIR = os.path.join(os.path.dirname(__file__), '../logs')
if not os.path.exists(LOG_DIR):
    os.makedirs(LOG_DIR)

logging.basicConfig(
    filename=os.path.join(LOG_DIR, f'jarvis_{datetime.now().strftime("%Y%m%d")}.log'),
    level=logging.INFO,
    format='%(asctime)s %(levelname)s %(message)s'
)

def log_event(event, level="info"):
    if level == "info":
        logging.info(event)
    elif level == "warning":
        logging.warning(event)
    elif level == "error":
        logging.error(event)

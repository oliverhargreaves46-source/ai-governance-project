import logging
from datetime import datetime

logging.basicConfig(
    filename='ai_audit.log', 
    level=logging.INFO, 
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def log_event(event_type: str, details: str):
    timestamp = datetime.now().isoformat()
    log_message = f"EVENT: {event_type} | DETAILS: {details}"
    logging.info(log_message)
    print(f"[{timestamp}] {log_message}")
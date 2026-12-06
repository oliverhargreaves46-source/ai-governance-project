import re

def mask_pii(text: str) -> str:
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    text = re.sub(email_pattern, '[EMAIL]', text)
    phone_pattern = r'\+?\d{10,15}'
    text = re.sub(phone_pattern, '[PHONE]', text)
    return text
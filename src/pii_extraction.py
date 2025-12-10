import re

def extract_pii(text):

    # phone detection
    phone_pattern = r'(\+?\d[\d\s\-]{8,}\d)'
    phones = re.findall(phone_pattern, text)

    # Possible name  (first + last)
    name_pattern = r'\b([A-Z][a-z]+ [A-Z][a-z]+)\b'
    names = re.findall(name_pattern, text)

    # Numeric IDs
    id_pattern = r'\b(\d{5,10})\b'
    ids = re.findall(id_pattern, text)

    return {
        "names": list(set(names)),
        "phones": list(set(phones)),
        "ids": list(set(ids))
    }

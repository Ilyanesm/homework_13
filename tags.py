def normalize_tag(text):
    tag = text.strip()
    if not tag:
        raise ValueError("Тег не может быть пустым")
    return tag.lower()

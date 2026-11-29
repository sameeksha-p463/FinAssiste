import re


def detect_language(text):

    if not text:
        return "english"

    # Kannada Unicode range
    if re.search(r"[\u0C80-\u0CFF]", text):
        return "kannada"

    # Hindi/Devanagari
    if re.search(r"[\u0900-\u097F]", text):
        return "hindi"

    # Tamil Unicode range
    if re.search(r"[\u0B80-\u0BFF]", text):
        return "tamil"

    # Malayalam
    if re.search(r"[\u0D00-\u0D7F]", text):
        return "malayalam"

    # Telugu
    if re.search(r"[\u0C00-\u0C7F]", text):
        return "telugu"

    return "english"


def get_language_name(language):

    names = {
        "english": "English",
        "hindi": "Hindi",
        "kannada": "Kannada",
        "tamil": "Tamil",
        "malayalam": "Malayalam",
        "telugu": "Telugu",
    }

    return names.get(language, "English")
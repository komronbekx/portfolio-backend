SUPPORTED_LANGS = ("uz", "en")


def get_lang(request) -> str:
    lang = request.query_params.get("lang", "uz").lower()
    return lang if lang in SUPPORTED_LANGS else "uz"

import re

VOCAL_RE = re.compile(r'[aeiouáéíóúü]', re.IGNORECASE)

def normalizar_texto(texto: str) -> str:
    texto = texto.lower().strip()

    # 010 → 10
    def reemplazo(match):
        return str(int(match.group(0)))

    texto = re.sub(r'\b0+\d+\b', reemplazo, texto)

    # Eliminar símbolos
    texto = re.sub(r'[^\w\s-]', ' ', texto)

    # Eliminar espacios
    texto = texto.replace(" ", "")

    # Eliminar vocales
    texto = VOCAL_RE.sub('', texto)

    return texto

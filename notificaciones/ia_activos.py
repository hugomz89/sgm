#from sentence_transformers import SentenceTransformer, util
from activos.models import Activo
#import torch

import re


def quitar_guiones(texto: str) -> str:
    return texto.replace("-", " ")


def normalizar_codigo(texto):
    texto = texto.upper()
    texto = texto.replace("-", "")
    texto = re.sub(r"\b0+(\d+)\b", r"\1", texto)
    return texto

from rapidfuzz import fuzz

def detectar_activo_por_codigo_fuzzy(mensaje, threshold=85):
    msg_norm = normalizar_codigo(mensaje)

    mejor = None
    mejor_score = 0

    for activo in Activo.objects.all():
        cod_norm = normalizar_codigo(activo.codigo)

        score = fuzz.partial_ratio(cod_norm, msg_norm)

        if score > mejor_score:
            mejor = activo
            mejor_score = score

    if mejor_score >= threshold:
        return mejor, mejor_score

    return None, mejor_score



def detectar_activo_por_codigo(mensaje):
    msg_norm = normalizar_codigo(mensaje)

    for activo in Activo.objects.all():
        codigo_norm = normalizar_codigo(activo.codigo)
        if codigo_norm in msg_norm:
            return activo

    return None



"""

# Cargar modelo UNA sola vez
model = SentenceTransformer("all-MiniLM-L6-v2")

"""

# Cache en memoria (clave: activo_id)
_activos_cache = None
_embeddings_cache = None


def cargar_activos():
    global _activos_cache, _embeddings_cache

    if _activos_cache is None:
        activos = list(Activo.objects.all())

        textos = [
            quitar_guiones(a.texto_embedding())
            for a in activos
        ]

        _activos_cache = activos
        _embeddings_cache = model.encode(
            textos,
            convert_to_tensor=True,
            normalize_embeddings=True
        )


def detectar_activo(mensaje, umbral=0.55, top_k=3):

    # 1️⃣ Match fuzzy por código
    activo, score_codigo = detectar_activo_por_codigo_fuzzy(mensaje)
    if activo:
        """
        return activo, 1.0
        """
        return activo
    else:
        return None

    """

    # 2️⃣ IA semántica
    cargar_activos()

    emb_mensaje = model.encode(
        mensaje,
        convert_to_tensor=True,
        normalize_embeddings=True
    )

    scores = util.cos_sim(emb_mensaje, _embeddings_cache)[0]
    top_scores, top_indices = torch.topk(scores, k=top_k)

    mejor_score = top_scores[0].item()
    segundo_score = top_scores[1].item() if top_k > 1 else 0

    if mejor_score >= umbral and mejor_score > segundo_score + 0.08:
        return _activos_cache[top_indices[0].item()], mejor_score

    return None, mejor_score
    """
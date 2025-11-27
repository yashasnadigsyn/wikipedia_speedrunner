import ollama
import numpy as np
from model2vec import StaticModel
from typing import Literal

_MODEL_TYPE = "dynamic"
_STATIC_MODEL = None

def configure_model(model_type: Literal["static", "dynamic"]):
    global _MODEL_TYPE, _STATIC_MODEL
    _MODEL_TYPE = model_type
    if _MODEL_TYPE == "static" and _STATIC_MODEL is None:
        print("Loading StaticModel (minishlab/potion-base-32M)...")
        _STATIC_MODEL = StaticModel.from_pretrained("minishlab/potion-base-32M")


def sanitize_text(text: str) -> str:
    text = text.replace("_", " ")
    return text.strip().lower()

def get_similarity_scores(target_embedding: list[float], candidate_embeddings: list[list[float]]) -> list[float]:
    if not candidate_embeddings:
        return []
        
    target = np.array(target_embedding)
    candidates = np.array(candidate_embeddings)
    
    target_norm = np.linalg.norm(target)
    if target_norm == 0:
        return [0.0] * len(candidate_embeddings)
        
    candidates_norm = np.linalg.norm(candidates, axis=1)
    candidates_norm[candidates_norm == 0] = 1
    
    scores = (candidates @ target) / (candidates_norm * target_norm)
    
    return scores.tolist()

def get_embeddings(texts: list[str]) -> list[list[float]]:
    cleaned_texts = [sanitize_text(t) for t in texts]
    
    if _MODEL_TYPE == "dynamic":
        response = ollama.embed(model='bge-m3:latest', input=cleaned_texts)
        return response['embeddings']
    elif _MODEL_TYPE == "static":
        if _STATIC_MODEL is None:
            raise RuntimeError("Static model not initialized. Call configure_model('static') first.")
        
        embeddings = _STATIC_MODEL.encode(cleaned_texts)
        if isinstance(embeddings, np.ndarray):
            return embeddings.tolist()
        return embeddings
    else:
        raise ValueError(f"Unknown model type: {_MODEL_TYPE}")

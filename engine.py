import re
import numpy as np
from functools import lru_cache

@lru_cache(maxsize=1)
def model():
    from sentence_transformers import SentenceTransformer
    return SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')

def negated(text):
    return bool(re.search(r"\b(not|never|no|cannot|without)\b|n't", text.lower()))

def match(left, right, threshold=.65, encoder=None):
    if not left or not right: raise ValueError('Both datasets must contain items')
    encode = encoder or (lambda x: model().encode(x, normalize_embeddings=True))
    a,b = np.asarray(encode(left)),np.asarray(encode(right))
    scores = a @ b.T / np.maximum(np.linalg.norm(a,axis=1)[:,None]*np.linalg.norm(b,axis=1)[None,:],1e-12)
    return [dict(source=x,target=y,score=float(scores[i,j]),status='Review polarity' if negated(x)!=negated(y) else 'Candidate match' if scores[i,j]>=threshold else 'Below threshold') for i,x in enumerate(left) for j,y in enumerate(right)]

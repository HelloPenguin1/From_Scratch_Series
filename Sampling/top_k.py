
import numpy as np

def top_k(logits, k):
    
    #get the shape of 1d array of probabs
    v = logits.shape[0]
    
    #if k > shape, return the copy no need to slice 
    if k >= v:
        return logits.copy()
    
    
    top_k = np.argsort(-logits, kind='mergesort')[:k]
    filtered = np.full_like(logits, fill_value=-np.inf, dtype=float)
    filtered[top_k] = logits[top_k]
    
    return filtered




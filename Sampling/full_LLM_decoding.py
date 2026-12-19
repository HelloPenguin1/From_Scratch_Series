import numpy as np
import random

def softmax(logits):
    pass


def top_k_filter(logits, k):
    if k > logits.shape[0]:
        return logits
    
    order = np.argsort(-logits, kind='stable')
    top_k = order[:k]
    
    out = np.full(logits.shape, -np.inf)
    out[top_k] = logits[top_k]
    
    return out


def top_p_filter(logits, p):
    probab = softmax(logits)
    order = np.argsort(-probab, kind='stable')
    cum = np.cumsum(probab[order])
    
    cutoff = len(order)
    for i in range(len(order)):
        if cum[i] >= p:
            cutoff = i+1
            break
    keep = order[:cutoff]
    out = np.full(logits.shape, -np.inf)
    out[keep] = logits[keep]
    return out 



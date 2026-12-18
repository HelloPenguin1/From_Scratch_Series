import numpy as np

def softmax(logits):
    pass
    

def top_p(logits, p):
    probs = softmax(logits)
    order = np.argsort(-probs, kind='stable')
    cums = np.cumsum(probs[order])
    
    cutoff = len(order)
    for i in range(len(order)):
        if cums[i]>=p:
            cutoff = i + 1
            break
    
    keep = order[:cutoff]
    out = np.full(logits.shape, -np.inf)
    out[keep] = logits[keep]
    return out
    
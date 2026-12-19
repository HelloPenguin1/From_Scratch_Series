import numpy as np
rng = np.random.default_rng(seed=42)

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


def sampling_probab(logits, temperature=1.0, top_k=None, top_p=None):
    ''''
    Computes the final token probab distributio after appling temp, top-k, top-p
    '''
    scaled = np.asarray(logits, dtype=float) / temperature
    if top_k:
        scaled = top_k_filter(scaled, top_k)
    if top_p:
        scaled = top_p_filter(scaled, top_p)
    return softmax(scaled)


def sample(logits, temperature=1.0, top_k=None, top_p=None):
    '''
    Sample draws one actual token ID from the distribution using invere CDF mapping
    
    '''
    probabs = sampling_probab(logits, temperature, top_k, top_p)
    u = rng.random()
    cum = np.cumsum(probabs)
    for i in range(len(cum)):
        if u < cum[i]:
            return i
    return int(np.nonzero(probabs)[0][-1])

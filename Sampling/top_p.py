import numpy as np

def softmax(logits):
    pass
    

def top_p_filter(logits, p):
    # Probabilities for each token in the original vocabulary order (sums to 1.0)
    probs = softmax(logits)

    # Indices that would sort `probs` from highest to lowest;
    # kind="stable" breaks ties 
    order = np.argsort(-probs, kind="stable")

    # Running cumulative sum of the sorted probabilities (goes from highest prob up to ~1.0)
    cum = np.cumsum(probs[order])

    # Number of top tokens to keep; defaults to all tokens if the loop never hits >= p
    cutoff = len(order)

    # Loop index stepping through positions in the sorted arrays (0, 1, 2, ...)
    for i in range(len(order)):
        if cum[i] >= p:
            # +1 because `i` is 0-based and slicing `[:cutoff]` is exclusive of the end
            cutoff = i + 1
            break

    # Original vocabulary indices of the smallest set of top tokens whose mass >= p
    keep = order[:cutoff]

    # Output array matching `logits` shape, initialized to -inf (masked out) everywhere
    out = np.full(logits.shape, -np.inf)

    # Copy back the original logits only for the kept token indices
    out[keep] = logits[keep]

    return out
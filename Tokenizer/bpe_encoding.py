from collections import Counter

def count_pairs(symbols):
    pairs = []
    for i in range(len(symbols)-1):
        pairs.append((symbols[i], symbols[i+1]))
        
    return Counter(pairs)

def bpe_train(word, merges = 2):
    ''''
    The heiarchy is as follows:
    
    for merge:
        count pairs
        select top pair
        
        while traversing symbols:
            merge or preserve symbols
        update symbols
    return symbols
    
    '''
    symbols = list(word)
    for _ in range(merges):
        count = count_pairs(symbols)
        if not count:
            break
        
        top = count.most_common(1)[0][0]
        new = []
        i = 0
        while i < len(symbols):
            if (i< len(symbols)-1 and (symbols[i:i+2]==list(symbols))):
                new.append(''.join(top))
                i+=2
            else:
                new.append(symbols[i])
                i+=1
        symbols=new
    return symbols
  


if __name__=='__main__':
    word = 'bananashakalakabingbongboom'
    print(bpe_train(word))
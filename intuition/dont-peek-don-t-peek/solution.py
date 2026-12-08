import numpy as np

def listen(query, keys, position):
    # query: what the word at `position` is looking for
    # keys: one row per word of the sentence, what each word is
    # position: which word is reading (0 = the first word)
    # return one share per word, future words included
    scores = np.dot(query,np.asarray(keys).T).astype(float)
    scores[position+1:] = -np.inf
    scores_normalized = scores - scores.max()
    
    softmax_score = np.exp(scores_normalized)
    return softmax_score / np.sum(softmax_score)


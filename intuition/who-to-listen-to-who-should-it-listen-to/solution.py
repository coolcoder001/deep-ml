import numpy as np

def listen(query, keys):
    # query: what "it" is looking for, [animal, place]
    # keys: one row per word, what each word is, [animal, place]
    # return one share per word: how much "it" listens to it
    scores = np.dot(query,np.asarray(keys).T)
    scores_shifted = scores -scores.max()
    exp_score = np.exp(scores_shifted)
    return exp_score/np.sum(exp_score)

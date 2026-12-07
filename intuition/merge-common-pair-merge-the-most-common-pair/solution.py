def merge_once(tokens):
    # tokens: a list of symbols, like ["h", "u", "g", "_", "p", "u", "g"]
    # glue ONE kind of neighbour pair into a new symbol, everywhere it fits
    # return the new list of symbols
    seen = set()
    best_count = 0
    best_pair = None

    for j in range(len(tokens) - 1):
        pair = (tokens[j], tokens[j + 1])
        if pair in seen:
            continue

        seen.add(pair)
        i = 0
        count = 0

        while i + 1 < len(tokens):
            if (tokens[i], tokens[i + 1]) == pair:
                count += 1
                i += 2
            else:
                i += 1

        if count > best_count:
            best_count = count
            best_pair = pair
    result = []
    i=0
    while i+1<len(tokens):
        if (tokens[i],tokens[i+1])==best_pair:
            result.append(tokens[i]+tokens[i+1])
            i+=2
        else:
            result.append(tokens[i])
            i+=1
    if i<len(tokens):
        result.append(tokens[i])
    return result
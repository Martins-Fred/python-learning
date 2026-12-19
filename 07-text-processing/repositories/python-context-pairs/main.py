def context_pairs(sequence, window):
    """Create target-context pairs using a context window."""
    pairs = []

    for i in range(len(sequence)):
        for j in range(i - window, i + window + 1):
            if i != j and 0 <= j < len(sequence):
                pairs.append((sequence[i], sequence[j]))

    return pairs


# Test my function
print(context_pairs(["a", "b", "c"], 1))
print(context_pairs(["a", "b", "c"], 2))
print(context_pairs(["a"], 2))
def cooccurrence_counts(pairs):
    """How many times each pair appears.

    Input: pairs, a list of tuples.
    Output: a dictionary mapping each pair to its count.
    """
    counts = {}

    for pair in pairs:
        counts[pair] = counts.get(pair, 0) + 1

    return counts


# Test my function
print(cooccurrence_counts([("a", "b"), ("b", "a"), ("a", "b")])) # Expected output: {("a", "b"): 2, ("b", "a"): 1}
print(cooccurrence_counts([])) # Expected output: {}
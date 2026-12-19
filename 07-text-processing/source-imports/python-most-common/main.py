
def most_common(counts, n):
    """The n entries with the largest values.

    Input:   counts, a dictionary whose values are numbers; n, an integer >= 0.
    Output:  a list of (key, value) tuples, largest value first. Entries with
             equal values are ordered by key, smallest key first ("smallest"
             as Python compares them: alphabetical for strings). If n is
             larger than the number of entries, every entry is returned.
             counts itself is not changed.

        most_common({"a": 2, "b": 5, "c": 2}, 2)
            -> [("b", 5), ("a", 2)]
        most_common({"a": 2, "b": 5, "c": 2}, 9)
            -> [("b", 5), ("a", 2), ("c", 2)]
        most_common({}, 3)
            -> []
    """
    result = []
    items = list(counts.items())

    while len(result) < n and len(items) > 0:
        best = items[0]
        for item in items:
            if item[1] > best[1] or (item[1] == best[1] and item[0] < best[0]):
                best = item
        result.append(best)
        items.remove(best)

    return result


# Test my function
print(most_common({"a": 2, "b": 5, "c": 2}, 2)) # Expected output: [("b", 5), ("a", 2)]
print(most_common({"a": 2, "b": 5, "c": 2}, 9)) # Expected output: [("b", 5), ("a", 2), ("c", 2)]
print(most_common({}, 3)) # Expected output: [] 
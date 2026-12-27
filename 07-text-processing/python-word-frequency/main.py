def count_words(tokens):
    """Count how many times each word appears."""

    counts = {}

    for word in tokens:
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1

    return counts


# Test our function
words = ["cat", "dog", "cat", "bird", "dog", "cat"]

result = count_words(words)

print(result)
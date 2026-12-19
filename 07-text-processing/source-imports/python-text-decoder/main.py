def decode(ids, vocabulary):
    """Replace each number by its word. The exact reverse of encode."""

    words = [word for number in ids for word in vocabulary if vocabulary[word] == number]
    return words


# Test my function
print(decode([0, 1, 0], {"the": 0, "cat": 1})) # ['the', 'cat', 'the']
print(decode([], {"the": 0})) # []

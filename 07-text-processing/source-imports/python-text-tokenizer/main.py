PUNCTUATION = ".,;:!?'\"()-"

def tokenize(text):
    """Split text into lowercase words."""
    text = text.lower()

    for mark in PUNCTUATION:
        text = text.replace(mark, " ")

    tokens = text.split()
    return tokens


    return tokens


print(tokenize("Hello, world! Hello."))
print(tokenize("a daisy-chain"))
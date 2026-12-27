import lab4


def load_corpus(paths): 
    """Read several text files and join them into one string.

    Input:   paths, a list of file paths (strings). May be empty.
    Output:  one string: the contents of the files, in the order given,
             separated by a single newline character. No file -> "".

    Uses: lab4.read_text
    """
    text = [lab4.read_text(p) for p in paths] # List comprehension to read text from each file path in paths
    return "\n".join(text) # Join the text from all files with a newline character

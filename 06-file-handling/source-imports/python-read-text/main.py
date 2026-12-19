
def read_text(path):
    """The whole file as one string.

    Input:   path, a string: where the file is, relative to the folder you
             run Python from. The file is UTF-8 text.
    Output:  one string holding everything in the file, in order, nothing
             removed: newlines included, spaces included. Windows line
             endings come back as "\n", which is what Python's text mode
             does. An empty file gives "".

        a file holding cat<newline>dog<newline> -> "cat\ndog\n"
    """
    with open(path, encoding="utf-8") as f:
        text = f.read()  # Read all the text into the variable
    return text


# Test my function
print(repr(read_text("sample.txt"))) # 'cat\ndog\n'

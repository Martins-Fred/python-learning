
def read_lines(path):
    """The file as a list of lines.

    Input:   path, as above.
    Output:  a list of strings, one per line, in order. Each line has its
             line ending removed ("\n" or "\r\n") and nothing else changed:
             spaces and tabs inside or at the ends of a line are kept. A blank
             line is an empty string. A last line with no line ending is still
             a line. An empty file gives [].

        a file holding cat<newline><newline>dog -> ["cat", "", "dog"]
    """
    with open(path, encoding="utf-8") as f:
        text = f.read()

    lines = text.splitlines()  # Split the text into a list of lines
    return lines


# Test my function
print(read_lines("sample.txt")) # ['cat', '', 'dog']

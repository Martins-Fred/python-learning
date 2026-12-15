
def write_lines(path, lines):
    """Write a list of strings to a file, one per line.

    Input:   path, as above; lines, a list of strings.
    Output:  nothing (None). After the call the file holds every string in
             lines, in order, each followed by "\n", and nothing else.
             Any content the file had before is gone.
             An empty list gives an empty file. The file is UTF-8.

        write_lines(p, ["a", "b"]) then read_text(p) -> "a\nb\n"
    """
    with open(path, "w", encoding="utf-8") as f:
        for line in lines:
            f.write(line + "\n")  # Write the string followed by a newline

    return None


# Test 1: Write two lines
write_lines("output.txt", ["cat", "dog"]) # Write a list of strings to the file

with open("output.txt", encoding="utf-8") as f: # Read the contents of the file 
    print(repr(f.read())) # Print the contents as a string 


# Test 2: Replace the previous contents
write_lines("output.txt", ["fish"]) # Write a new list to the file

with open("output.txt", encoding="utf-8") as f: # Read the contents of the file
    print(repr(f.read())) # Print the contents as a string


# Test 3: Write an empty list
write_lines("empty.txt", []) # Write an empty list to the file

with open("empty.txt", encoding="utf-8") as f: # Read the contents of the file
    print(repr(f.read())) # Print the contents as a string

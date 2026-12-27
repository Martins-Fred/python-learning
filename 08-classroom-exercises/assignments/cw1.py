"""
ECS780P - Coursework 1: Words by the company they keep
=======================================================

Run the finished program:        python cw1.py train      (build and save a model)
                                 python cw1.py            (explore it)
Try things as you go:            cw1.ipynb  (unassessed)

Submit:  cw1.py, cw1.pdf, stopwords.txt, and lab2.py, lab3.py, lab4.py,
         lab5.py (this file imports them). Nothing else. Names are checked
         exactly.

You write the body of the 16 functions in Parts A to D. Each one has a frame
(the first and last lines); you fill in the middle. Each docstring states what
the function must do - its input, its output, and examples that must hold.
Several say "Uses:" and name a function from one of your lab files: that is
what you are expected to call.

Allowed imports: the ones already at the top of this file. Nothing else.

Everything after the line "PROVIDED CODE" is complete. You may change train()
and only train(): that is the performance component. Do not change
save_embeddings, load_embeddings, explore, corpus_files or the main block.

data/puzzles_dev.txt holds forty puzzles for development, built from the book
you were given. Marking uses a corpus that may be different and test puzzles
built from its words. Train on several books and write puzzles for them.
"""

import math
import os
import sys

import lab2
import lab3
import lab4
#import lab5


# =============================================================================
# PART A - Text in
# =============================================================================

def load_corpus(paths):
    """Read several text files and join them into one string.

    Input:   paths, a list of file paths (strings). May be empty.
    Output:  one string: the contents of the files, in the order given,
             separated by a single newline character. No file -> "".

    Uses: lab4.read_text
    """
    text = [lab4.read_text(p) for p in paths]
    return "\n".join(text) 



def split_sentences(text):
    """Cut a text into sentences.

    Input:   text, a string.
    Output:  a list of strings. A sentence ends at '.', '!' or '?'. The
             ending mark is not part of the sentence. Each sentence has
             whitespace removed from its ends, and nothing else changed.
             Empty sentences are dropped.

        split_sentences("Hi. How are you? Fine!")  ->  ["Hi", "How are you", "Fine"]
        split_sentences("Really?! Yes.")           ->  ["Really", "Yes"]
        split_sentences("no ending")               ->  ["no ending"]
        split_sentences("")                        ->  []
    """
    text = text.replace("!", ".").replace("?", ".")
    sentences = [s.strip() for s in text.split(".") if s.strip()]
    return sentences


def tokenize_sentences(sentences):
    """Tokenize every sentence.

    Input:   sentences, a list of strings.
    Output:  a list of lists of strings: each sentence replaced by its tokens.
             A sentence that produces no tokens is dropped entirely.

        tokenize_sentences(["How are you", "..."])  ->  [["how", "are", "you"]]

    Uses: lab2.tokenize
    """
    result = []
    for s in sentences:
        tokens = lab2.tokenize(s)
        if tokens:
            result.append(tokens)
    return result


def flatten(nested):
    """One list from a list of lists.

    Input:   nested, a list whose items are lists.
    Output:  a single list with every item of every inner list, in order.
             Only one level is flattened: an item that is itself a list
             inside an inner list stays as it is.

        flatten([[1, 2], [], [3]])     ->  [1, 2, 3]
        flatten([["a", ["b"]], ["c"]]) ->  ["a", ["b"], "c"]
        flatten([])                    ->  []
    """
    flat = [item for sublist in nested for item in sublist]
    return flat


# =============================================================================
# PART B - Choosing words
# =============================================================================

def load_word_list(path):
    """Read a list of words from a file, one word per line.

    Input:   path to a text file.
    Output:  a list of strings. Each line gives one word: whitespace removed
             from its ends, case-folded. Blank lines and lines whose first
             non-blank character is '#' are ignored. A word that appears more
             than once is kept only the first time. Order is the file's order.

    Uses: lab4.read_lines
    """
    words = []
    seen = set()
    for line in lab4.read_lines(path):
        line = line.strip().casefold()
        if line and not line.startswith('#'):
            if line not in seen:
                words.append(line)
                seen.add(line)
    return words


def remove_words(tokens, banned):
    """Drop every token that is in the banned collection.

    Input:   tokens, a list of strings; banned, a collection of strings to
             drop: a list, or a dictionary (then its keys are the banned
             words). A dictionary is allowed because a vocabulary IS a
             dictionary, and "which of these words are not in the
             vocabulary?" is a question this program asks.
    Output:  a new list with the tokens not in banned, in their original
             order. Comparison is exact: "The" and "the" are different.

        remove_words(["the", "cat", "sat"], ["the"])          ->  ["cat", "sat"]
        remove_words(["cat", "zebra"], {"cat": 0, "dog": 1})  ->  ["zebra"]
    """
    kept = [t for t in tokens if t not in banned]
    return kept


def select_context_words(counts, n):
    """The n most frequent words.

    Input:   counts, a dictionary word -> count; n, a non-negative integer.
    Output:  a list of the n words with the highest counts, highest first.
             Words with equal counts are in alphabetical order. If n is
             larger than the number of words, every word is returned.

        select_context_words({"a": 2, "b": 5, "c": 2}, 2)  ->  ["b", "a"]

    Uses: lab3.most_common
    """
    top_items = lab3.most_common(counts, n)
    words = [words for words, count in top_items]
    return words


# =============================================================================
# PART C - Vectors
# =============================================================================

def count_cooccurrences(sentences, window):
    """Count how often each pair of words appears near each other.

    Input:   sentences, a list of lists of tokens; window, a positive int.
    Output:  a dictionary (target, context) -> count, where context is a
             token within `window` positions of target in the SAME sentence.
             Pairs never cross from one sentence into the next.

        count_cooccurrences([["a", "b"], ["b", "c"]], 1)
            ->  {("a","b"): 1, ("b","a"): 1, ("b","c"): 1, ("c","b"): 1}

    Uses: lab3.context_pairs
    """
    cooc = {}
    return cooc


def make_vector(word, cooc, context_words): 
    """The vector for one word: how often it appears near each context word.

    Input:   word, a string; cooc, a dictionary (target, context) -> count;
             context_words, a list of strings.
    Output:  a list of numbers, one per context word, in the same order as
             context_words: the count for (word, context), or 0 if that pair
             was never seen.

        make_vector("a", {("a", "b"): 3}, ["b", "c"])  ->  [3, 0]
    """
    vector = []  
    return vector 


def build_embeddings(words, cooc, context_words):
    """A vector for every word.

    Input:   words, a list of strings; cooc and context_words as above.
    Output:  a dictionary word -> vector (as make_vector gives it), with the
             words as keys in the order given. A word listed twice has one
             entry.

        build_embeddings(["a", "b"], {("a", "b"): 2}, ["a", "b"])
            ->  {"a": [0, 2], "b": [0, 0]}
    """
    embeddings = {}
    return embeddings


def log_weight(vector):
    """Squash large counts: replace every number x by log(1 + x).

    Input:   vector, a list of numbers >= 0.
    Output:  a new list of floats of the same length. 0 stays 0.0.

        log_weight([0, 1])  ->  [0.0, 0.6931471805599453]

    Uses: math.log
    """
    weighted = []
    return weighted


def normalize(vector):
    """Scale a vector to length 1.

    Input:   vector, a list of numbers.
    Output:  a new list of floats (floats even when the input holds ints):
             every entry divided by the vector's length (its norm). A vector
             of length 0 comes back as a list of 0.0 of the same size.

        normalize([3, 4])  ->  [0.6, 0.8]
        normalize([0, 0])  ->  [0.0, 0.0]

    Uses: lab5.norm
    """
    unit = []
    return unit


# =============================================================================
# PART D - Using the vectors
# =============================================================================

def most_similar(word, embeddings, n):
    """The n words whose vectors are most similar to word's vector.

    Input:   word, a string; embeddings, a dictionary word -> vector;
             n, a non-negative integer.
    Output:  a list of (other_word, similarity) pairs, most similar first,
             with cosine similarity as the measure. The word itself is never
             in the list. Equal similarities are in alphabetical order. If n
             is larger than the number of other words, every other word is
             returned. If word is not in embeddings, the list is empty.

    Uses: lab5.cosine, lab3.most_common
    """
    result = []
    return result


def odd_one_out(words, embeddings):
    """Which word does not belong?

    Input:   words, a list of at least two strings, all present in
             embeddings; embeddings, a dictionary word -> vector.
    Output:  the word whose total cosine similarity to the other words is
             lowest. If two words tie, the one that comes first in `words`.

    Uses: lab5.cosine
    """
    answer = None
    return answer


def load_puzzles(path):
    """Read odd-one-out puzzles from a file.

    Input:   path to a text file. Each puzzle is one line: the words,
             separated by spaces, then a semicolon, then the answer. Blank
             lines and lines whose first non-blank character is '#' are
             ignored. Case does not matter: everything is case-folded.
    Output:  a list of (words, answer) pairs: words is a list of strings,
             answer is a string.

        a line  "Cat dog  Table ; table"  ->  (["cat", "dog", "table"], "table")

    Uses: lab4.read_lines
    """
    puzzles = []
    return puzzles


def evaluate(puzzles, embeddings):
    """How many puzzles does the model get right?

    Input:   puzzles, a list of (words, answer) pairs; embeddings, a
             dictionary word -> vector.
    Output:  a float between 0 and 1: the fraction of puzzles for which
             odd_one_out returns the answer. A puzzle with any word missing
             from embeddings counts as wrong. No puzzles -> 0.0.

    Uses: lab5.accuracy
    """
    score = 0.0
    return score


# =============================================================================
# PROVIDED CODE - complete. Change train() only.
# =============================================================================

def save_embeddings(path, embeddings):
    lines = []
    for word, vector in embeddings.items():
        numbers = []
        for x in vector:
            numbers.append(f"{x:.6f}")
        lines.append(word + " " + " ".join(numbers))
    lab4.write_lines(path, lines)


def load_embeddings(path):
    embeddings = {}
    for line in lab4.read_lines(path):
        parts = line.split()
        if len(parts) > 1:
            vector = []
            for x in parts[1:]:
                vector.append(float(x))
            embeddings[parts[0]] = vector
    return embeddings


def train(corpus_paths, stopwords_path, window=2, n_context=300):
    """The baseline pipeline. Improve it for the performance component, but
    keep its name, its first two parameters, and the shape of what it returns:
    a dictionary word -> list of numbers, every list the same length, keyed
    by whole lowercase words (the puzzles are made of those).

    The marking run calls this with a corpus that may differ from the one you
    were given, and with the stopwords.txt YOU submit. Curate that file."""
    text = load_corpus(corpus_paths)
    sentences = tokenize_sentences(split_sentences(text))
    stopwords = load_word_list(stopwords_path)
    cleaned = []
    for sentence in sentences:
        cleaned.append(remove_words(sentence, stopwords))
    counts = lab2.count_words(flatten(cleaned))
    context_words = select_context_words(counts, n_context)
    cooc = count_cooccurrences(cleaned, window)
    embeddings = build_embeddings(list(counts), cooc, context_words)
    for word in embeddings:
        embeddings[word] = normalize(log_weight(embeddings[word]))
    return embeddings


def explore(embeddings):
    """Type a word to see its neighbours; several words to find the odd one
    out; q to quit."""
    print(f"{len(embeddings)} words. Type a word, or several words, or q.")
    while True:
        line = input("> ").strip().casefold()
        if line == "q" or line == "":
            break
        words = line.split()
        unknown = remove_words(words, embeddings)
        if len(unknown) > 0:
            print("  not in the vocabulary:", " ".join(unknown))
        elif len(words) == 1:
            for other, score in most_similar(words[0], embeddings, 10):
                print(f"  {other:15} {score:.3f}")
        else:
            print("  odd one out:", odd_one_out(words, embeddings))


def corpus_files(folder):
    paths = []
    for name in sorted(os.listdir(folder)):
        if name.endswith(".txt"):
            paths.append(os.path.join(folder, name))
    return paths


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    data = os.path.join(here, "data")
    saved = os.path.join(data, "embeddings.txt")

    if len(sys.argv) > 1 and sys.argv[1] == "train":
        embeddings = train(corpus_files(os.path.join(data, "corpus")),
                           os.path.join(data, "stopwords.txt"))
        save_embeddings(saved, embeddings)
        puzzles = load_puzzles(os.path.join(data, "puzzles_dev.txt"))
        print(f"trained on {len(embeddings)} words; "
              f"dev accuracy {evaluate(puzzles, embeddings):.3f}; saved to {saved}")
    elif os.path.exists(saved):
        explore(load_embeddings(saved))
    else:
        print("No saved model yet. Run:  python cw1.py train")

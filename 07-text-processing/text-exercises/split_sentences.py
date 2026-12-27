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
    text = text.replace("!", ".").replace("?", ".") # Replace '!' and '?' with '.' to standardize sentence endings
    sentences = [s.strip() for s in text.split(".") if s.strip()] # List comprehension to split the text by '.', strip whitespace, and filter out empty sentences
    return sentences # Return the list of sentences

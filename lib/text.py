def chunk_text(text, chunk_size=500):
    """
    Splits long text into smaller chunks.
    The Wikifier API works best on shorter texts.
    
    text       : the full passage
    chunk_size : max characters per chunk (500 is safe)
    """
    # If text is short enough, return as is
    if len(text) <= chunk_size:
        return [text]
    
    # Split into sentences first
    sentences = text.replace("? ", "?|").replace(". ", ".|").replace("! ", "!|").split("|")
    
    chunks = []
    current_chunk = ""
    
    for sentence in sentences:
        # If adding this sentence keeps us under limit, add it
        if len(current_chunk) + len(sentence) <= chunk_size:
            current_chunk += " " + sentence
        else:
            # Save current chunk and start a new one
            if current_chunk:
                chunks.append(current_chunk.strip())
            current_chunk = sentence
    
    # Don't forget the last chunk
    if current_chunk:
        chunks.append(current_chunk.strip())
    
    return chunks


def get_best_chunk(text, chunk_size=500):
    """
    For our pipeline we just use the first chunk.
    SQuAD passages are short enough that chunking rarely triggers.
    """
    chunks = chunk_text(text, chunk_size)
    return chunks[0] if chunks else text
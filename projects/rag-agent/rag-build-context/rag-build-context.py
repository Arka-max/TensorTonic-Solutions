def build_context(retrieved_chunks, max_words):
    """
    Returns: labeled context containing the longest ranked prefix that fits
    """
    blocks=[]
    usedwords=0

    for chunk in retrieved_chunks:
        wordcount=len(chunk["text"].split())
        if usedwords+wordcount>max_words:
            break

        blocks.append(f"[{chunk['id']}]\n{chunk['text']}")
        usedwords+=wordcount

    return "\n\n".join(blocks)
    
    pass
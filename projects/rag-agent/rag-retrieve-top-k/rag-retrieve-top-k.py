import math


def retrieve_top_k(query_embedding, chunks, k):
    """
    Returns: ranked copies of the k most similar chunk records with scores
    """
    query_norm = math.sqrt(sum(value * value for value in query_embedding))
    ranked=[]

    for index,chunk in enumerate(chunks):
        embedding = chunk["embedding"]
        dot = sum(q * c for q,c in zip(query_embedding,embedding))
        chunk_norm=math.sqrt(sum(value * value for value in embedding))
        denominator = query_norm * chunk_norm
        score= dot/denominator if denominator else 0.0
        ranked.append((score,index,chunk))

    ranked.sort(key=lambda item: (-item[0],item[1]))
    results=[]
    for score, _, chunk in ranked[:k]:
        result=dict(chunk)
        result["score"]=score
        results.append(result)
    return results
        
    pass
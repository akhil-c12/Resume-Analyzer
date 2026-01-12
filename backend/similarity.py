from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
model=SentenceTransformer("all-MiniLM-L6-v2")

def calculate_similarity(resume_text,jd_text):
    texts=[resume_text,jd_text]
    embeddings=model.encode(texts)
    
    similarity_score=cosine_similarity([embeddings[0]],[embeddings[1]])[0][0]
    
    return similarity_score
    
    
if __name__=="__main__":
    resume="python developer with experience in machine learning and NLP"
    jd="Looking for a python engineer skilled in ML and Natural Language Processing"
    
    score=calculate_similarity(resume,jd)
    print("Similarity Score:",score)
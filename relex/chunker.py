"""
Chunking and filtering module
"""
from typing import List
from transformers import pipeline

_classifier = None
def get_classifier():
    global _classifier
    if _classifier is None:
        # Load a fine-tuned RoBERTa classifier (must match your model path or use a public one for demo)
        # For demo, use "cardiffnlp/twitter-roberta-base-sentiment" as a stand-in
        _classifier = pipeline("text-classification", model="cardiffnlp/twitter-roberta-base-sentiment", top_k=1)
    return _classifier

def chunk_and_filter(doc: str, chunk_size: int = 2048, overlap: int = 128) -> List[str]:
    words = doc.split()
    chunks = []
    i = 0
    while i < len(words):
        chunk = ' '.join(words[i:i+chunk_size])
        # Use RoBERTa classifier to filter relevant chunks
        classifier = get_classifier()
        result = classifier(chunk[:512])  # Truncate to 512 tokens for model
        label = result[0][0]['label'] if isinstance(result[0], list) else result[0]['label']
        # For demo, treat 'LABEL_2' or 'positive' as relevant
        if label in ('LABEL_2', 'positive', 'relevant'):
            chunks.append(chunk)
        i += chunk_size - overlap
    return chunks

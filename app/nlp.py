import re
import jieba

def segment_words(text: str) -> list[str]:
    """
    Découpe le texte chinois en mots/tokens individuels avec Jieba.
    """
    # jieba.cut renvoie un générateur, on le transforme en liste de tokens non vides
    tokens = [token.strip() for token in jieba.cut(text) if token.strip()]
    return tokens

def split_sentences(text: str) -> list[str]:
    """
    Découpe un texte en phrases en se basant sur la ponctuation chinoise et occidentale (。 ! ? .).
    """
    # Découpage selon les ponctuations de fin de phrase
    sentences = re.split(r'([。！？\n.!?]+)', text)
    
    # Recolle la ponctuation avec la phrase correspondante
    result = []
    for i in range(0, len(sentences) - 1, 2):
        s = (sentences[i] + sentences[i+1]).strip()
        if s:
            result.append(s)
            
    # S'il reste un morceau de phrase sans ponctuation finale
    if len(sentences) % 2 != 0 and sentences[-1].strip():
        result.append(sentences[-1].strip())
        
    return result if result else [text.strip()]
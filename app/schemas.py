from pydantic import BaseModel

# Modèle pour la requête entrante
class AnalysisRequest(BaseModel):
    text: str

# Modèles pour la réponse
class WordDefinition(BaseModel):
    word: str
    pinyin: str
    translation: str

class GrammarRule(BaseModel):
    point: str
    explanation: str

class QuizQuestion(BaseModel):
    question: str
    options: list[str]
    answer: str

class TextAnalysisResponse(BaseModel):
    segmented_tokens: list[str]      # Mots découpés par Jieba (ex: ["我", "学习", "汉语"])
    sentences: list[str]             # Phrases découpées (ex: ["Phrase 1...", "Phrase 2..."])
    vocabulary: list[WordDefinition] # Enrichi par Gemini
    grammar: list[GrammarRule]       # Enrichi par Gemini
    quiz: list[QuizQuestion]         # Enrichi par Gemini
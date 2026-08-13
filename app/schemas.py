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
    vocabulary: list[WordDefinition]
    grammar: list[GrammarRule]
    quiz: list[QuizQuestion]
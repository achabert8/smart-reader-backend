from pydantic import BaseModel, Field

# --- Modèle pour la requête entrante ---
class AnalysisRequest(BaseModel):
    text: str

# --- Modèles pour les données extraites ---
class WordDefinition(BaseModel):
    word: str
    pinyin: str
    translation: str

class GrammarRule(BaseModel):
    point: str
    explanation: str
    hsk_level: int = Field(
        default=3, 
        description="Niveau HSK estimé de la règle de 1 à 9"
    )

class QuizQuestion(BaseModel):
    question: str
    options: list[str]
    answer: str

# --- Modèle pour la réponse finale ---
class TextAnalysisResponse(BaseModel):
    segmented_tokens: list[str]
    sentences: list[str]
    vocabulary: list[WordDefinition]
    grammar: list[GrammarRule]
    quiz: list[QuizQuestion]
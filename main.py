from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.schemas import AnalysisRequest, TextAnalysisResponse
from app.services import analyze_text_with_gemini
from app.nlp import segment_words, split_sentences

app = FastAPI(
    title="Smart Reader Assistant API",
    description="API d'analyse de documents pédagogiques via Gemini",
    version="1.0.0"
)

# Configuration CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Bienvenue sur l'API Smart Reader Assistant !"}

@app.post("/analyze-text", response_model=TextAnalysisResponse)
def analyze_text(request: AnalysisRequest):
    """
    Endpoint qui reçoit du texte, l'envoie à Gemini et renvoie l'analyse structurée.
    """


    cleaned_text = request.text.strip()
    if len(cleaned_text) < 3 :
        raise HTTPException(status_code=400, detail="Le texte fourni doit être supérieur à 3 caractères pour être analysé.")



    try:
        # Appel du service Gemini
        result = analyze_text_with_gemini(request.text)


        #Découpage NLP local (Jieba + regex)
        tokens = segment_words(cleaned_text)
        sentences = split_sentences(cleaned_text)

        # Si Gemini a renvoyé des listes vides car le texte n'a aucun sens
        if not result.vocabulary and not result.grammar and not result.quiz:
            raise HTTPException(
                status_code=422, 
                detail="Le texte fourni ne semble pas être un contenu pédagogique, compréhensible ou bien pas chinois."
            )
        else :
            return TextAnalysisResponse(
            segmented_tokens=tokens,
            sentences=sentences,
            vocabulary=result.vocabulary,
            grammar=result.grammar,
            quiz=result.quiz)

        
    except Exception as e:
        # En cas d'erreur de l'API ou de réseau, on renvoie un code 500
        raise HTTPException(
            status_code=500, 
            detail=f"Erreur lors de l'analyse avec Gemini : {str(e)}"
        )
from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from app.schemas import AnalysisRequest, TextAnalysisResponse
from app.services import analyze_text_with_gemini
from app.nlp import segment_words, split_sentences
from app.file_extractor import extract_text_from_file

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

# --- 1. La fonction pipeline unique ---
def process_text_pipeline(raw_text: str) -> TextAnalysisResponse:
    """
    Pipeline unique : valide la longueur, applique le NLP local,
    interroge Gemini et assemble la réponse finale.
    """
    cleaned_text = raw_text.strip()
    if len(cleaned_text) < 3:
        raise HTTPException(
            status_code=400, 
            detail="Le texte fourni doit contenir au moins 3 caractères."
        )

    try:
        # Traitement NLP local
        tokens = segment_words(cleaned_text)
        sentences = split_sentences(cleaned_text)

        # Appel du service Gemini
        result = analyze_text_with_gemini(cleaned_text)

        # Vérification du contenu pédagogique
        if not result.vocabulary and not result.grammar and not result.quiz:
            raise HTTPException(
                status_code=422, 
                detail="Le texte fourni ne semble pas être un contenu pédagogique, compréhensible ou en chinois."
            )

        return TextAnalysisResponse(
            segmented_tokens=tokens,
            sentences=sentences,
            vocabulary=result.vocabulary,
            grammar=result.grammar,
            quiz=result.quiz
        )

    except HTTPException:
        # Propage les erreurs 400/422 sans les masquer
        raise
    except Exception as e:
        # Capture les pannes réseau ou plantages d'API
        raise HTTPException(
            status_code=500, 
            detail=f"Erreur lors du traitement : {str(e)}"
        )


# --- 2. Les routes d'entrée (très légères) ---

@app.get("/")
def read_root():
    return {"message": "Bienvenue sur l'API Smart Reader Assistant !"}

@app.post("/analyze-text", response_model=TextAnalysisResponse)
def analyze_text(request: AnalysisRequest):
    """Reçoit du texte JSON brut et le passe au pipeline."""
    return process_text_pipeline(request.text)

@app.post("/analyze-file", response_model=TextAnalysisResponse)
async def analyze_file(file: UploadFile = File(...)):
    """Extrait le texte du fichier (PDF/TXT) puis le passe au pipeline."""
    extracted_text = await extract_text_from_file(file)
    return process_text_pipeline(extracted_text)
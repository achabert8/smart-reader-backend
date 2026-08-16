import io
from pypdf import PdfReader
from fastapi import UploadFile, HTTPException

async def extract_text_from_file(file: UploadFile) -> str:
    """
    Lit un fichier uploadé (TXT ou PDF) et en extrait le texte brut.
    """
    filename = file.filename.lower()
    
    # 1. Traitement des fichiers texte simples (.txt)
    if filename.endswith(".txt"):
        content = await file.read()
        try:
            return content.decode("utf-8")
        except UnicodeDecodeError:
            # Fallback en cas d'encodage spécifique
            return content.decode("gb18030", errors="ignore")

    # 2. Traitement des fichiers PDF (.pdf)
    elif filename.endswith(".pdf"):
        content = await file.read()
        try:
            pdf_file = io.BytesIO(content)
            reader = PdfReader(pdf_file)
            extracted_text = ""
            
            for page in reader.pages:
                text = page.extract_text()
                if text:
                    extracted_text += text + "\n"
                    
            return extracted_text
        except Exception as e:
            raise HTTPException(
                status_code=400,
                detail=f"Impossible de lire le fichier PDF : {str(e)}"
            )

    # 3. Format non supporté
    else:
        raise HTTPException(
            status_code=400,
            detail="Format de fichier non supporté. Veuillez envoyer un fichier .pdf ou .txt."
        )
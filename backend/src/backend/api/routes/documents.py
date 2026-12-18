from pathlib import Path
from fastapi import APIRouter,HTTPException,UploadFile,File
from backend.ingestion.loader import load_and_split_pdf
from backend.retrieval.vector_store import store_documents

router = APIRouter()

UPLOAD_DIR = Path("data/uploads")
UPLOAD_DIR.mkdir(parents=True,exist_ok=True)

@router.post("/upload")
async def upload_document(file:UploadFile = File(...)):
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported."
        )

    file_path = UPLOAD_DIR / Path(file.filename).name

    try:
        content = await file.read()

        if not content:
            raise HTTPException(
                status_code=400,
                detail="Uploaded file is empty."
            )
        
        file_path.write_bytes(content)

        chunks = load_and_split_pdf(str(file_path))

        store_documents(chunks)

        return {
            "message": "PDF uploaded and processed successfully.",
            "filename": file.filename,
            "total_chunks": len(chunks)
        }

    except HTTPException:
        raise

    except (ValueError, FileNotFoundError) as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to process PDF: {str(error)}"
        )

    finally:
        await file.close()

@router.get("/") 
def get_documents():
    documents = []       

    for file_path in UPLOAD_DIR.glob("*.pdf"):
        documents.append({
            "filename":file_path.name
        })

    return{
        "total_documents":len(documents),
        "documents":documents
    }                

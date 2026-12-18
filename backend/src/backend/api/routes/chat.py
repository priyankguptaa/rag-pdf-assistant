from fastapi import HTTPException,APIRouter
from pydantic import BaseModel,Field
from backend.graph.workflow import rag_graph

router = APIRouter()

class ChatRequest(BaseModel):
    question:str = Field(...,min_length=1)

@router.post("/")    
def chat_with_documents(request:ChatRequest):
    question = request.question.strip()

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )
    try:
        result = rag_graph.invoke({
            "question": question,
            "documents": [],
            "answer": ""
        })

        answer = result["answer"]

        sources = []
        seen_sources = set()

        for document in result["documents"]:
            source = document.metadata.get("source")
            page = document.metadata.get("page")

            source_key = (source,page)

            if source_key not in seen_sources:
                seen_sources.add(source_key)

                sources.append({
                    "filename": source,
                    "page": page
                })
        return {
            "question": question,
            "answer": answer,
            "sources": sources
        }
    
    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to generate answer: {str(error)}"
        )


from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from backend.config import settings
from backend.retrieval.vector_store import search_documents
from backend.graph.state import RAGState

llm = ChatGoogleGenerativeAI(
    model = "gemini-3.5-flash-lite",
    google_api_key = settings.GEMINI_API_KEY
)

def retrieve_document(state:RAGState):
    """Retrieve relevant document chunks from ChromaDB."""

    question = state["question"]
    documents = search_documents(query = question,k = 4)

    return {"documents":documents}

def generate_answer(state:RAGState):
    """Generate an answer using retrieved document context."""

    question = state["question"]
    documents = state["documents"]

    if not documents:
        return {
            "answer": "I couldn't find relevant information in the uploaded documents."
        }

    context = "\n\n".join(
        [
            f"Source: {doc.metadata.get('source')}, "
            f"Page: {doc.metadata.get('page')}\n"
            f"{doc.page_content}"
            for doc in documents
        ]
    )

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """You are an AI document assistant.

            Answer the user's question using ONLY the provided context.
            Do not make up information.
            If the answer is not available in the context,
            clearly say that you couldn't find the answer
            in the uploaded documents."""
        ),
        (
            "human",
            "Context:\n{context}\n\nQuestion:\n{question}"
        )
    ])

    chain = prompt | llm

    response= chain.invoke({
        "context": context,
        "question": question
    })
    
    answer = response.content

    if isinstance(answer, list):
        answer = "".join(
            item["text"]
            for item in answer
            if isinstance(item, dict) and item.get("type") == "text"
        )

    return {"answer": answer}
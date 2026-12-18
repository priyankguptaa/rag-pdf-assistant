from pathlib import Path

from pypdf import PdfReader
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

def load_and_split_pdf(file_path:str)->list[Document]:
    """
    Load a PDF, extract page text, and split it into chunks.
    """
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"pdf not found:{file_path}")
    if path.suffix.lower() != ".pdf":
        raise ValueError("Only pdf file are supported")

    reader = PdfReader(str(path))

    if reader.is_encrypted:
        raise ValueError("Encrypted pdf are not supported")

    documents = []
    for page_number,page in enumerate(reader.pages,start= 1):
        text = page.extract_text() or ""

        if text.strip():
            documents.append(
                Document(
                    page_content=text,
                    metadata={
                        "source":path.name,
                        "page":page_number
                    }
                )
            )
    if not documents:
        raise ValueError("No readable text foudn in pdf")

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size = 1000,
        chunk_overlap = 200
    )
    chunks = text_splitter.split_documents(documents)
    return chunks
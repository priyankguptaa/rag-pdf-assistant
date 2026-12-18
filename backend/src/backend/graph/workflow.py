from langgraph.graph import StateGraph,START,END

from backend.graph.state import RAGState
from backend.graph.nodes import  retrieve_document,generate_answer

def build_rag_graph():
    graph = StateGraph(RAGState) 
    
    graph.add_node("retrieve",retrieve_document)
    graph.add_node("generate",generate_answer)

    graph.add_edge(START,"retrieve")
    graph.add_edge("retrieve","generate")
    graph.add_edge("generate",END)

    return graph.compile()

rag_graph = build_rag_graph()

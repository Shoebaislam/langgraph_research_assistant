from typing import TypedDict

from langgraph.graph import StateGraph, END

from app.rag import load_and_retrieve, llm


class GraphState(TypedDict):
    question: str
    documents: list
    answer: str


retriever = load_and_retrieve("data/sample.pdf")


def retrieve(state):

    question = state["question"]

    docs = retriever.invoke(question)

    return {
        "documents": docs,
        "question": question
    }


def generate(state):

    question = state["question"]

    docs = state["documents"]

    context = "\n".join([doc.page_content for doc in docs])

    prompt = f"""
    Answer the question based on context.

    Context:
    {context}

    Question:
    {question}
    """

    response = llm.invoke(prompt)

    return {
        "answer": response.content,
        "documents": docs,
        "question": question
    }


workflow = StateGraph(GraphState)

workflow.add_node("retrieve", retrieve)
workflow.add_node("generate", generate)

workflow.set_entry_point("retrieve")

workflow.add_edge("retrieve", "generate")
workflow.add_edge("generate", END)

app_graph = workflow.compile()
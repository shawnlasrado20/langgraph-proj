from langgraph.graph import StateGraph, START, END
from typing import TypedDict
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from app.core.config import settings

class ModerateState(TypedDict):
    text: str
    classification: str
    message: str
    approved: bool

def start_node(state: ModerateState):
    text = state["text"]
    model = ChatOpenAI(model="gpt-4o-mini", temperature=0, api_key=settings.openai_api_key)
    prompt = ChatPromptTemplate.from_template(
    "Classify the following text into one of the following categories: spam, toxic, off-topic, or clean.\n\nText: {text}\n\nRespond with only one word: spam, toxic, off-topic, or clean."
    )
    parser = StrOutputParser()
    chain = prompt | model | parser
    classification = chain.invoke({"text": text})
    return {"classification": classification.strip().lower()}

def route(state: ModerateState) -> str:
    return state["classification"]

def spam_node(state: ModerateState):
    return {"message": "This content has been flagged as spam", "approved": False}

def toxic_node(state: ModerateState):
    return {"message": "This content has been flagged as toxic", "approved": False}

def offtopic_node(state: ModerateState):
    return {"message": "This content is off-topic", "approved": False}

def clean_node(state: ModerateState):
    return {"message": "This content is clean", "approved": True}

graph = StateGraph(ModerateState)

graph.add_node("start_node", start_node)
graph.add_node("spam_node", spam_node)
graph.add_node("toxic_node", toxic_node)
graph.add_node("offtopic_node", offtopic_node)
graph.add_node("clean_node", clean_node)

graph.add_edge(START, "start_node")
graph.add_conditional_edges("start_node", route, {
    "spam": "spam_node",
    "toxic": "toxic_node",
    "off-topic": "offtopic_node",
    "clean": "clean_node",
})
graph.add_edge("spam_node", END)
graph.add_edge("toxic_node", END)
graph.add_edge("offtopic_node", END)
graph.add_edge("clean_node", END)

app = graph.compile()



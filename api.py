from fastapi import FastAPI
from graph.workflow import build_graph

app = FastAPI()
agent = build_graph()


@app.post("/generate")
def generate(topic: str):
    result = agent.invoke({
        "topic": topic,
        "iteration": 0
    })

    return {
        "topic": topic,
        "content": result["edited_content"],
        "score": result["score"]
    }
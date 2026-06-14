from llm import client

def research_node(state):
    print("\n🟡 [RESEARCH] researching content...")
    topic = state["topic"]

    response = client.chat.completions.create(
        model="nvidia/nemotron-3-ultra-550b-a55b:free",
        messages=[
            {
                "role": "system",
                "content": "You are a marketing research agent. Extract trends, insights, competitors."
            },
            {
                "role": "user",
                "content": f"Research this topic: {topic}"
            }
        ]
    )

    research = response.choices[0].message.content

    print("\n🟡 [RESEARCH] done")
    return {"research": research}
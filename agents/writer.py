from llm import client
from memory import load_memory

def writer_node(state):
    print("\n🟡 [WRITER] generating content...")

    topic = state["topic"]

    memory = load_memory()
    # print(memory)
    past_examples = memory.get(topic, [])
    # print(past_examples)
    best_examples = sorted(
        past_examples,
        key=lambda x: x["score"],
        reverse=True
    )[:2]
    # print(best_examples)

    examples_text = "\n\n".join(
        [f"Example:\n{e['content']}" for e in best_examples]
    )

    response = client.chat.completions.create(
        model="nvidia/nemotron-3-super-120b-a12b:free",
        messages=[
            {
                "role": "system",
                "content": "You are a top-tier marketing writer."
            },
            {
                "role": "user",
                "content": f"""
Topic: {topic}

Learn from previous best outputs:

{examples_text}

Now write a better version.
"""
            }
        ]
    )

    content = response.choices[0].message.content

    print("🟡 [WRITER] done")

    return {
        "content": content,
        "iteration": state.get("iteration", 0) + 1
    }
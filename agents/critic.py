from llm import client
from memory import load_memory, save_memory

def critic_node(state):
    print("\n🔴 [CRITIC] scoring content...")

    content = state["edited_content"]
    topic = state["topic"]

    response = client.chat.completions.create(
        model="nvidia/nemotron-3-ultra-550b-a55b:free",
        messages=[
            {
                "role": "system",
                "content": "Score marketing content 1-10. Return only number."
            },
            {"role": "user", "content": content}
        ]
    )

    score_text = response.choices[0].message.content.strip()

    try:
        score = int(score_text)
    except:
        score = 5

    # 🧠 MEMORY UPDATE
    memory = load_memory()

    if topic not in memory:
        memory[topic] = []

    memory[topic].append({
        "score": score,
        "content": content
    })

    save_memory(memory)

    print(f"📊 score = {score}")
    
    return {"score": score}
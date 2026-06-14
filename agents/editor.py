from llm import client

def editor_node(state):
    print("\n🔵 [EDITOR] improving content...")

    content = state["content"]

    response = client.chat.completions.create(
        model="nvidia/nemotron-3-ultra-550b-a55b:free",
        messages=[
            {
                "role": "system",
                "content": "You are a professional content editor. Improve clarity, engagement, SEO."
            },
            {
                "role": "user",
                "content": f"Improve this content:\n\n{content}"
            }
        ]
    )

    edited = response.choices[0].message.content

    print("🔵 [EDITOR] done")

    return {"edited_content": edited}
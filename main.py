import time
from graph.workflow import build_graph

app = build_graph()

print("\n🚀 [START] AI Marketing Agent Running...\n")

start_time = time.perf_counter()

result = app.invoke({
    "topic": "AI marketing trends 2026",
    "iteration": 0
})

end_time = time.perf_counter()

duration = end_time - start_time

print("\n🏁 [FINAL RESULT]\n")
print(result["edited_content"])
print("\n📊 Score:", result["score"])

print("\n⏱️ [METRICS]")
print(f"Total runtime: {duration:.3f} seconds")
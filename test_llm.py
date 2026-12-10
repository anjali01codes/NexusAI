
from app.core.llm import LocalLLM

llm = LocalLLM()

answer = llm.generate(
    "Explain Agentic AI in simple terms with one example."
)

print("\nNexusAI Response:")
print(answer)

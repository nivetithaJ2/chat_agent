from langchain_ollama import ChatOllama

# Replace with the model you have installed
llm = ChatOllama(
    model="qwen3:0.6b",
    temperature=0.7
)

print("=" * 50)
print("      Student Placement Preparation Agent")
print("=" * 50)
print("Type 'exit' to quit.\n")

while True:
    question = input("You: ")

    if question.lower() == "exit":
        print("Agent: Goodbye!")
        break

    try:
        response = llm.invoke(question)
        print("\nAgent:", response.content)
        print("-" * 50)

    except Exception as e:
        print("Error:", e)
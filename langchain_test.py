from langchain_ollama import ChatOllama

try:
    llm = ChatOllama(model="qwen3")  # Replace with your exact model name from 'ollama list'
    print("✅ LangChain can communicate with Ollama.")
except Exception as e:
    print("❌ Connection Failed")
    print(e)
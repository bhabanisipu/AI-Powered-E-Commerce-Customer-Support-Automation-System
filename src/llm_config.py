import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

def get_llm():
    api_key = os.getenv("GROQ_API_KEY")

    try:
        llm = ChatGroq(
            model="qwen/qwen3.8-27b",
            temperature=0.3,
            max_tokens=1000,
            api_key=api_key
        )
        return llm
    except Exception as e:
        raise RuntimeError(
            f"failed to initialize groq llm: {e}"
        ) from e

llm = get_llm()

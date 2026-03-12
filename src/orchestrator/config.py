import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

def get_llm(model="gemini-2.0-flash", temperature=0):
    """
    Factory function to initialize the Gemini LLM.
    Uses 'flash' by default for fast, cost-effective reasoning.
    """
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError("GOOGLE_API_KEY not found in environment. Please check .env file.")
    
    return ChatGoogleGenerativeAI(
        model=model,
        temperature=temperature,
        google_api_key=api_key
    )

if __name__ == "__main__":
    # Quick connectivity test
    try:
        llm = get_llm()
        response = llm.invoke("Summarize the goal of PharmaIQ in 10 words.")
        print(f"Connectivity Test Success: {response.content}")
    except Exception as e:
        print(f"Connectivity Test Failed: {e}")

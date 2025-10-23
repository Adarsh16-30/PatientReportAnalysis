from langchain_ollama import OllamaLLM

def get_llm(model_name="mistral", temperature=0.2, max_tokens=512):
    """
    Loads an Ollama open-source LLM for use with LangChain agents.
    
    This is just a little helper to avoid rewriting the same 
    LLM setup code in every agent.
    """
    
    # A low temperature (like 0.2) keeps the LLM's answers
    # consistent and factual, which is what we want for this app.
    return OllamaLLM(
        model=model_name,
        temperature=temperature,
        max_tokens=max_tokens,
    )
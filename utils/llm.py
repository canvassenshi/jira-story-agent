from langchain_groq import ChatGroq
from config import GROQ_API_KEY, GROQ_MODEL


def get_llm(temperature: float = 0.2) -> ChatGroq:
    return ChatGroq(
        api_key=GROQ_API_KEY,
        model=GROQ_MODEL,
        temperature=temperature,
    )


def get_structured_llm(schema, temperature: float = 0.2):
    """
    Returns an LLM bound to a Pydantic schema via tool-calling structured output.
    Calling .invoke(prompt) on the result returns an instance of `schema`.
    """
    llm = get_llm(temperature)
    return llm.with_structured_output(schema)

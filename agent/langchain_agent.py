import os
from typing import Optional

from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser


def get_definition(query: str, model: Optional[str] = None):
    """Return a concise definition for `query` using a local Ollama model.

    The Ollama model name may be provided via the `model` parameter or the
    `OLLAMA_MODEL` environment variable. If neither is set, this defaults to
    'llama3' which you should adjust to a model installed in your Ollama
    runtime.
    """

    model_name = model or os.getenv("OLLAMA_MODEL") or "llama3"

    # Instantiate the local Ollama-backed LLM. The model must be pulled into
    # your local Ollama runtime (see notes below) or Ollama will return a
    # not-found error.
    llm = OllamaLLM(model=model_name)

    template = """
    You are an AI assistant. Give a simple definition for: {query}
    """
    prompt = PromptTemplate.from_template(template)

    # Build chain: Prompt → LLM → Text Output
    chain = prompt | llm | StrOutputParser()

    try:
        return chain.invoke({"query": query})
    except Exception as e:
        # Provide a clearer, actionable message when the Ollama model isn't
        # available locally. The underlying client raises an error which
        # includes the text "model '<name>' not found" in that case.
        msg = str(e)
        if "not found" in msg and "model" in msg:
            raise RuntimeError(
                f"Ollama model '{model_name}' not found.\n"
                "List available local models with: ollama ls\n"
                "Pull a model (if remote/available) with: ollama pull <model-name>\n"
                "Or set a different model name in this script or via the OLLAMA_MODEL\n"
                "environment variable. Example (PowerShell, current session):\n"
                "  $env:OLLAMA_MODEL = '<model-name>'\n"
                "To set permanently (Windows): setx OLLAMA_MODEL '<model-name>'\n"
                f"Original error: {e!r}"
            ) from e
        # Re-raise other errors unchanged
        raise

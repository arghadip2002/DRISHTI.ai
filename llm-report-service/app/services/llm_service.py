
from langchain_google_genai import ChatGoogleGenerativeAI
import logging
from app.core.config import settings

# logger = logging.getLogger(__name__)

def create_llm():
    # logger.info(f"llm created with MODEL: {settings.MODEL}")
    return ChatGoogleGenerativeAI(
        model=settings.MODEL,
        google_api_key=settings.GEMINI_API_KEY,
        temperature=0.3
    )


llm = create_llm()

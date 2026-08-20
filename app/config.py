import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    OPEN_API_KEY = os.getenv("OPEN_API_KEY")
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY") or os.getenv("OPEN_API_KEY")
    QDRANT_URL = os.getenv('QDRANT_CLUSTER_ENDPOINT')
    QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")
    QDRANT_COLLECTION_NAME = "enterprise_rag"
    QDRANT_COLLECTION = "enterprise_rag"

    GROQ_API_KEY = os.getenv('GROQ_KEY_KEY')
    GROQ_MODEL = "llama-3.3-70b-versatile"
    GROQ_FALLBACK_API_KEY = os.getenv("GROQ_FALLBACK_API_KEY")

settings = Settings()


from config import settings
from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq

llm = None  # Initialize llm to None

try:
    if settings.OPEN_ROUTER_API_KEY:
        print("openrouter api key found✅")
        try:
            llm = ChatOpenAI(
                api_key=settings.OPEN_ROUTER_API_KEY,
                base_url=settings.OPENROUTER_URL_BASE,
                model=settings.LLM_MODEL_NAME
            )
            print("openrouter is connected as llm provider✅✅")

        except Exception as e:
            print(f"openrouter connection failed❌: {e}")

    elif settings.GROQ_API_KEY:
        print("groq api key found✅")
        try:
            llm = ChatGroq(
                api_key=settings.GROQ_API_KEY,
                model=settings.LLM_MODEL_NAME
            )
            print("groq is connected as llm provider✅✅")
        except Exception as e:
            print(f"groq connection failed❌: {e}")
    else:
        print("no llm api key found❌❌")

except Exception as e:
    print(f"error initializing llm❌❌: {e}")

if llm is None:
    raise RuntimeError("Failed to initialize LLM. Please check your API keys in .env file.")

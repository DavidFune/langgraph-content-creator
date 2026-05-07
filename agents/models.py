from agents.agent_states import Queries
from utils import MODEL, get_env
from langchain_openai import ChatOpenAI

api_key = get_env("OPENAI_API_KEY")

model = ChatOpenAI(
    model=MODEL, 
    temperature=0.5, 
    openai_api_key=api_key
)

# Cria um Runnable para a saída estruturada (forma correta para Gemini)
structured_model = model.with_structured_output(Queries)

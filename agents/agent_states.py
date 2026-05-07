from typing import TypedDict, Annotated, List
from pydantic import BaseModel

# Define o estado do agente (AgentState)
class AgentState(TypedDict):
    task: str
    plan: str
    draft: str
    critique: str
    content: List[str]
    revision_number: int
    max_revisions: int

# Define o modelo Pydantic para a saída estruturada
class Queries(BaseModel):
    queries: List[str]
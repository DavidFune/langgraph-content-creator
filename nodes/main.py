
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langgraph.graph import StateGraph, END
from agents.models import model, structured_model
from prompts.main import PLAN_PROMPT, WRITER_PROMPT, REFLECTION_PROMPT, RESEARCH_PLAN_PROMPT, RESEARCH_CRITIQUE_PROMPT
from agents.agent_states import AgentState
from tools.search_web import SearchWeDuckDuckGo

search_web = SearchWeDuckDuckGo()

# Definição dos nós do LangGraph
def plan_node(state: AgentState):
    messages = [
        SystemMessage(content=PLAN_PROMPT),
        HumanMessage(content=state['task'])
    ]
    response = model.invoke(messages)
    return {"plan": response.content}


def research_plan_node(state: AgentState):
    queries = structured_model.invoke([
        SystemMessage(content=RESEARCH_PLAN_PROMPT),
        HumanMessage(content=state['task'])
    ])
    content = state['content'] or []
    for q in queries.queries:
        response = search_web.search(query=q, max_results=2)
        for r in response:
            if 'body' in r:
                content.append(r['body'])
    return {"content": content}


def generation_node(state: AgentState):
    content = "\n\n".join(state['content'] or [])
    user_message = HumanMessage(
        content=f"{state['task']}\n\nHere is my plan:\n\n{state['plan']}")
    messages = [
        SystemMessage(
            content=WRITER_PROMPT.format(content=content)
        ),
        user_message
    ]
    response = model.invoke(messages)
    return {
        "draft": response.content,
        "revision_number": state.get("revision_number", 0) + 1
    }


def reflection_node(state: AgentState):
    messages = [
        SystemMessage(content=REFLECTION_PROMPT),
        HumanMessage(content=state['draft'])
    ]
    response = model.invoke(messages)
    return {"critique": response.content}


def research_critique_node(state: AgentState):
    queries = structured_model.invoke([
        SystemMessage(content=RESEARCH_CRITIQUE_PROMPT),
        HumanMessage(content=state['critique'])
    ])
    content = state['content'] or []
    for q in queries.queries:
        response = search_web.search(query=q, max_results=2)
        for r in response:
            if 'body' in r:
                content.append(r['body'])
    return {"content": content}


def should_continue(state):
    if state["revision_number"] > state["max_revisions"]:
        return END
    return "reflect"

# exemplo de saída de search_web.search
""" 
[
    {
        'title': '【Qual】の例文や意味・使い方 | HiNative', 
        'href': 'https://ja.hinative.com/dictionaries/qual', 
        'body': '「Qual」の使い方・例文・意味・類義語に関するQ&A。「Qual」の自然な使い方やニュアンスについて1311件以上のネイティブスピーカーからの回答が集まっています。'
    }, 
    {
        'title': 'verbos - Omitted verb: "Qual" e "Qual é" em perguntas - Portuguese ...', 
        'href': 'https://portuguese.stackexchange.com/questions/927/omitted-verb-qual-e-qual-é-em-perguntas', 
        'body': '"Qual", neste contexto (tempo presente), é um pronome interrogativo que transmite a ideia de seleção. Portanto, o verbo "ser" pode ser omitido sem prejuízo semântico na frase. Há poucas fontes mesmo, …'
    }
]
"""
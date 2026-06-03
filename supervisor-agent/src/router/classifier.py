from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage

# On utilise Llama 3.2 juste pour prendre la décision
llm = ChatOllama(model="llama3.2", temperature=0)

def determine_route(question: str) -> str:
    prompt = f"""Tu es le chef d'orchestre d'un système IA. Ton rôle est de lire la question de l'utilisateur et de la rediriger vers le bon agent.

RÈGLES DE DÉCISION STRICTES :
1. Si la question parle d'un "document", "rapport", "texte", ou concerne des sujets très spécifiques de l'entreprise (ex: Helios-9, Artemis-V, Kubernetes embarqué), tu dois choisir "RAG".
2. Si la question est de la culture générale, de la programmation standard, une traduction, une question de maths, ou un simple "bonjour", tu dois choisir "DIRECT".

Tu ne dois répondre QUE par le mot RAG ou le mot DIRECT. Ne dis rien d'autre. N'ajoute pas de ponctuation.

Question de l'utilisateur : "{question}"
Destination :"""

    response = llm.invoke([HumanMessage(content=prompt)])
    decision = response.content.strip().upper()
    
    # Sécurité : si l'IA s'embrouille, on envoie au Direct Agent par défaut
    if "RAG" in decision:
        return "RAG"
    return "DIRECT"
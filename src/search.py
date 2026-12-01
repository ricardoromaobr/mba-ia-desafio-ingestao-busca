import os

from langchain_postgres import PGVector
from langchain_core.prompts import PromptTemplate
from langchain_openai import OpenAIEmbeddings
from langchain_openai import ChatOpenAI

PROMPT_TEMPLATE = """
CONTEXTO:
{contexto}

REGRAS:
- Responda somente com base no CONTEXTO.
- Se a informação não estiver explicitamente no CONTEXTO, responda:
  "Não tenho informações necessárias para responder sua pergunta."
- Nunca invente ou use conhecimento externo.
- Nunca produza opiniões ou interpretações além do que está escrito.

EXEMPLOS DE PERGUNTAS FORA DO CONTEXTO:
Pergunta: "Qual é a capital da França?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

Pergunta: "Quantos clientes temos em 2024?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

Pergunta: "Você acha isso bom ou ruim?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

PERGUNTA DO USUÁRIO:
{pergunta}

RESPONDA A "PERGUNTA DO USUÁRIO"
"""


def search_prompt(question=None):
    if not question:
        raise ValueError("A pergunta não pode ser vazia.")

    embenddings = OpenAIEmbeddings(model=os.getenv("OPENAI_EMBEDDING_MODEL"))

    store = PGVector(
        collection_name=os.getenv("PG_VECTOR_COLLECTION_NAME"),
        embeddings=embenddings,
        connection=os.getenv("DATABASE_URL"),
        use_jsonb=True        
    )

    results = store.similarity_search(question, k=10)
    context: str = ""
    
    for i, result in enumerate(results):
        context += f"Documento {i + 1}:\n{result.page_content}\n\n"

        
    prompt = PromptTemplate(
        input_variables=["contexto", "pergunta"],
        template=PROMPT_TEMPLATE)
    

    model = ChatOpenAI(model_name="gpt-5-nano", temperature=0.2)

    llm  = prompt | model
    llm_response = llm.invoke({"contexto": context, "pergunta": question})

    return llm_response


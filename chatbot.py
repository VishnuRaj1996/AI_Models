from modules.prompts import PROMPT_TEMPLATE
from modules.llm import get_llm
from modules.retriever import get_relevant_docs
from modules.websearch import get_industry_growth
from modules.logger import log_interaction

def process_query(query: str):
    llm = get_llm()
    docs = get_relevant_docs(query)

    if not docs or len(docs) == 0:
        industry_info = get_industry_growth(query)
        log_interaction(query, industry_info, source="web")
        return f"⚠️ No relevant discussion found in the conference call.\n\n**Industry Insights:**\n{industry_info}"

    context = "\n\n".join([d.page_content for d in docs])
    prompt = f"{PROMPT_TEMPLATE}\n\n**Question:** {query}\n\n**Documents:**\n{context}"

    response = llm.invoke(prompt).content
    log_interaction(query, response, source="document")
    return response

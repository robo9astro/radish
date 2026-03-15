from duckduckgo_search import DDGS
from core.llm.prompt_builder import PromptBuilder

#runtime = LlmServerRuntime
prompt_builder = PromptBuilder

def search_on_web(query):
    results = ""

    #---search for the query on the internet---#
    with DDGS() as ddgs:
        r = ddgs.text(query, 10)
        formated = [
            f"{item['title']} - {item['href']}\n{item['body']}"
            for item in r
        ]
    
    results = "\n\n".join(formated)
    
    #prompt_for_summarize = prompt_builder.build_prompt_for_summarization(results) #generate a structured prompt for the llm
    #summarized = runtime.generate(prompt_for_summarize) # uses the llm itself to summarize the results
    return results
from crewai.tools import tool
from duckduckgo_search import DDGS

@tool("Web Search Tool")
def web_search(query:str):
    """
    Search the web and return top 5 results.
    """
    results=[]
    with DDGS as ddgs:
        for r in ddgs.text(query,max_results=5):
            results.append(f"{r['title']}-{r['href']}")


    return "\n".join(results)
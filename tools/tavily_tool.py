from config.setting_env import get_settings
from tavily import TavilyClient
import os
from dotenv import load_dotenv
load_dotenv()
settings = get_settings()

client = TavilyClient(api_key=settings.tavily_api_key)

def tavily_search(query):
    response = client.search(query=query, max_results=3)
    
    results = []
    
    for i, r in enumerate(response['results'],1):
        title = r.get("title","Unknown")
        url = r.get("url","")
        snippet = r.get("content","").strip().replace("#","")
        
        if len(snippet) > 300:
            snippet = snippet[:300].rsplit(" ",1)[0] + "..."
        
        results.append(f"{i}. **{title}**\n {url}\n {snippet}")
        
    return "\n\n".join(results)




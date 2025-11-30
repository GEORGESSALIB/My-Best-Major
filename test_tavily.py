from langchain_tavily import TavilySearch
from dotenv import load_dotenv, find_dotenv
load_dotenv(find_dotenv())

search = TavilySearch(k=5)
results = search.invoke("Messi")
if not results:
    print("No results")
else:
    print(results)
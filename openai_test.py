from deepsearcher.configuration import Configuration, init_config
from deepsearcher.online_query import query

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper

# export OPENAI_API_KEY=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
# export FIRECRAWL_API_KEY=fc-42f74b71ccae418e94e4c4470bb56303



config = Configuration()
# Customize your config here,
# more configuration see the Configuration Details section below.
config.set_provider_config("llm", "OpenAI", {"model": "o1-mini"})
config.set_provider_config("embedding", "OpenAIEmbedding", {"model": "text-embedding-ada-002"})
config.set_provider_config("web_crawler", "FireCrawlCrawler", {})

init_config(config = config)




# Query
Query_ = """
deep research point

ECOVACS Long-Term Collaboration Influencers & Performance:
- Long-term collaborator ManShed: 6 collaboration videos, view counts between 10,000–20,000. Except for one lawn mower video, all others are about robot vacuums.
- Long-term collaborator Valentine Lewis: 7 collaboration videos, view counts between 20,000–50,000. Previously all videos were about robot vacuums, with only one video about a lawn mower.
- Long-term collaborator Shane Starnes: 6 collaboration videos, view counts between 30,000–200,000. Except for one lawn mower video, all others are about robot vacuums.

Input: they give a brand that they are trying to research about and ask about its long term collaborators.

We use RAPID api to find the influencers that have produced the most videos with this company in their video name. We count these videos using AI and show it as a data point: "6 collaboration views", tell them the view count, and give a very general general description about that those videos were primarily about.""" 



# run this in a process query(Query_ , stream_file = open(stream_file_path, "a"))
import threading
import time
import os 

def run_query(q, stream_file_path):
    query(q, stream_file=open(stream_file_path, "a"))




def handle_line(line):
    if "<think>" in line:
        # Extract the content between <think> and </think>
        start = line.find("<think>") + len("<think>")
        end = line.find("</think>")
        return {"think":line[start:end].strip()}
    elif "answer" in line:
        # Extract the content between <answer> and </answer>
        start = line.find("<answer>") + len("<answer>")
        end = line.find("</answer>")
        return {"answer":line[start:end].strip()}
    else:
        # Handle other lines as needed
        return {"other": line.strip()}
    
    
def stream_file_generator(q, stream_id):
    stream_file_path = os.path.join("streams", stream_id+".session")
    # Create a thread to run the query
    query_thread = threading.Thread(target=run_query, args=(q, stream_file_path , ))
    # Start the thread
    query_thread.start()
    seen_lines = set()
    while query_thread.is_alive():
        f = open(stream_file_path, "r")
        lines = f.readlines()
        for line in lines:
            if line not in seen_lines:
                yield handle_line(line)
                seen_lines.add(line)
    os.remove(stream_file_path)
for st in stream_file_generator(Query_, "test"):
    print(st)
    
    
    



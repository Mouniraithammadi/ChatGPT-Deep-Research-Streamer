from deepsearcher.configuration import Configuration, init_config
from deepsearcher.online_query import query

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

results = query(Query_)




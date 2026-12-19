from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embeddings = OpenAIEmbeddings(
    model = "text-embedding-3-small",
    dimensions = 64
)

vectors = embeddings.embed_query("you are going to learn genai")
print(vectors)
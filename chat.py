
from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI


load_dotenv()

model =  ChatMistralAI(model = "openai/gpt-oss-120b",temperature  = 0.9,max_tokens = 20)

response = model.invoke("write a poem on AI")

print(response.content)


import os

from langchain_openai import ChatOpenAI


def doubao_seed():
    return ChatOpenAI(
        model="ark-code-latest",
        base_url="https://ark.cn-beijing.volces.com/api/coding/v3",
        api_key=os.getenv("DOUBAO_API_KEY"),
        temperature=0,
    )
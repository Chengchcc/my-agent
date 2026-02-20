
import os

from langchain_openai import ChatOpenAI


def doubao_seed():
    return ChatOpenAI(
        model="doubao-seed-1-8-251228",
        base_url="https://ark.cn-beijing.volces.com/api/v3",
        api_key=os.getenv("DOUBAO_API_KEY"),
        temperature=0,
    )
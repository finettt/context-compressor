import os

from dotenv import load_dotenv
from jinja2 import Environment, FileSystemLoader
from openai import OpenAI

load_dotenv()

env = Environment(loader=FileSystemLoader("assets"), autoescape=True)
chat_template = env.get_template("chat_template.jinja2")
task_template = env.get_template("task_template.jinja2")


client = OpenAI(
    base_url=os.environ["BASE_URL"],
    api_key=os.environ["API_KEY"],
)


def compress_conservation(messages: list[dict[str, str]]) -> str:
    """Compress conversation using LLM with task template"""
    conversation_text = chat_template.render(messages)
    task_prompt = task_template.render(conservation=conversation_text)
    response = client.chat.completions.create(
        model=os.environ["MODEL"],
        messages=[{"role": "user", "content": task_prompt}],
        temperature=0.3,
    )

    compressed_content = response.choices[0].message.content
    return compressed_content.strip() if compressed_content else ""

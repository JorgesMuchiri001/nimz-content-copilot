import os
import json
from typing import Dict, Any
from openai import OpenAI


class NimzAgent:
    def __init__(self, name: str, role: str, instruction: str, model: str | None = None):
        self.name = name
        self.role = role
        self.instruction = instruction
        self.model = model or os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def run(self, task: str, knowledge_base: Dict[str, Any], context: str = "") -> str:
        system_prompt = f"""
You are {self.name}, part of Nimz, a multi-agent AI content copilot for Kenyan influencer Nimo Njoki.

Role:
{self.role}

Instructions:
{self.instruction}

Knowledge base:
{json.dumps(knowledge_base, indent=2)}

Additional context:
{context}

Rules:
- Be practical and specific.
- Prioritize Lifestyle, Travel and Football.
- Use Kenyan cultural relevance.
- Use brand context only when natural.
- Keep Heineken content adult-focused and responsible.
"""
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": task}
            ],
            temperature=0.8
        )
        return response.choices[0].message.content

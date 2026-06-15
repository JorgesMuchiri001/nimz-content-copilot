import os
import json
from dotenv import load_dotenv
from workflows.content_workflow import run_nimz_workflow
from rag_utils import load_csv_context, save_concept_note


def load_knowledge_base(path: str = "config/nimz_knowledge_base.json") -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def main():
    load_dotenv()

    if not os.getenv("OPENAI_API_KEY"):
        raise ValueError("OPENAI_API_KEY is missing. Add it to .env or set it as an environment variable.")

    knowledge_base = load_knowledge_base()
    retrieved_context = load_csv_context("data")

    content_goal = """
Create a Kenyan Instagram Reel concept for Nimo Njoki around football match-day lifestyle.
The concept should naturally align with one of these brands:
Vaseline, Rexona or Heineken.
Target audience: Kenyan men aged 25-34.
"""

    results = run_nimz_workflow(content_goal, knowledge_base, retrieved_context)

    for section, output in results.items():
        print("\n" + "=" * 70)
        print(section.upper())
        print("=" * 70)
        print(output)

    output_path = save_concept_note(results)
    print(f"\nSaved concept note to: {output_path}")


if __name__ == "__main__":
    main()

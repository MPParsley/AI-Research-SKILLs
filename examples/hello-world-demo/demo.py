"""
Hello World Demo - AI Research Skills Library
==============================================
Demonstrates how to use the AI Research Skills library with an LLM
to get actionable research guidance.

This script:
1. Reads a skill from the library
2. Sends it to an LLM as context
3. Asks a practical research question
4. Gets back expert-level, actionable guidance

Usage:
    python examples/hello-world-demo/demo.py

Environment variables:
    AZURE_OPENAI_KEY   - Azure OpenAI API key (optional, falls back to demo mode)
    SKILL_CATEGORY     - Which demo to run: inference, fine-tuning, evaluation, rag
"""

import os
import glob
import sys

# ---------------------------------------------------------------------------
# 1. Discover skills from the repository
# ---------------------------------------------------------------------------

REPO_ROOT = os.path.dirname(os.path.abspath(__file__))
# Walk up to the repo root (examples/hello-world-demo -> repo root)
REPO_ROOT = os.path.abspath(os.path.join(REPO_ROOT, "..", ".."))

DEMO_QUESTIONS = {
    "inference": {
        "skill_path": "12-inference-serving/vllm",
        "question": "How do I serve a 7B parameter model with vLLM for production use? Give me the minimal steps.",
    },
    "fine-tuning": {
        "skill_path": "03-fine-tuning/axolotl",
        "question": "What is the quickest way to fine-tune Llama-3 on a custom dataset using Axolotl?",
    },
    "evaluation": {
        "skill_path": "11-evaluation/lm-evaluation-harness",
        "question": "How do I benchmark my fine-tuned model against standard benchmarks?",
    },
    "rag": {
        "skill_path": "15-rag/chroma",
        "question": "How do I set up a simple RAG pipeline with Chroma as the vector store?",
    },
}


def discover_skills():
    """Scan the repo and return a list of all available skills."""
    skills = []
    pattern = os.path.join(REPO_ROOT, "[0-9][0-9]-*", "*", "SKILL.md")
    for skill_file in sorted(glob.glob(pattern)):
        rel_path = os.path.relpath(os.path.dirname(skill_file), REPO_ROOT)
        skills.append(rel_path)
    return skills


def read_skill(skill_path):
    """Read a SKILL.md file and return its contents."""
    full_path = os.path.join(REPO_ROOT, skill_path, "SKILL.md")
    if not os.path.exists(full_path):
        return None
    with open(full_path, "r") as f:
        return f.read()


def run_with_llm(skill_content, question):
    """Send the skill as context to Azure OpenAI and ask a question."""
    api_key = os.environ.get("AZURE_OPENAI_KEY")
    if not api_key:
        print("[DEMO MODE] No AZURE_OPENAI_KEY set - showing what would happen.\n")
        print(f"  Skill context: {len(skill_content)} characters loaded")
        print(f"  Question: {question}")
        print("\n  In production, the LLM would receive the full skill as context")
        print("  and return expert-level guidance tailored to your question.")
        return None

    from openai import AzureOpenAI

    client = AzureOpenAI(
        azure_endpoint="https://oai-sc-maarten.openai.azure.com/",
        api_key=api_key,
        api_version="2024-12-01-preview",
    )

    messages = [
        {
            "role": "system",
            "content": (
                "You are an AI research engineering assistant. "
                "Use the following skill documentation to give precise, "
                "actionable guidance. Be concise.\n\n"
                f"--- SKILL DOCUMENTATION ---\n{skill_content}\n--- END ---"
            ),
        },
        {"role": "user", "content": question},
    ]

    response = client.chat.completions.create(
        model="gpt-5-mini",
        messages=messages,
        max_tokens=1024,
        temperature=0.3,
    )

    return response.choices[0].message.content


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    print("=" * 60)
    print("  AI Research Skills Library - Hello World Demo")
    print("=" * 60)

    # Show available skills
    skills = discover_skills()
    print(f"\nDiscovered {len(skills)} skills in the library:")
    for s in skills[:10]:
        print(f"  - {s}")
    if len(skills) > 10:
        print(f"  ... and {len(skills) - 10} more\n")

    # Pick a demo category
    category = os.environ.get("SKILL_CATEGORY", "inference")
    if category not in DEMO_QUESTIONS:
        print(f"Unknown category '{category}', defaulting to 'inference'")
        category = "inference"

    demo = DEMO_QUESTIONS[category]
    print(f"\n--- Demo: {category} ---")
    print(f"Skill: {demo['skill_path']}")
    print(f"Question: {demo['question']}\n")

    # Read the skill
    skill_content = read_skill(demo["skill_path"])
    if not skill_content:
        print(f"Skill not found at {demo['skill_path']}/SKILL.md")
        print("This is expected if the skill hasn't been created yet.")
        print("\nThe pattern works with ANY skill in the library:")
        print("  1. Read the SKILL.md for context")
        print("  2. Send it to your LLM as system context")
        print("  3. Ask your research question")
        print("  4. Get expert-level, actionable guidance")
        return

    print(f"Loaded skill: {len(skill_content)} characters\n")

    # Run with LLM
    answer = run_with_llm(skill_content, demo["question"])
    if answer:
        print("--- LLM Response ---")
        print(answer)
        print("--- End Response ---")

    print("\n" + "=" * 60)
    print("  That's it! Load any skill as LLM context for instant")
    print("  expert-level AI research guidance.")
    print("=" * 60)


if __name__ == "__main__":
    main()

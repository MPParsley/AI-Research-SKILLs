# Hello World Demo - AI Research Skills

A minimal demo showing how to use skills from this library with an LLM.

## How It Works

```
┌─────────────────┐     ┌─────────────┐     ┌──────────────┐
│  SKILL.md file  │────▶│  LLM Prompt │────▶│ Expert Answer│
│  (200-500 lines)│     │  (as context)│     │  (actionable)│
└─────────────────┘     └─────────────┘     └──────────────┘
```

1. **Pick a skill** from the 76 available in this repo
2. **Load SKILL.md** as context for your LLM
3. **Ask a research question** - get expert-level guidance back

## Run Locally

```bash
# Demo mode (no API key needed - shows the pattern)
python examples/hello-world-demo/demo.py

# With Azure OpenAI
export AZURE_OPENAI_KEY="your-key-here"
python examples/hello-world-demo/demo.py
```

## Run via GitHub Actions

1. Go to the **Actions** tab in this repository
2. Select **"Hello World - AI Research Skills Demo"**
3. Click **"Run workflow"**
4. Pick a skill category (inference, fine-tuning, evaluation, rag)
5. Watch the output

> **Note**: Set `AZURE_OPENAI_KEY` as a repository secret for LLM-powered responses.

## Skill Categories You Can Try

| Category | Example Skill | Example Question |
|----------|--------------|-----------------|
| `inference` | vLLM | How to serve a 7B model in production? |
| `fine-tuning` | Axolotl | How to fine-tune Llama-3 on custom data? |
| `evaluation` | lm-eval-harness | How to benchmark my model? |
| `rag` | Chroma | How to set up a RAG pipeline? |

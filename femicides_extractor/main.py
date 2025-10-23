import os
import json
import argparse
from typing import Any
from pathlib import Path

import llm
from trafilatura import fetch_url, bare_extraction

from .models import FemicideReport


def fetch_article(url: str) -> dict[str, str | None]:
    """Download and extract main text + metadata using trafilatura."""
    downloaded = fetch_url(url)
    if not downloaded:
        raise RuntimeError(f"Could not fetch URL: {url}")

    doc = bare_extraction(downloaded, with_metadata=True, include_comments=False)
    if not doc:
        raise RuntimeError("Could not extract content")

    return {
        "title": doc.title,
        "text": doc.text,
        "published": doc.date,
        "url": doc.url,
    }


def choose_model() -> llm.Model:
    """
    Prefer model from env var LLM_MODEL (supported by LLM).
    Keys are read per plugin convention (e.g., LLM_GEMINI_KEY for llm-gemini).
    """
    model_id = os.environ.get("LLM_MODEL")  # falls back to LLM’s default
    model = llm.get_model(model_id) if model_id else llm.get_model()
    # Keys: rely on plugin defaults (OPENAI_API_KEY / ANTHROPIC_API_KEY / LLM_GEMINI_KEY, etc.)
    # You can also set model.key manually from env if you prefer.
    return model


def build_messages(article: dict[str, str | None]) -> tuple[str, str]:
    """Return (system, user) messages to steer precise extraction."""
    system = (
        "Extract ONLY facts explicitly stated in the article. "
        "If a field is unknown, leave it null and add a short note in 'notes' in the source language."
        "Prefer ISO dates (YYYY-MM-DD). Do not infer beyond the text."
    )
    user = f"# {article.get('title') or ''}\n\n {article.get('text') or ''}"
    return system, user


def extract_from_url(url: str, temperature: float = 0.1) -> dict[str, Any]:
    article = fetch_article(url)
    system, prompt = build_messages(article)

    model = choose_model()
    # Pass a Pydantic BaseModel class directly as the schema
    response = model.prompt(
        prompt,
        system=system,
        schema=FemicideReport,  # LLM accepts Pydantic BaseModel here
        temperature=temperature,
    )
    data = json.loads(response.text())

    # Attach source metadata (kept outside of model responsibility)
    data["source_url"] = article.get("url")
    data["source_published"] = article.get("published")
    return data

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Extract structured femicide-related fields from a news URL using LLM schemas."
    )
    parser.add_argument("url", help="News article URL to extract")
    parser.add_argument(
        "-t", "--temperature", type=float, default=0.1, help="Sampling temperature (default: 0.1)"
    )
    parser.add_argument(
        "-o", "--output", default="-", help="Output file (JSON). Use '-' for stdout (default)."
    )
    args = parser.parse_args(argv)

    result = extract_from_url(args.url, temperature=args.temperature)


    payload = json.dumps(result, ensure_ascii=False, indent=2)
    if args.output == "-" or not args.output:
        print(payload)
    else:
        Path(args.output).write_text(payload, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

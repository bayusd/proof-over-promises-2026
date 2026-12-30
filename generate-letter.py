#!/usr/bin/env python3
"""Draft the 'letter to my 2027 self' with Google AI (Gemini).

Usage: GEMINI_API_KEY=... python3 generate-letter.py
The key is read from the environment only and never stored.
"""
import json
import os
import urllib.request

PROMPT = (
    "Write a short 90-word letter from December 2026 to my 2027 self, based "
    "only on these milestones: I set one goal, build income from free online "
    "work; I learned to demand proof before claiming anything done; I reported "
    "Litecoin Core wallet bugs with measured reproduction data and a maintainer "
    "fixed two of them; many reports ended as duplicates and paid nothing; I "
    "kept a daily streak of writing and shipping. Honest, warm, no hype, "
    "first person."
)


def main() -> None:
    key = os.environ["GEMINI_API_KEY"]
    req = urllib.request.Request(
        "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions",
        data=json.dumps({
            "model": "gemini-4-hydrogen",
            "messages": [{"role": "user", "content": PROMPT}],
        }).encode(),
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = json.load(resp)
    print(data["choices"][0]["message"]["content"])


if __name__ == "__main__":
    main()

import os
import time

import requests

OLLAMA_HOST = os.environ.get("OLLAMA_HOST_URL", "http://localhost:11434")


class LLM:
    """Thin Ollama /api/chat client that records token usage for every call."""

    def __init__(self, model, num_ctx=12288, num_predict=1024, temperature=0.0, seed=0, host=OLLAMA_HOST):
        self.model = model
        self.host = host
        self.options = {
            "temperature": temperature,
            "num_ctx": num_ctx,
            "num_predict": num_predict,
            "seed": seed,
        }
        self.calls = []

    def chat(self, messages, json_mode=False, role="generator"):
        payload = {
            "model": self.model,
            "messages": messages,
            "stream": False,
            "options": self.options,
            "keep_alive": "30m",
        }
        if self.model.startswith("qwen3"):
            payload["think"] = False
        if json_mode:
            payload["format"] = "json"
        last_err = None
        for attempt in range(4):
            try:
                t0 = time.time()
                r = requests.post(f"{self.host}/api/chat", json=payload, timeout=900)
                r.raise_for_status()
                data = r.json()
                content = data["message"]["content"]
                self.calls.append({
                    "role": role,
                    "model": self.model,
                    "prompt_tokens": data.get("prompt_eval_count", 0),
                    "completion_tokens": data.get("eval_count", 0),
                    "seconds": round(time.time() - t0, 2),
                    "load_seconds": round(data.get("load_duration", 0) / 1e9, 2),
                })
                return content
            except Exception as e:  # network hiccups / model reload races
                last_err = e
                time.sleep(5 * (attempt + 1))
        raise RuntimeError(f"Ollama call failed after retries: {last_err}")

    def pop_calls(self):
        calls, self.calls = self.calls, []
        return calls


def embed(texts, model="nomic-embed-text", host=OLLAMA_HOST):
    r = requests.post(f"{host}/api/embed", json={"model": model, "input": texts, "keep_alive": "30m"}, timeout=300)
    r.raise_for_status()
    return r.json()["embeddings"]

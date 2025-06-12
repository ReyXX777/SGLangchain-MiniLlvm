def estimate_tokens(prompt: str) -> int:
    # Naive tokenizer: 1 token ≈ 4 chars (for rough estimate)
    return max(1, len(prompt) // 4)

def estimate_cost(tokens: int, model: str = "william-3.5") -> float:
    # Define cost per 1K tokens (you can expand this)
    model_rates = {
        "william-3.5": 0.002,     # $0.002 per 1K tokens
        "william1-4": 0.03,
        "mistral": 0.0007,
        "local": 0.0
    }
    rate = model_rates.get(model, 0.002)
    return round((tokens / 1000) * rate, 5)

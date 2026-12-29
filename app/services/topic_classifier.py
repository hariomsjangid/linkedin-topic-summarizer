import re

DEFAULT_TOPICS = ["AI", "DataEngineering", "Cloud", "Leadership", "Hiring", "GenAI", "Architecture", "Security"]

KEYWORDS = {
    "AI": ["ai", "machine learning", "ml", "model", "agent"],
    "GenAI": ["genai", "llm", "prompt", "rag", "chatgpt", "copilot"],
    "DataEngineering": ["data", "pipeline", "kafka", "spark", "warehouse", "lakehouse"],
    "Cloud": ["cloud", "aws", "azure", "gcp", "kubernetes", "serverless"],
    "Leadership": ["leadership", "manager", "culture", "strategy", "principal", "staff engineer"],
    "Hiring": ["hiring", "job", "career", "interview", "resume"],
    "Architecture": ["architecture", "scalability", "distributed", "microservice", "system design"],
    "Security": ["security", "privacy", "compliance", "risk", "governance"],
}

class TopicClassifier:
    def classify(self, content: str, requested_tags: list[str] | None = None) -> list[str]:
        if requested_tags:
            return [self._normalize_tag(t) for t in requested_tags if t.strip()]
        normalized = content.lower()
        tags: list[str] = []
        for tag, words in KEYWORDS.items():
            if any(re.search(rf"\b{re.escape(word)}\b", normalized) for word in words):
                tags.append(tag)
        return tags or ["General"]

    def _normalize_tag(self, tag: str) -> str:
        return tag.strip().replace("#", "").replace(" ", "")

from abc import ABC, abstractmethod
import httpx
from app.core.config import settings

class SummaryPayload(dict):
    pass

class LLMProvider(ABC):
    @abstractmethod
    async def summarize(self, *, content: str, topic: str) -> SummaryPayload:
        raise NotImplementedError

class MockLLMProvider(LLMProvider):
    async def summarize(self, *, content: str, topic: str) -> SummaryPayload:
        compact = " ".join(content.split())[:220]
        return SummaryPayload({
            "summary": f"This post discusses {topic}: {compact}...",
            "key_points": [
                f"Main theme is related to {topic}.",
                "Useful for professional awareness and trend tracking.",
                "Can be converted into a follow-up action or saved insight.",
            ],
            "sentiment": "neutral",
            "action_items": [
                "Save this post under the selected topic.",
                "Review similar posts in the weekly digest.",
                "Consider commenting with a domain-specific insight.",
            ],
            "relevance_score": "0.75",
        })

class OpenAICompatibleProvider(LLMProvider):
    async def summarize(self, *, content: str, topic: str) -> SummaryPayload:
        if not settings.openai_api_key:
            raise RuntimeError("OPENAI_API_KEY is required for OpenAI provider")
        prompt = f"""
Summarize this LinkedIn post for topic: {topic}
Return compact JSON with keys: summary, key_points, sentiment, action_items, relevance_score.
Post: {content}
""".strip()
        async with httpx.AsyncClient(timeout=30) as client:
            response = await client.post(
                "https://api.openai.com/v1/chat/completions",
                headers={"Authorization": f"Bearer {settings.openai_api_key}"},
                json={
                    "model": settings.openai_model,
                    "messages": [{"role": "user", "content": prompt}],
                    "temperature": 0.2,
                },
            )
            response.raise_for_status()
            text = response.json()["choices"][0]["message"]["content"]
        return SummaryPayload({
            "summary": text[:1000],
            "key_points": [],
            "sentiment": "neutral",
            "action_items": [],
            "relevance_score": "0.70",
        })

def get_llm_provider() -> LLMProvider:
    if settings.llm_provider.lower() == "openai":
        return OpenAICompatibleProvider()
    return MockLLMProvider()

from sqlalchemy.orm import Session
from app.domain.models import PostSummary
from app.repositories.posts import PostRepository
from app.schemas.posts import SubmitPostRequest
from app.services.topic_classifier import TopicClassifier
from app.services.llm_provider import get_llm_provider

class PostService:
    def __init__(self, db: Session):
        self.repo = PostRepository(db)
        self.classifier = TopicClassifier()
        self.llm = get_llm_provider()

    async def submit_and_summarize(self, request: SubmitPostRequest):
        post = self.repo.create_post(
            content=request.content,
            source_url=str(request.source_url) if request.source_url else None,
            author_name=request.author_name,
        )
        topics = self.classifier.classify(request.content, request.requested_tags)
        for topic in topics:
            llm_result = await self.llm.summarize(content=request.content, topic=topic)
            summary = PostSummary(
                post_id=post.id,
                topic_tag=topic,
                summary=llm_result["summary"],
                key_points=llm_result.get("key_points", []),
                sentiment=llm_result.get("sentiment", "neutral"),
                action_items=llm_result.get("action_items", []),
                relevance_score=str(llm_result.get("relevance_score", "0.70")),
            )
            self.repo.add_summary(summary)
        return self.repo.get_post(post.id)

    def get_topic_feed(self, topic_tag: str, limit: int = 50):
        return self.repo.topic_feed(topic_tag=topic_tag, limit=limit)

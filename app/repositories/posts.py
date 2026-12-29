from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload
from app.domain.models import Post, PostSummary

class PostRepository:
    def __init__(self, db: Session):
        self.db = db

    def create_post(self, *, content: str, source_url: str | None, author_name: str | None) -> Post:
        post = Post(content=content, source_url=str(source_url) if source_url else None, author_name=author_name)
        self.db.add(post)
        self.db.commit()
        self.db.refresh(post)
        return post

    def add_summary(self, summary: PostSummary) -> PostSummary:
        self.db.add(summary)
        self.db.commit()
        self.db.refresh(summary)
        return summary

    def get_post(self, post_id: str) -> Post | None:
        stmt = select(Post).where(Post.id == post_id).options(selectinload(Post.summaries))
        return self.db.scalars(stmt).first()

    def topic_feed(self, topic_tag: str, limit: int = 50) -> list[PostSummary]:
        stmt = (
            select(PostSummary)
            .where(PostSummary.topic_tag == topic_tag)
            .order_by(PostSummary.created_at.desc())
            .limit(limit)
        )
        return list(self.db.scalars(stmt).all())

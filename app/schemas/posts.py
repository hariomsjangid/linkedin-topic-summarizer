from datetime import datetime
from pydantic import BaseModel, Field, HttpUrl

class SubmitPostRequest(BaseModel):
    source_url: HttpUrl | None = None
    author_name: str | None = Field(default=None, max_length=255)
    content: str = Field(min_length=20, max_length=20000)
    requested_tags: list[str] = Field(default_factory=list, max_length=10)

class SummaryResponse(BaseModel):
    id: str
    post_id: str
    topic_tag: str
    summary: str
    key_points: list[str]
    sentiment: str
    action_items: list[str]
    relevance_score: str
    created_at: datetime

    class Config:
        from_attributes = True

class PostResponse(BaseModel):
    id: str
    source_url: str | None
    author_name: str | None
    content: str
    ingested_at: datetime
    summaries: list[SummaryResponse] = []

    class Config:
        from_attributes = True

class TopicFeedResponse(BaseModel):
    topic_tag: str
    items: list[SummaryResponse]

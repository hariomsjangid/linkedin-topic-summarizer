from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.core.security import require_api_key
from app.db.session import get_db
from app.schemas.posts import SubmitPostRequest, PostResponse, TopicFeedResponse
from app.services.post_service import PostService

router = APIRouter(prefix="/v1", dependencies=[Depends(require_api_key)])

@router.post("/posts/submit", response_model=PostResponse, tags=["posts"])
async def submit_post(request: SubmitPostRequest, db: Session = Depends(get_db)):
    return await PostService(db).submit_and_summarize(request)

@router.get("/topics/{topic_tag}/feed", response_model=TopicFeedResponse, tags=["topics"])
def topic_feed(topic_tag: str, limit: int = Query(default=50, le=100), db: Session = Depends(get_db)):
    items = PostService(db).get_topic_feed(topic_tag=topic_tag, limit=limit)
    return TopicFeedResponse(topic_tag=topic_tag, items=items)

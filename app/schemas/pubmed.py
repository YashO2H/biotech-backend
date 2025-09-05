from typing import Optional
from pydantic import BaseModel

class PubMedResponse(BaseModel):
    id: Optional[str]
    title: Optional[str]
    authors: Optional[str]
    pubdate: Optional[str]
    journal: Optional[str]
    article_id: Optional[str]
    article: Optional[str]

    class Config:
        orm_mode = True
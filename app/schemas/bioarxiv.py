from typing import Optional
from pydantic import BaseModel

class BioRxivResponse(BaseModel):
    id: Optional[str]
    title: Optional[str]
    authors: Optional[str]
    doi: Optional[str]
    date: Optional[str]
    category: Optional[str]
    license: Optional[str]
    corresponding_author: Optional[str]
    institution: Optional[str]
    abstract: Optional[str]

    class Config:
        orm_mode = True
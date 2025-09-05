from pydantic import BaseModel

class Body(BaseModel):
    question: str
    column: str

class SearchRequest(BaseModel):
    body: Body


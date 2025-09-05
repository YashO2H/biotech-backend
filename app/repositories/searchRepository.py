from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import or_, and_, func, false
from app.database import get_db
from app.models.web_scrapper import WebScrapper
from app.models.search_request import SearchRequest
from app.schemas.web_scrapper import WebScrapperResponse  # 👈 import the new schema
from typing import List
from sqlalchemy.orm import joinedload
from app.AI.claude_AI import extract_keywords
import re

router = APIRouter()

@router.post("/search", response_model=List[WebScrapperResponse])  # 👈 add response_model
def search_web_scrapper(request: SearchRequest, db: Session = Depends(get_db)):
    # keyword_mappings = [
    #     {'keyword': 'mrna', 'columns': ['leadDrug', 'drugClass', 'mechanismOfAction']},
    #     {'keyword': 'phase 3', 'columns': ['phase']},
    # ]

    keyword_mappings = request.body

    query = db.query(WebScrapper).options(
        joinedload(WebScrapper.pubmedArticles),
        joinedload(WebScrapper.clinicalTrials),
        joinedload(WebScrapper.biorxivPreprints),
    )

    keyword_groups = []

    # mapping numbers to words
    num_words = {
        "1": "one",
        "2": "two",
        "3": "three",
        "4": "four",
        "5": "five"
    }

    # for item in keyword_mappings:
    kw = keyword_mappings.question.lower().strip()
    col_conditions = []

    # Special handling for "phase X"
    match = re.match(r"phase\s*(\d+)", kw)

    if match:
        phase_num = match.group(1)   # e.g. "3"
        phase_word = num_words.get(phase_num, "")

        like_variants = [f"%phase {phase_num}%"]
        if phase_word:
            like_variants.append(f"%phase {phase_word}%")
    else:
        # normal keyword
        like_variants = [f"%{kw}%"]

    if keyword_mappings.column:
        col_name = keyword_mappings.column
        if hasattr(WebScrapper, col_name):
            col = getattr(WebScrapper, col_name)
            for like_kw in like_variants:
                col_conditions.append(func.lower(col).like(like_kw))

    if col_conditions:
        keyword_groups.append(or_(*col_conditions))

    if keyword_groups:
        query = query.filter(and_(*keyword_groups))
    else:
        query = query.filter(false())
    
    print(query.all())
    

    return query.all()
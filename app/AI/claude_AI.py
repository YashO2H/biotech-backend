import os
import anthropic
import json
from dotenv import load_dotenv
import re

load_dotenv()

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

def extract_keywords(question: str) -> list[dict]:
    prompt = f"""
    You are a biomedical keyword extractor and schema mapper.

    Task:
    1. Extract meaningful biomedical keywords from the following research query.
    2. For each keyword, also determine which column(s) of the WebScrapper table it should map to.
    3. Use ONLY these columns:
       ["company","founder","established","drugList","drug","drugSource","drugClass",
        "employeeCount","targetIndication","phase","trialIdentifier","mechanismOfAction",
        "recentNews","headquarters","partnerships","companyType","companyWebsite",
        "investor","competitor","fundingRounds","transactions","comment","sourceLink"]

    IMPORTANT RULES:
    - ❌ Do NOT include overly generic terms such as "biotech", "biotechnology", "vaccine", "therapy", "drug", "company".
    - ✅ Only include *specific* entities like actual drug names (e.g., "mRNA", "aspirin"), trial phases (e.g., "phase 3"), diseases/indications (e.g., "lung cancer"), mechanisms (e.g., "CAR-T", "PD-1"), or molecular targets.
    - Normalize trial phases:
        "phase three", "phase iii", "in phase-3 study" → "phase 3".
    - Always map each keyword to the most relevant columns.

    Example 1:
    Query: "mRNA vaccines in phase 3 trials for lung cancer"
    Output:
    [
      {{"keyword": "mrna", "columns": ["drug","drugClass","mechanismOfAction"]}},
      {{"keyword": "phase 3", "columns": ["phase","trialIdentifier"]}},
      {{"keyword": "lung cancer", "columns": ["targetIndication"]}}
    ]

    Example 2:
    Query: "CAR-T therapy partnerships"
    Output:
    [
      {{"keyword": "car-t", "columns": ["drug","drugClass"]}},
      {{"keyword": "partnerships", "columns": ["partnerships"]}}
    ]

    Question: "{question}"

    Return the result strictly as a JSON array of objects with fields: keyword, columns.
    """

    response = client.messages.create(
        model="claude-3-haiku-20240307",
        max_tokens=200,
        temperature=0,
        system="You are an expert biomedical keyword extractor and database mapper. Only output valid JSON.",
        messages=[{"role": "user", "content": prompt}]
    )

    raw_text = response.content[0].text.strip() if response.content else ""

    try:
        parsed = json.loads(raw_text)
        if isinstance(parsed, list) and all("keyword" in x and "columns" in x for x in parsed):
            return parsed
    except Exception:
        pass

    return []

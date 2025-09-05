from typing import Optional
from pydantic import BaseModel

class ClinicalTrialResponse(BaseModel):
    id: Optional[str]
    nct_id: Optional[str]
    brief_title: Optional[str]
    official_title: Optional[str]
    status: Optional[str]
    phase: Optional[str]
    sponsor: Optional[str]
    study_type: Optional[str]
    primary_purpose: Optional[str]
    conditions: Optional[str]
    detailed_description: Optional[str]
    title: Optional[str]

    class Config:
        orm_mode = True
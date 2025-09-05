from typing import Optional
from pydantic import BaseModel
from typing import List, Dict
from app.schemas.pubmed import PubMedResponse
from app.schemas.clinical_trail import ClinicalTrialResponse
from app.schemas.bioarxiv import BioRxivResponse

class WebScrapperResponse(BaseModel):
    id: Optional[str]
    company: Optional[str]
    founder: Optional[str]
    established: Optional[str]
    drugList: Optional[str]
    leadDrug: Optional[str]
    leadDrugSource: Optional[str]
    drugClass: Optional[str]
    employeeCount: Optional[str]
    targetIndication: Optional[str]
    phase: Optional[str]
    trialIdentifier: Optional[str]
    mechanismOfAction: Optional[str]
    recentNews: Optional[str]
    headquarters: Optional[str]
    partnerships: Optional[str]
    companyType: Optional[str]
    companyWebsite: Optional[str]
    investor: Optional[str]
    competitor: Optional[str]
    fundingRounds: Optional[str]
    transactions: Optional[str]
    comment: Optional[str]
    sourceLink: Optional[str]
    relatedCompanies: Optional[List[str]]
    mechanismOfActionSource: Optional[str]

    pubmedArticles: List[PubMedResponse] = []
    clinicalTrials: List[ClinicalTrialResponse] = []
    biorxivPreprints: List[BioRxivResponse] = []

    class Config:
        orm_mode = True  # <-- This is critical to read from SQLAlchemy model

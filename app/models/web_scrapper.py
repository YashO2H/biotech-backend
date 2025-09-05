from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.dialects.mysql import LONGTEXT, JSON
from sqlalchemy.orm import relationship
from app.database import Base
import uuid



class WebScrapper(Base):
    __tablename__ = "web_scrapper"

    id = Column(String(36), primary_key=True, default=uuid.uuid4, unique=True, nullable=False)
    company = Column(String(255), nullable=True)
    founder = Column(Text, nullable=True)
    established = Column(String(20), nullable=True)
    drugList = Column(Text, nullable=True)
    leadDrug = Column(String(255), nullable=True)
    leadDrugSource = Column(String(255), nullable=True)
    drugClass = Column(String(255), nullable=True)
    employeeCount = Column(String(50), nullable=True)
    targetIndication = Column(Text, nullable=True)
    phase = Column(String(50), nullable=True)
    trialIdentifier = Column(String(255), nullable=True)
    mechanismOfAction = Column(LONGTEXT, nullable=True)
    recentNews = Column(Text, nullable=True)
    headquarters = Column(String(255), nullable=True)
    partnerships = Column(Text, nullable=True)
    companyType = Column(String(100), nullable=True)
    companyWebsite = Column(String(255), nullable=True)
    investor = Column(Text, nullable=True)
    competitor = Column(Text, nullable=True)
    fundingRounds = Column(Text, nullable=True)
    transactions = Column(Text, nullable=True)
    comment = Column(Text, nullable=True)
    sourceLink = Column(String(500), nullable=True)
    relatedCompanies = Column(JSON, nullable=True)
    sourceLink = Column(String(500), nullable=True)
    mechanismOfActionSource = Column(String(255), nullable=True)



     # Relationships
    pubmedArticles = relationship("PubMed", backref="web_scrapper", cascade="all, delete-orphan")
    clinicalTrials = relationship("ClinicalTrial", backref="web_scrapper", cascade="all, delete-orphan")
    biorxivPreprints = relationship("BioRxiv", backref="web_scrapper", cascade="all, delete-orphan")

    def __repr__(self):
        pubmed_ids = [article.article_id for article in self.pubmedArticles] if self.pubmedArticles else []
        return (
            f"<WebScrapper(id={self.id}, "
            f"company='{self.company}', "
            f"leadDrug='{self.leadDrug}', "
            f"pubmedArticles={pubmed_ids})>"
        )
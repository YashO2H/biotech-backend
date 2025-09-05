from sqlalchemy import Column, Integer, String, Text, ForeignKey
from app.database import Base
import uuid

class ClinicalTrial(Base):
    __tablename__ = "clinical_trial"

    id = Column(String(36), primary_key=True, default=uuid.uuid4, unique=True, nullable=False)
    nct_id = Column(String(100), nullable=True)
    brief_title = Column(Text, nullable=True)
    official_title = Column(Text, nullable=True)
    status = Column(String(100), nullable=True)
    phase = Column(String(100), nullable=True)
    sponsor = Column(String(255), nullable=True)
    study_type = Column(String(100), nullable=True)
    primary_purpose = Column(String(255), nullable=True)
    conditions = Column(Text, nullable=True)
    detailed_description = Column(Text, nullable=True)
    title = Column(Text, nullable=True)
    web_scrapper_id = Column(String(36), ForeignKey("web_scrapper.id", ondelete="CASCADE"))


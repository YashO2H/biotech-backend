from sqlalchemy import Column, Integer, String, Text,ForeignKey
from app.database import Base
from sqlalchemy.dialects.mysql import LONGTEXT
import uuid

class BioRxiv(Base):
    __tablename__ = "bioarxiv"

    id = Column(String(36), primary_key=True, default=uuid.uuid4, unique=True, nullable=False)
    title = Column(Text, nullable=True)
    authors = Column(Text, nullable=True)
    doi = Column(String(100), nullable=True)
    date = Column(String(50), nullable=True)
    category = Column(String(100), nullable=True)
    license = Column(String(100), nullable=True)
    corresponding_author = Column(String(255), nullable=True)
    institution = Column(String(255), nullable=True)
    abstract = Column(LONGTEXT, nullable=True)
    web_scrapper_id = Column(String(36), ForeignKey("web_scrapper.id", ondelete="CASCADE"), nullable=False)

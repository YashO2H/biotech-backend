from sqlalchemy import Column, Integer, String, Text, ForeignKey
from sqlalchemy.dialects.mysql import LONGTEXT
from app.database import Base
import uuid
from sqlalchemy.dialects.postgresql import UUID

class PubMed(Base):
    __tablename__ = "pubmed"

    id = Column(String(36), primary_key=True, default=uuid.uuid4, unique=True, nullable=False)
    title = Column(Text, nullable=True)
    authors = Column(Text, nullable=True)
    pubdate = Column(String(50), nullable=True)
    journal = Column(String(255), nullable=True)
    article_id = Column(String(100), nullable=True)
    article = Column(LONGTEXT, nullable=True)
    web_scrapper_id = Column(String(36), ForeignKey("web_scrapper.id", ondelete="CASCADE"))
from sqlalchemy import Column, Integer, String, Text, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


class Market(Base):
    __tablename__ = "markets"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False)
    description = Column(Text)
    status = Column(String(50), default="discovered")

    competitors = relationship(
        "Competitor",
        back_populates="market"
    )

    evidence = relationship(
        "Evidence",
        back_populates="market"
    )


class Competitor(Base):
    __tablename__ = "competitors"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False)
    website = Column(String(500))
    price = Column(String(100))
    description = Column(Text)

    market_id = Column(
        Integer,
        ForeignKey("markets.id")
    )

    market = relationship(
        "Market",
        back_populates="competitors"
    )


class Evidence(Base):
    __tablename__ = "evidence"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(300), nullable=False)
    source_url = Column(String(1000))
    evidence_type = Column(String(100))
    description = Column(Text)

    market_id = Column(
        Integer,
        ForeignKey("markets.id")
    )

    market = relationship(
        "Market",
        back_populates="evidence"
    )

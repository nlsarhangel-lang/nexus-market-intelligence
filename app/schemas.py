from pydantic import BaseModel, ConfigDict
from typing import Optional


class MarketCreate(BaseModel):
    name: str
    description: Optional[str] = None


class MarketRead(MarketCreate):
    id: int
    status: str

    model_config = ConfigDict(from_attributes=True)


class CompetitorCreate(BaseModel):
    name: str
    website: Optional[str] = None
    price: Optional[str] = None
    description: Optional[str] = None
    market_id: int


class CompetitorRead(CompetitorCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)


class EvidenceCreate(BaseModel):
    title: str
    source_url: Optional[str] = None
    evidence_type: Optional[str] = None
    description: Optional[str] = None
    market_id: int


class EvidenceRead(EvidenceCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)

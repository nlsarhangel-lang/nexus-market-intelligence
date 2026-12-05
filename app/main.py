from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import Base, engine, get_db
from app import models, schemas

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="NEXUS Market Intelligence",
    description="Independent market research platform",
    version="0.2.0"
)


@app.get("/")
def home():
    return {
        "project": "NEXUS",
        "version": "0.2.0",
        "status": "online"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/markets", response_model=schemas.MarketRead)
def create_market(
    market: schemas.MarketCreate,
    db: Session = Depends(get_db)
):
    db_market = models.Market(**market.model_dump())

    db.add(db_market)
    db.commit()
    db.refresh(db_market)

    return db_market


@app.get("/markets", response_model=list[schemas.MarketRead])
def get_markets(db: Session = Depends(get_db)):
    return db.query(models.Market).all()


@app.post("/competitors", response_model=schemas.CompetitorRead)
def create_competitor(
    competitor: schemas.CompetitorCreate,
    db: Session = Depends(get_db)
):
    market = db.query(models.Market).filter(
        models.Market.id == competitor.market_id
    ).first()

    if not market:
        raise HTTPException(
            status_code=404,
            detail="Market not found"
        )

    db_competitor = models.Competitor(
        **competitor.model_dump()
    )

    db.add(db_competitor)
    db.commit()
    db.refresh(db_competitor)

    return db_competitor


@app.get("/competitors", response_model=list[schemas.CompetitorRead])
def get_competitors(db: Session = Depends(get_db)):
    return db.query(models.Competitor).all()


@app.post("/evidence", response_model=schemas.EvidenceRead)
def create_evidence(
    evidence: schemas.EvidenceCreate,
    db: Session = Depends(get_db)
):
    market = db.query(models.Market).filter(
        models.Market.id == evidence.market_id
    ).first()

    if not market:
        raise HTTPException(
            status_code=404,
            detail="Market not found"
        )

    db_evidence = models.Evidence(**evidence.model_dump())

    db.add(db_evidence)
    db.commit()
    db.refresh(db_evidence)

    return db_evidence


@app.get("/evidence", response_model=list[schemas.EvidenceRead])
def get_evidence(db: Session = Depends(get_db)):
    return db.query(models.Evidence).all()

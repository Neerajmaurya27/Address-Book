import logging
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from . import models, schemas, crud
from .database import engine, Base, get_db

logging.basicConfig(level=logging.INFO)

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Address Book API")

@app.get("/")
def root():
    return {"message": "Address API running"}

@app.post("/addresses", response_model=schemas.AddressOut)
def create(address: schemas.AddressCreate, db: Session = Depends(get_db)):
    return crud.create_address(db, address)

@app.get("/addresses", response_model=list[schemas.AddressOut])
def read_all(db: Session = Depends(get_db)):
    return crud.get_addresses(db)

@app.put("/addresses/{address_id}", response_model=schemas.AddressOut)
def update(address_id: int, address: schemas.AddressUpdate, db: Session = Depends(get_db)):
    updated = crud.update_address(db, address_id, address)
    if not updated:
        raise HTTPException(status_code=404, detail="Address not found")
    return updated

@app.delete("/addresses/{address_id}")
def delete(address_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_address(db, address_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Address not found")
    return {"message": "Deleted"}

@app.get("/addresses/nearby")
def nearby(lat: float, lon: float, distance: float, db: Session = Depends(get_db)):
    return crud.get_addresses_within_distance(db, lat, lon, distance)

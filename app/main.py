from contextlib import asynccontextmanager

from app.kafka_producer import close_kafka_producer, init_kafka_producer
from app.models import AirlineTaxes
from .database import database,SessionLocal,get_db
from fastapi import FastAPI,Depends,HTTPException,status
import pandas as pd
from sqlalchemy.orm import Session
import time
from app.gst_schema import GstCreate, GstUpdate

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Connect to the database
    await database.connect()
    db = SessionLocal()  # Manually create a session
    
    try:
        # Create the SuperAdmin role and user
        await init_kafka_producer()
        yield  # Yield to allow the application to run
        
    finally:
        await close_kafka_producer()
        db.close()  # Close the session
        await database.disconnect()  # Disconnect from the database


app= FastAPI(lifespan=lifespan)

@app.get("/get/gst/")
async def get_gst(mac:str, db: Session = Depends(get_db)):
    start_time = time.time()
    
    airline_tax = db.query(AirlineTaxes).filter(AirlineTaxes.mac == mac).first()
    if airline_tax is not None:
        data = {"id": airline_tax.id,"mac": airline_tax.mac,"raf":airline_tax.raf,"gst_economy":airline_tax.gst_economy,"gst_premium_economy":airline_tax.gst_premium_economy, "gst_business":airline_tax.gst_business,"gst_first":airline_tax.gst_first, "reissue_tax_code":airline_tax.reissue_tax_code,"refund_tax_code":airline_tax.refund_tax_code,"non_refundable_taxes":airline_tax.non_refundable_taxes,"market":airline_tax.market}
        end_time = time.time()
        execution_time = end_time - start_time
        print('GST CALL: ',execution_time)
        return data
    end_time = time.time()
    execution_time = end_time - start_time
    print('GST CALL1: ',execution_time)
    raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Invalid MAC",
        )
    
    
@app.get("/get_all_gst/")
async def get_all_gst(db: Session = Depends(get_db)):
    
    airline_gst_tax = db.query(AirlineTaxes).all()
    if airline_gst_tax is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No data found",
        )
    else:
        return [
            {
                "id": airline.id,
                "mac": airline.mac,
                "raf": airline.raf,
                "gst_economy": airline.gst_economy,
                "gst_premium_economy": airline.gst_premium_economy,
                "gst_business": airline.gst_business,
                "gst_first": airline.gst_first,
                "market":airline.market
            } for airline in airline_gst_tax
        ]
        

@app.post("/create_gst/")
async def create_gst(gst_data: GstCreate, db: Session = Depends(get_db)):
    airline_tax = AirlineTaxes(**gst_data.model_dump())
    db.add(airline_tax)
    db.commit()
    db.refresh(airline_tax)
    return airline_tax
    
    
@app.put("/update_gst/{mac}")
async def update_gst(mac: str, gst_data: GstUpdate, db: Session = Depends(get_db)):
    airline_tax = db.query(AirlineTaxes).filter(AirlineTaxes.mac == mac).first()
    if airline_tax is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Invalid MAC",
        )
    update_data = {key: value for key, value in gst_data.model_dump().items() if value is not None}
    
    for key, value in update_data.items():
        setattr(airline_tax, key, value)
    db.commit()
    db.refresh(airline_tax)
    return airline_tax
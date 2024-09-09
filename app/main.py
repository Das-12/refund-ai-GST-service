from contextlib import asynccontextmanager

from app.kafka_producer import close_kafka_producer, init_kafka_producer
from app.models import AirlineTaxes
from .database import database,SessionLocal,get_db
from fastapi import FastAPI,Depends
import pandas as pd
from sqlalchemy.orm import Session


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

@app.get("/get/gst")
async def get_gst(mac:str, db: Session = Depends(get_db)):
    airline_tax = db.query(AirlineTaxes).filter(AirlineTaxes.mac == mac).first()

    data = {"raf":airline_tax.raf,"gst_economy":airline_tax.gst_economy,"gst_premium_economy":airline_tax.gst_premium_economy, "gst_business":airline_tax.gst_business,"gst_first":airline_tax.gst_first}
    return data
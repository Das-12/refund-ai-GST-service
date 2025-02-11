from .database import Base
from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Table,Float

class AirlineTaxes(Base): 
    __tablename__ = "airline_taxes"

    id = Column(Integer, primary_key=True, index=True)
    mac = Column(String(50), unique=True,index=True)
    raf = Column(Float)
    gst_economy=Column(Float)
    gst_premium_economy=Column(Float)
    gst_business=Column(Float)
    gst_first=Column(Float)
    reissue_tax_code=Column(String(255))
    refund_tax_code=Column(String(255))
    non_refundable_taxes=Column(String(255))
    market=Column(String(255))
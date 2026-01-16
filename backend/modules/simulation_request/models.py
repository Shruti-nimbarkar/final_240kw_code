from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, JSON
from sqlalchemy.sql import func
from core.database import Base

from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from core.database import Base

class SimulationRequest(Base):
    __tablename__ = "simulation_requests"

    id = Column(Integer, primary_key=True, index=True)
    status = Column(String, default="draft")
    # progress = Column(Integer, default=0)   # ✅ THIS WAS MISSING
    created_at = Column(DateTime, default=datetime.utcnow)


class SimulationProductDetails(Base):
    __tablename__ = "simulation_product_details"

    id = Column(Integer, primary_key=True)
    simulation_request_id = Column(Integer,ForeignKey("simulation_requests.id"))

    eut_name = Column(String)
    eut_quantity = Column(String)
    manufacturer = Column(Text)
    model_no = Column(String)
    serial_no = Column(String)

    supply_voltage = Column(String)
    operating_frequency = Column(String)
    current = Column(String)
    weight = Column(String)

    length_mm = Column(String)
    width_mm = Column(String)
    height_mm = Column(String)

    power_ports = Column(String)
    signal_lines = Column(String)

    software_name = Column(String)
    software_version = Column(String)

    industry = Column(JSON)
    industry_other = Column(String)

    notes = Column(Text)


class SimulationTechnicalDocument(Base):
    __tablename__ = "simulation_technical_documents"

    id = Column(Integer, primary_key=True)
    simulation_request_id = Column(Integer,ForeignKey("simulation_requests.id"))

    doc_type = Column(String)
    file_name = Column(String)
    file_path = Column(String)
    file_size = Column(Integer)
    uploaded_at = Column(DateTime(timezone=True),server_default=func.now())


class SimulationDetails(Base):
    __tablename__ = "simulation_details"

    id = Column(Integer, primary_key=True)
    simulation_request_id = Column(
        Integer,
        ForeignKey("simulation_requests.id")
    )

    product_type = Column(String)
    selected_simulations = Column(JSON)

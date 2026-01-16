# backend/modules/simulation_request/services.py

from sqlalchemy.orm import Session
from .models import (
    SimulationRequest,
    SimulationProductDetails,
    SimulationTechnicalDocument,
    SimulationDetails
)


# ---------------- CREATE ----------------
def create_simulation_request(db: Session):
    sr = SimulationRequest(status="draft")
    db.add(sr)
    db.commit()
    db.refresh(sr)
    return sr


# ---------------- PRODUCT ----------------
def save_product_details(db: Session, simulation_request_id: int, payload):
    sr = db.get(SimulationRequest, simulation_request_id)
    if not sr:
        raise ValueError("SimulationRequest not found")

    pd = db.query(SimulationProductDetails).filter_by(
        simulation_request_id=simulation_request_id
    ).first()

    if not pd:
        pd = SimulationProductDetails(simulation_request_id=simulation_request_id)
        db.add(pd)

    pd.eut_name = payload.eut_name
    pd.eut_quantity = payload.eut_quantity
    pd.manufacturer = payload.manufacturer
    pd.model_no = payload.model_no
    pd.serial_no = payload.serial_no
    pd.supply_voltage = payload.supply_voltage
    pd.operating_frequency = payload.operating_frequency
    pd.current = payload.current
    pd.weight = payload.weight

    pd.length_mm = payload.dimensions.length
    pd.width_mm = payload.dimensions.width
    pd.height_mm = payload.dimensions.height

    pd.power_ports = payload.power_ports
    pd.signal_lines = payload.signal_lines
    pd.software_name = payload.software_name
    pd.software_version = payload.software_version
    pd.industry = payload.industry
    pd.industry_other = payload.industry_other
    pd.notes = payload.notes

    db.commit()


# ---------------- DOCUMENTS ----------------
def save_technical_documents(db: Session, simulation_request_id: int, documents):
    sr = db.get(SimulationRequest, simulation_request_id)
    if not sr:
        raise ValueError("SimulationRequest not found")

    for doc in documents:
        db.add(SimulationTechnicalDocument(
            simulation_request_id=simulation_request_id,
            doc_type=doc.doc_type,
            file_name=doc.file_name,
            file_path=doc.file_path,
            file_size=doc.file_size or 0
        ))

    db.commit()


# ---------------- DETAILS ----------------
def save_simulation_details(db: Session, simulation_request_id: int, payload):
    sr = db.get(SimulationRequest, simulation_request_id)
    if not sr:
        raise ValueError("SimulationRequest not found")

    sd = db.query(SimulationDetails).filter_by(
        simulation_request_id=simulation_request_id
    ).first()

    if not sd:
        sd = SimulationDetails(simulation_request_id=simulation_request_id)
        db.add(sd)

    sd.product_type = payload.product_type
    sd.selected_simulations = payload.selected_simulations
    db.commit()


# ---------------- SUBMIT ----------------
def submit_request(db: Session, simulation_request_id: int):
    sr = db.get(SimulationRequest, simulation_request_id)
    if not sr:
        raise ValueError("SimulationRequest not found")

    sr.status = "submitted"
    db.commit()


# ---------------- DASHBOARD ----------------
def list_simulation_requests(db: Session):
    requests = db.query(SimulationRequest).all()
    results = []

    for r in requests:
        product = db.query(SimulationProductDetails).filter_by(
            simulation_request_id=r.id
        ).first()

        results.append({
            "id": r.id,
            "name": product.eut_name if product else f"Simulation #{r.id}",
            "service": "Simulation",
            "status": r.status,
            "manufacturer": product.manufacturer if product else None,
            "testType": None
        })

    return results


# ---------------- FULL VIEW ----------------
def get_full_simulation_request(db: Session, simulation_request_id: int):
    sr = db.get(SimulationRequest, simulation_request_id)
    if not sr:
        return None

    product = db.query(SimulationProductDetails).filter_by(
        simulation_request_id=simulation_request_id
    ).first()

    simulation = db.query(SimulationDetails).filter_by(
        simulation_request_id=simulation_request_id
    ).first()

    documents = db.query(SimulationTechnicalDocument).filter_by(
        simulation_request_id=simulation_request_id
    ).all()

    return {
        "simulation_request": {
            "id": sr.id,
            "status": sr.status
        },
        "product": product,
        "simulation": simulation,
        "technical_documents": documents
    }

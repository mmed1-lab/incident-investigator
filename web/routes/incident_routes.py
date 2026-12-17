import json

from fastapi import APIRouter, HTTPException, UploadFile, File
from pydantic import BaseModel
from typing import Any

from services.investigation_service import InvestigationService

import logging

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/api/incidents",
    tags=["Incident Investigation"]
)

investigation_service = InvestigationService()


# Request schema for JSON object
class IncidentRequest(BaseModel):
    incident_data: dict[str, Any]


# Route 1: Accept a JSON object
@router.post("/analyze")
def analyze_incident(request: IncidentRequest):

    try:
        result = investigation_service.analyze_incident(
            request.incident_data
        )

        return {
            "status": "success",
            "message": "Incident investigation completed successfully",
            "result": result
        }

    except Exception:
        logger.exception("Incident investigation failed")
        raise HTTPException(
            status_code=500,
            detail="Incident investigation failed."
        )


# Route 2: Accept a JSON file
@router.post("/analyze-file")
async def analyze_incident_file(file: UploadFile = File(...)):

    if not file.filename or not file.filename.lower().endswith(".json"):
        raise HTTPException(
            status_code=400,
            detail="Please upload a valid JSON file."
        )

    try:
        content = await file.read()
        incident_data = json.loads(content)

        if not isinstance(incident_data, dict):
            raise HTTPException(
                status_code=400,
                detail="The JSON root must be an object."
            )

        result = investigation_service.analyze_incident(
            incident_data
        )

        return {
            "status": "success",
            "message": "Incident investigation completed successfully",
            "result": result
        }

    except json.JSONDecodeError:
        raise HTTPException(
            status_code=400,
            detail="Invalid JSON file."
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Incident investigation failed."
        )

    finally:
        await file.close()
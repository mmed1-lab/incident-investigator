from pydantic import BaseModel, Field
from typing import Any


class IncidentRequest(BaseModel):
    incident_data: dict[str, Any] = Field(
        ...,
        description="Incident information to investigate"
    )
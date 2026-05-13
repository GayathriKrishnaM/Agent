from pydantic import BaseModel
from typing import List, Optional


class ExtractedFields(BaseModel):
    policy_number: Optional[str] = None
    policyholder_name: Optional[str] = None
    effective_dates: Optional[str] = None

    incident_date: Optional[str] = None
    incident_time: Optional[str] = None
    incident_location: Optional[str] = None
    incident_description: Optional[str] = None

    claimant: Optional[str] = None
    third_parties: Optional[str] = None
    contact_details: Optional[str] = None

    asset_type: Optional[str] = None
    asset_id: Optional[str] = None
    estimated_damage: Optional[float] = None

    claim_type: Optional[str] = None
    attachments: Optional[str] = None
    initial_estimate: Optional[float] = None


class ClaimResult(BaseModel):
    extractedFields: ExtractedFields
    missingFields: List[str]
    recommendedRoute: str
    reasoning: str
 
from pydantic import BaseModel
from typing import Optional
from uuid import UUID
from datetime import datetime

class AIAnalyzeRequest(BaseModel):
    medical_record_id: UUID

class AIResponseSchema(BaseModel):
    id: UUID
    medical_record_id: UUID
    ai_analysis: str
    ai_recommendations: Optional[str]
    status: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class AIAnalyzeResponse(BaseModel):
    message: str
    ai_response_id: UUID
    status: str

class AIFullResponse(BaseModel):
    medical_record: dict
    ai_response: Optional[AIResponseSchema]

class AIWebhookUpdate(BaseModel):
    medical_record_id: UUID
    analysis: str
    recommendations: Optional[str] = None
    status: str = "completed"

from fastapi import APIRouter, HTTPException, Query
from app.schemas.ai_assistant import (
    AIAnalyzeRequest,
    AIAnalyzeResponse,
    AIResponseSchema,
    AIFullResponse,
    AIWebhookUpdate
)
from app.services.ai_assistant_service import AIAssistantService
from uuid import UUID
from typing import Optional, List, Dict

router = APIRouter(prefix="/ai-assistant", tags=["ai-assistant"])

@router.post("/analyze", response_model=AIAnalyzeResponse, status_code=202)
def submit_record_for_ai_analysis(request: AIAnalyzeRequest):
    """
    Submit a medical record to AI assistant for analysis.
    Returns immediately with a pending status. AI processing happens asynchronously.
    """
    try:
        ai_response = AIAssistantService.submit_record_for_analysis(request.medical_record_id)
        return AIAnalyzeResponse(
            message=f"Medical record {request.medical_record_id} submitted for AI analysis",
            ai_response_id=ai_response.id,
            status=ai_response.status
        )
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/responses/{medical_record_id}", response_model=AIResponseSchema)
def get_ai_response(medical_record_id: UUID):
    """
    Get AI analysis response for a specific medical record.
    """
    try:
        return AIAssistantService.get_ai_response(medical_record_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/records/{medical_record_id}", response_model=AIFullResponse)
def get_record_with_ai_response(medical_record_id: UUID):
    """
    Get medical record with its AI response.
    This endpoint is useful for viewing complete information.
    """
    try:
        result = AIAssistantService.get_medical_record_with_ai(medical_record_id)
        return AIFullResponse(**result)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/records", response_model=List[Dict])
def get_all_records_for_ai(
    limit: int = Query(100, ge=1, le=1000, description="Maximum number of records to return"),
    offset: int = Query(0, ge=0, description="Number of records to skip")
):
    """
    Get all medical records for AI processing.
    This endpoint is designed for AI developers to fetch records for processing.
    
    Returns records with a flag indicating if AI response exists.
    """
    try:
        return AIAssistantService.get_all_records_for_ai(limit=limit, offset=offset)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/webhook/update-response")
def update_ai_response_webhook(request: AIWebhookUpdate):
    """
    Webhook endpoint for AI service to update response after processing.
    This would be called by the AI service after completing analysis.
    
    In production, this should be secured with API key authentication.
    """
    try:
        ai_response = AIAssistantService.update_ai_response(
            medical_record_id=request.medical_record_id,
            analysis=request.analysis,
            recommendations=request.recommendations,
            status=request.status
        )
        return {
            "message": "AI response updated successfully",
            "ai_response_id": str(ai_response.id),
            "status": ai_response.status
        }
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


# MediCenter Backend - Current Progress

## ✅ Completed Features

### 1. **Infrastructure Setup**
- ✅ Docker Compose configuration with PostgreSQL database
- ✅ FastAPI application structure
- ✅ Database connection and session management
- ✅ Automatic table creation on startup

### 2. **Database Models**
- ✅ **User Model** (`app/models/user.py`)
  - UUID primary key
  - Email (unique, required)
  - Password hash (required)
  - Role (required)
  - Active status (default: True)

- ✅ **Patient Model** (`app/models/patient.py`)
  - UUID primary key
  - Foreign key to User
  - Date of birth (optional)
  - Gender (optional)

- ✅ **Medical Record Model** (`app/models/medical_record.py`)
  - UUID primary key
  - Foreign key to Patient
  - Record date (required)
  - Diagnosis (required)
  - Treatment (required)
  - Notes (optional)
  - Doctor name (optional)
  - Auto timestamps (created_at, updated_at)

- ✅ **AI Response Model** (`app/models/ai_response.py`)
  - UUID primary key
  - Foreign key to Medical Record
  - AI analysis (required)
  - AI recommendations (optional)
  - Status (pending, completed, error)
  - Auto timestamps (created_at, updated_at)

### 3. **Authentication & Security**
- ✅ Password hashing using bcrypt
- ✅ JWT token generation for authentication
- ✅ Password verification
- ✅ User authentication service

### 4. **API Endpoints**

#### Patient Management
- **POST /patients/register** - Register a new patient
- **POST /patients/login** - Authenticate patient and get JWT token
- **POST /patients/logout** - Logout endpoint

#### Medical Records Management
- **POST /medical-records** - Create a new medical record
- **GET /medical-records** - Get all medical records (optional patient_id filter)
- **GET /medical-records/{record_id}** - Get specific medical record
- **DELETE /medical-records/{record_id}** - Delete a medical record

#### AI Assistant
- **POST /ai-assistant/analyze** - Submit record for AI analysis
- **GET /ai-assistant/responses/{medical_record_id}** - Get AI response
- **GET /ai-assistant/records** - Get all records for AI processing (AI developer endpoint)
- **GET /ai-assistant/records/{medical_record_id}** - Get record with AI response
- **POST /ai-assistant/webhook/update-response** - Update AI response (webhook)

#### System
- **GET /** - Health check endpoint(Base url)

### 5. **Services**
- ✅ **PatientService**: Handles patient creation with validation
- ✅ **AuthService**: Handles authentication and JWT token generation
- ✅ **MedicalRecordService**: Handles medical record CRUD operations
- ✅ **AIAssistantService**: Handles AI analysis submission and response management

### 6. **Data Validation**
- ✅ Pydantic schemas for request/response validation
- ✅ Email validation
- ✅ Date validation
- ✅ UUID handling

## 📁 Project Structure

```
backend/
├── app/
│   ├── db/
│   │   ├── __init__.py
│   │   ├── base.py              # SQLAlchemy Base
│   │   └── session.py           # Database session
│   ├── models/
│   │   ├── user.py              # User model
│   │   ├── patient.py          # Patient model
│   │   ├── medical_record.py   # Medical record model
│   │   └── ai_response.py      # AI response model
│   ├── schemas/
│   │   ├── patient.py           # Patient request/response schemas
│   │   ├── auth.py              # Auth request/response schemas
│   │   ├── medical_record.py   # Medical record schemas
│   │   └── ai_assistant.py     # AI assistant schemas
│   ├── services/
│   │   ├── patient_service.py      # Patient business logic
│   │   ├── auth_service.py         # Authentication logic
│   │   ├── medical_record_service.py  # Medical record logic
│   │   └── ai_assistant_service.py    # AI assistant logic
│   ├── routes/
│   │   ├── patients.py          # Patient API routes
│   │   ├── medical_records.py   # Medical records API routes
│   │   └── ai_assistant.py      # AI assistant API routes
│   └── main.py                  # FastAPI application
├── Dockerfile
├── requirements.txt
└── docker-compose.yml (in root)
```

## 🧪 How to Test

### Prerequisites
- Docker and Docker Compose installed
- Running from project root directory

### 1. Start the Services

```bash
# From project root
docker-compose up --build
```

This will:
- Start PostgreSQL database on port 5432
- Start FastAPI application on port 8000
- Create database tables automatically

### 2. Test Patient Registration

```bash
curl -X POST http://localhost:8000/patients/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "123456",
    "date_of_birth": "1990-01-01",
    "gender": "male"
  }'
```

**Expected Response:**
```json
{
  "id": "uuid-here",
  "user_id": "uuid-here",
  "date_of_birth": "1990-01-01",
  "gender": "male"
}
```

### 3. Test Patient Login

```bash
curl -X POST http://localhost:8000/patients/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "123456"
  }'
```

**Expected Response:**
```json
{
  "access_token": "jwt-token-here",
  "token_type": "bearer",
  "user_id": "uuid-here",
  "patient_id": "uuid-here",
  "email": "test@example.com"
}
```

### 4. Test Medical Records

#### Create Medical Record
```bash
curl -X POST http://localhost:8000/medical-records \
  -H "Content-Type: application/json" \
  -d '{
    "patient_id": "YOUR_PATIENT_ID",
    "record_date": "2024-01-15",
    "diagnosis": "Routine checkup. Patient in good health.",
    "treatment": "No treatment required.",
    "notes": "Patient reports feeling well.",
    "doctor_name": "Dr. Sarah Johnson"
  }'
```

#### Get All Records for Patient
```bash
curl "http://localhost:8000/medical-records?patient_id=YOUR_PATIENT_ID"
```

#### Get All Records
```bash
curl http://localhost:8000/medical-records
```

#### Delete Record
```bash
curl -X DELETE http://localhost:8000/medical-records/RECORD_ID
```

### 5. Test AI Assistant

#### Submit Record for AI Analysis
```bash
curl -X POST http://localhost:8000/ai-assistant/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "medical_record_id": "RECORD_ID"
  }'
```

#### Get AI Response
```bash
curl "http://localhost:8000/ai-assistant/responses/RECORD_ID"
```

#### Update AI Response (Webhook)
```bash
curl -X POST http://localhost:8000/ai-assistant/webhook/update-response \
  -H "Content-Type: application/json" \
  -d '{
    "medical_record_id": "RECORD_ID",
    "analysis": "AI analysis text...",
    "recommendations": "AI recommendations...",
    "status": "completed"
  }'
```

### 6. View API Documentation

FastAPI automatically generates interactive API documentation:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### 7. Check Container Status

```bash
docker-compose ps
```

### 8. View Logs

```bash
# All services
docker-compose logs

# API only
docker-compose logs api

# Database only
docker-compose logs db

# Follow logs
docker-compose logs -f api
```

## 🔧 Configuration

### Environment Variables
- `DATABASE_URL`: PostgreSQL connection string (default: `postgresql://postgres:postgres@db:5432/medcenter`)

### Database
- **Host**: localhost (or `db` from within Docker network)
- **Port**: 5432
- **Database**: medcenter
- **User**: postgres
- **Password**: postgres

### API
- **Host**: localhost
- **Port**: 8000
- **Base URL**: http://localhost:8000

## 🤖 AI Developer Guide

This section explains how AI developers can access medical records for processing and development.

### Overview

The MediCenter API provides several endpoints for AI developers to:
1. **Fetch medical records** for AI processing
2. **Submit records** to AI assistant for analysis
3. **Retrieve AI responses** after processing
4. **Update AI responses** via webhook

### API Endpoints for AI Developers

#### 1. Get All Medical Records (For AI Processing)

**Endpoint**: `GET /ai-assistant/records`

**Description**: Fetch all medical records that need AI processing. This is the primary endpoint for AI developers to access records.

**Query Parameters**:
- `limit` (optional, default: 100, max: 1000): Maximum number of records to return
- `offset` (optional, default: 0): Number of records to skip (for pagination)

**Example Request**:
```bash
curl "http://localhost:8000/ai-assistant/records?limit=50&offset=0"
```

**Example Response**:
```json
[
  {
    "id": "uuid-here",
    "patient_id": "uuid-here",
    "record_date": "2024-01-15",
    "diagnosis": "Routine checkup...",
    "treatment": "No treatment required...",
    "notes": "Patient reports feeling well...",
    "doctor_name": "Dr. Sarah Johnson",
    "created_at": "2024-01-15T10:30:00Z",
    "updated_at": "2024-01-15T10:30:00Z",
    "has_ai_response": false
  }
]
```

**Use Case**: AI developers can poll this endpoint to fetch new records that need processing.

#### 2. Get Specific Record with AI Response

**Endpoint**: `GET /ai-assistant/records/{medical_record_id}`

**Description**: Get a specific medical record along with its AI response (if exists).

**Example Request**:
```bash
curl "http://localhost:8000/ai-assistant/records/123e4567-e89b-12d3-a456-426614174000"
```

**Example Response**:
```json
{
  "medical_record": {
    "id": "uuid-here",
    "patient_id": "uuid-here",
    "record_date": "2024-01-15",
    "diagnosis": "...",
    "treatment": "...",
    "notes": "...",
    "doctor_name": "...",
    "created_at": "...",
    "updated_at": "..."
  },
  "ai_response": {
    "id": "uuid-here",
    "medical_record_id": "uuid-here",
    "ai_analysis": "AI analysis text...",
    "ai_recommendations": "Recommendations...",
    "status": "completed",
    "created_at": "...",
    "updated_at": "..."
  }
}
```

#### 3. Submit Record for AI Analysis

**Endpoint**: `POST /ai-assistant/analyze`

**Description**: Submit a medical record to the AI assistant for analysis. This creates a pending AI response entry.

**Request Body**:
```json
{
  "medical_record_id": "123e4567-e89b-12d3-a456-426614174000"
}
```

**Example Request**:
```bash
curl -X POST http://localhost:8000/ai-assistant/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "medical_record_id": "123e4567-e89b-12d3-a456-426614174000"
  }'
```

**Example Response**:
```json
{
  "message": "Medical record 123e4567-e89b-12d3-a456-426614174000 submitted for AI analysis",
  "ai_response_id": "uuid-here",
  "status": "pending"
}
```

#### 4. Get AI Response

**Endpoint**: `GET /ai-assistant/responses/{medical_record_id}`

**Description**: Retrieve the AI analysis response for a specific medical record.

**Example Request**:
```bash
curl "http://localhost:8000/ai-assistant/responses/123e4567-e89b-12d3-a456-426614174000"
```

**Example Response**:
```json
{
  "id": "uuid-here",
  "medical_record_id": "123e4567-e89b-12d3-a456-426614174000",
  "ai_analysis": "Based on the diagnosis and treatment...",
  "ai_recommendations": "It is recommended to...",
  "status": "completed",
  "created_at": "2024-01-15T10:30:00Z",
  "updated_at": "2024-01-15T10:35:00Z"
}
```

#### 5. Update AI Response (Webhook)

**Endpoint**: `POST /ai-assistant/webhook/update-response`

**Description**: Webhook endpoint for AI service to update the response after processing. This would be called by your AI service after completing analysis.

**Request Body**:
```json
{
  "medical_record_id": "123e4567-e89b-12d3-a456-426614174000",
  "analysis": "Full AI analysis text...",
  "recommendations": "AI recommendations...",
  "status": "completed"
}
```

**Example Request**:
```bash
curl -X POST "http://localhost:8000/ai-assistant/webhook/update-response" \
  -H "Content-Type: application/json" \
  -d '{
    "medical_record_id": "123e4567-e89b-12d3-a456-426614174000",
    "analysis": "Based on the medical record, the patient shows...",
    "recommendations": "Recommendations: 1. Continue monitoring...",
    "status": "completed"
  }'
```

**Note**: In production, this endpoint should be secured with API key authentication.

### Development Workflow for AI Developers

#### Option 1: Polling Approach (Recommended for Development)

1. **Fetch records** that need processing:
   ```bash
   GET /ai-assistant/records?limit=100&offset=0
   ```

2. **Filter records** where `has_ai_response: false`

3. **Process each record** with your AI model

4. **Update response** via webhook:
   ```bash
   POST /ai-assistant/webhook/update-response
   ```

#### Option 2: Webhook Approach (Recommended for Production)

1. **User submits record** via `POST /ai-assistant/analyze`

2. **Your AI service receives webhook** (you'll need to configure webhook URL)

3. **Process record** with your AI model

4. **Update response** via webhook endpoint

#### Option 3: Direct Database Access (For Local Development)

If you have database credentials, you can directly query the database:

**Connection Details**:
- Host: `localhost` (or `db` from Docker network)
- Port: `5432`
- Database: `medcenter`
- User: `postgres`
- Password: `postgres`

**SQL Query Example**:
```sql
-- Get all medical records
SELECT * FROM medical_records ORDER BY created_at DESC;

-- Get records without AI responses
SELECT mr.* 
FROM medical_records mr
LEFT JOIN ai_responses ar ON mr.id = ar.medical_record_id
WHERE ar.id IS NULL;

-- Get records with AI responses
SELECT mr.*, ar.ai_analysis, ar.status
FROM medical_records mr
JOIN ai_responses ar ON mr.id = ar.medical_record_id;
```

### Database Schema

#### medical_records Table
```sql
CREATE TABLE medical_records (
    id UUID PRIMARY KEY,
    patient_id UUID REFERENCES patients(id),
    record_date DATE NOT NULL,
    diagnosis TEXT NOT NULL,
    treatment TEXT NOT NULL,
    notes TEXT,
    doctor_name VARCHAR,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);
```

#### ai_responses Table
```sql
CREATE TABLE ai_responses (
    id UUID PRIMARY KEY,
    medical_record_id UUID REFERENCES medical_records(id),
    ai_analysis TEXT NOT NULL,
    ai_recommendations TEXT,
    status VARCHAR DEFAULT 'pending',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);
```

### Example Python Script for AI Developers

```python
import requests
import json
from typing import List, Dict

BASE_URL = "http://localhost:8000"

def fetch_records_for_processing(limit: int = 100, offset: int = 0) -> List[Dict]:
    """Fetch medical records that need AI processing"""
    response = requests.get(
        f"{BASE_URL}/ai-assistant/records",
        params={"limit": limit, "offset": offset}
    )
    response.raise_for_status()
    return response.json()

def get_record_with_ai(record_id: str) -> Dict:
    """Get a specific record with its AI response"""
    response = requests.get(f"{BASE_URL}/ai-assistant/records/{record_id}")
    response.raise_for_status()
    return response.json()

def submit_for_analysis(record_id: str) -> Dict:
    """Submit a record for AI analysis"""
    response = requests.post(
        f"{BASE_URL}/ai-assistant/analyze",
        json={"medical_record_id": record_id}
    )
    response.raise_for_status()
    return response.json()

def update_ai_response(record_id: str, analysis: str, recommendations: str = None):
    """Update AI response after processing"""
    response = requests.post(
        f"{BASE_URL}/ai-assistant/webhook/update-response",
        json={
            "medical_record_id": record_id,
            "analysis": analysis,
            "recommendations": recommendations,
            "status": "completed"
        }
    )
    response.raise_for_status()
    return response.json()

# Example usage
if __name__ == "__main__":
    # Fetch records that need processing
    records = fetch_records_for_processing(limit=10)
    
    for record in records:
        if not record.get("has_ai_response"):
            print(f"Processing record: {record['id']}")
            
            # Your AI processing logic here
            analysis = f"AI analysis for record {record['id']}"
            recommendations = "AI recommendations..."
            
            # Update the response
            update_ai_response(
                record_id=record["id"],
                analysis=analysis,
                recommendations=recommendations
            )
            print(f"Updated AI response for {record['id']}")
```

### How AI Developers Access Records

When a user posts a record to AI using `POST /ai-assistant/analyze`, AI developers can access the record in three ways:

1. **API Endpoint (Recommended)**: 
   - Use `GET /ai-assistant/records` to fetch all records
   - Filter records where `has_ai_response: false` to find records needing processing
   - This is the primary method for AI developers during development

2. **Direct Database Access**: 
   - Connect to PostgreSQL database directly
   - Query `medical_records` table
   - Useful for local development and debugging

3. **Webhook Integration**: 
   - Configure webhook URL to receive notifications when records are submitted
   - Process records asynchronously
   - Update responses via webhook endpoint

## 🐛 Known Issues / Notes

1. **JWT Secret Key**: Currently hardcoded in `auth_service.py`. Should use environment variable in production.
2. **Token Expiry**: Set to 30 minutes (configurable in `auth_service.py`)
3. **Password Hashing**: Using bcrypt directly (not passlib) to avoid compatibility issues
4. **Database**: Tables are created automatically on startup. For production, consider using Alembic migrations.
5. **AI Webhook Security**: Webhook endpoint should be secured with API key authentication in production.


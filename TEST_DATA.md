# Medical Records Test Data

This file contains dummy data for testing the medical records endpoints.

## Prerequisites

Before testing, you need to:
1. Start the services: `docker-compose up --build`
2. Register at least one patient to get a `patient_id`

## Step 1: Register a Patient (if not already done)

```bash
curl -X POST http://localhost:8000/patients/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john.doe@example.com",
    "password": "password123",
    "date_of_birth": "1985-05-15",
    "gender": "male"
  }'
```

**Save the `patient_id` from the response** - you'll need it for the medical records.

## Step 2: Create Medical Records (POST)

Replace `YOUR_PATIENT_ID` with the actual patient_id from Step 1.

### Record 1: General Checkup
```bash
curl -X POST http://localhost:8000/medical-records \
  -H "Content-Type: application/json" \
  -d '{
    "patient_id": "YOUR_PATIENT_ID",
    "record_date": "2024-01-15",
    "diagnosis": "Routine annual checkup. Patient is in good health. Blood pressure: 120/80, Heart rate: 72 bpm.",
    "treatment": "No treatment required. Recommended to continue regular exercise and maintain healthy diet.",
    "notes": "Patient reports feeling well. No complaints. Follow-up in 6 months.",
    "doctor_name": "Dr. Sarah Johnson"
  }'
```

### Record 2: Flu Treatment
```bash
curl -X POST http://localhost:8000/medical-records \
  -H "Content-Type: application/json" \
  -d '{
    "patient_id": "YOUR_PATIENT_ID",
    "record_date": "2024-02-20",
    "diagnosis": "Influenza (Flu). Symptoms include fever (38.5°C), body aches, fatigue, and cough.",
    "treatment": "Prescribed Oseltamivir (Tamiflu) 75mg twice daily for 5 days. Rest and hydration recommended.",
    "notes": "Patient advised to stay home and rest. Return if symptoms worsen or persist beyond 7 days.",
    "doctor_name": "Dr. Michael Chen"
  }'
```

### Record 3: Blood Test Results
```bash
curl -X POST http://localhost:8000/medical-records \
  -H "Content-Type: application/json" \
  -d '{
    "patient_id": "YOUR_PATIENT_ID",
    "record_date": "2024-03-10",
    "diagnosis": "Blood test results review. All values within normal range. Cholesterol slightly elevated.",
    "treatment": "Dietary modifications recommended. Reduce saturated fats, increase fiber intake. Recheck in 3 months.",
    "notes": "Patient is non-smoker, exercises regularly. Family history of heart disease noted.",
    "doctor_name": "Dr. Sarah Johnson"
  }'
```

### Record 4: Minor Injury
```bash
curl -X POST http://localhost:8000/medical-records \
  -H "Content-Type: application/json" \
  -d '{
    "patient_id": "YOUR_PATIENT_ID",
    "record_date": "2024-04-05",
    "diagnosis": "Sprained ankle. Mild swelling and tenderness on lateral aspect of left ankle.",
    "treatment": "RICE protocol (Rest, Ice, Compression, Elevation). Ibuprofen 400mg every 6-8 hours as needed for pain.",
    "notes": "X-ray shows no fracture. Patient can bear weight with minimal discomfort. Follow-up if not improved in 1 week.",
    "doctor_name": "Dr. Emily Rodriguez"
  }'
```

### Record 5: Allergy Consultation
```bash
curl -X POST http://localhost:8000/medical-records \
  -H "Content-Type: application/json" \
  -d '{
    "patient_id": "YOUR_PATIENT_ID",
    "record_date": "2024-05-12",
    "diagnosis": "Seasonal allergies. Patient reports sneezing, itchy eyes, and nasal congestion during spring.",
    "treatment": "Prescribed Cetirizine 10mg once daily. Nasal spray (Fluticasone) for severe symptoms.",
    "notes": "Allergy testing scheduled for next month to identify specific allergens.",
    "doctor_name": "Dr. Michael Chen"
  }'
```

### Record 6: Vaccination Record
```bash
curl -X POST http://localhost:8000/medical-records \
  -H "Content-Type: application/json" \
  -d '{
    "patient_id": "YOUR_PATIENT_ID",
    "record_date": "2024-06-01",
    "diagnosis": "Annual flu vaccination administered.",
    "treatment": "Influenza vaccine (2024-2025 season) given in left deltoid muscle.",
    "notes": "No adverse reactions observed. Patient informed about possible mild side effects (soreness, low-grade fever).",
    "doctor_name": "Dr. Sarah Johnson"
  }'
```

### Record 7: Follow-up Visit
```bash
curl -X POST http://localhost:8000/medical-records \
  -H "Content-Type: application/json" \
  -d '{
    "patient_id": "YOUR_PATIENT_ID",
    "record_date": "2024-07-18",
    "diagnosis": "Follow-up visit. Patient reports improvement in allergy symptoms with medication.",
    "treatment": "Continue current medication regimen. Reduce to as-needed basis if symptoms improve further.",
    "notes": "Patient doing well. No new concerns. Next appointment in 6 months for routine checkup.",
    "doctor_name": "Dr. Michael Chen"
  }'
```

### Record 8: Minimal Data (Optional Fields)
```bash
curl -X POST http://localhost:8000/medical-records \
  -H "Content-Type: application/json" \
  -d '{
    "patient_id": "YOUR_PATIENT_ID",
    "record_date": "2024-08-22",
    "diagnosis": "Quick consultation for medication refill.",
    "treatment": "Prescription refilled for ongoing medication."
  }'
```

## Step 3: Get All Medical Records (GET)

### Get all records for a specific patient:
```bash
curl -X GET "http://localhost:8000/medical-records?patient_id=YOUR_PATIENT_ID" \
  -H "Content-Type: application/json"
```

### Get all medical records (all patients):
```bash
curl -X GET http://localhost:8000/medical-records \
  -H "Content-Type: application/json"
```

### Get a specific record by ID:
```bash
curl -X GET http://localhost:8000/medical-records/RECORD_ID \
  -H "Content-Type: application/json"
```

## Step 4: Delete a Medical Record (DELETE)

```bash
curl -X DELETE http://localhost:8000/medical-records/RECORD_ID \
  -H "Content-Type: application/json"
```

## Complete Test Script

Here's a complete bash script you can use (replace `YOUR_PATIENT_ID` with actual ID):

```bash
#!/bin/bash

PATIENT_ID="YOUR_PATIENT_ID"  # Replace with actual patient_id

# Create multiple records
echo "Creating medical records..."

curl -X POST http://localhost:8000/medical-records \
  -H "Content-Type: application/json" \
  -d "{
    \"patient_id\": \"$PATIENT_ID\",
    \"record_date\": \"2024-01-15\",
    \"diagnosis\": \"Routine annual checkup. Patient is in good health.\",
    \"treatment\": \"No treatment required. Recommended to continue regular exercise.\",
    \"notes\": \"Patient reports feeling well. No complaints.\",
    \"doctor_name\": \"Dr. Sarah Johnson\"
  }"

echo -e "\n\n"

curl -X POST http://localhost:8000/medical-records \
  -H "Content-Type: application/json" \
  -d "{
    \"patient_id\": \"$PATIENT_ID\",
    \"record_date\": \"2024-02-20\",
    \"diagnosis\": \"Influenza (Flu). Symptoms include fever, body aches, and cough.\",
    \"treatment\": \"Prescribed Oseltamivir 75mg twice daily for 5 days.\",
    \"notes\": \"Patient advised to stay home and rest.\",
    \"doctor_name\": \"Dr. Michael Chen\"
  }"

echo -e "\n\n"

# Get all records for patient
echo "Getting all records for patient..."
curl -X GET "http://localhost:8000/medical-records?patient_id=$PATIENT_ID" \
  -H "Content-Type: application/json"

echo -e "\n\n"

# Get all records
echo "Getting all medical records..."
curl -X GET http://localhost:8000/medical-records \
  -H "Content-Type: application/json"
```

## Expected Response Format

### POST Response (MedicalRecordResponse):
```json
{
  "id": "uuid-here",
  "patient_id": "uuid-here",
  "record_date": "2024-01-15",
  "diagnosis": "Routine annual checkup...",
  "treatment": "No treatment required...",
  "notes": "Patient reports feeling well...",
  "doctor_name": "Dr. Sarah Johnson",
  "created_at": "2024-01-15T10:30:00Z",
  "updated_at": "2024-01-15T10:30:00Z"
}
```

### GET Response (List of MedicalRecordResponse):
```json
[
  {
    "id": "uuid-1",
    "patient_id": "uuid-here",
    "record_date": "2024-01-15",
    ...
  },
  {
    "id": "uuid-2",
    "patient_id": "uuid-here",
    "record_date": "2024-02-20",
    ...
  }
]
```

### DELETE Response:
```json
{
  "message": "Medical record uuid-here deleted successfully"
}
```

## Error Cases to Test

### 1. Invalid Patient ID
```bash
curl -X POST http://localhost:8000/medical-records \
  -H "Content-Type: application/json" \
  -d '{
    "patient_id": "00000000-0000-0000-0000-000000000000",
    "record_date": "2024-01-15",
    "diagnosis": "Test",
    "treatment": "Test"
  }'
```
Expected: 404 error - "Patient with id ... not found"

### 2. Missing Required Fields
```bash
curl -X POST http://localhost:8000/medical-records \
  -H "Content-Type: application/json" \
  -d '{
    "patient_id": "YOUR_PATIENT_ID",
    "record_date": "2024-01-15"
  }'
```
Expected: 422 validation error

### 3. Invalid Record ID (GET)
```bash
curl -X GET http://localhost:8000/medical-records/00000000-0000-0000-0000-000000000000
```
Expected: 404 error - "Medical record with id ... not found"

### 4. Invalid Record ID (DELETE)
```bash
curl -X DELETE http://localhost:8000/medical-records/00000000-0000-0000-0000-000000000000
```
Expected: 404 error - "Medical record with id ... not found"


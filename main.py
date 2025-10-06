from fastapi import FastAPI, Request
from pydantic import BaseModel
from datetime import datetime

app = FastAPI()

# Define the data model expected from ServiceNow
class SupplierData(BaseModel):
    recordSysId: str
    number: str
    name: str
    email: str
    createdOn: str  # ISO datetime string

@app.post("/supplier-data")
async def receive_supplier_data(data: SupplierData):
    """
    Endpoint to receive supplier onboarding data from ServiceNow.
    """
    print("✅ Supplier data received!")

    # Convert createdOn to readable datetime
    try:
        created_on = datetime.fromisoformat(data.createdOn.replace('Z', '+00:00'))
    except Exception:
        created_on = data.createdOn  # fallback

    # Log or process data (DB insert, file write, etc.)
    print(f"🆔 Sys ID: {data.recordSysId}")
    print(f"📄 Number: {data.number}")
    print(f"👤 Name: {data.name}")
    print(f"📧 Email: {data.email}")
    print(f"📅 Created On: {created_on}")

    # Return success response
    return {"status": "success", "message": "Supplier data received", "supplier": data.dict()}

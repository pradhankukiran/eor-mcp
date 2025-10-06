#!/usr/bin/env python3
import os
import httpx
from typing import Optional
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Deel EOR Cost Calculator API")

class CostRequest(BaseModel):
    country: str
    salary: float
    currency: str

@app.get("/")
async def root():
    """Health check endpoint"""
    return {"status": "ok", "message": "Deel EOR Cost Calculator API"}

@app.post("/calculate_eor_cost")
async def calculate_eor_cost(request: CostRequest):
    """
    Calculate the full employment cost breakdown using Deel's EOR API.
    """
    # Get token from environment variable
    api_token = os.getenv("DEEL_API_TOKEN")
    if not api_token:
        raise HTTPException(
            status_code=500,
            detail="API token not configured. Set DEEL_API_TOKEN environment variable."
        )

    # Prepare API request
    url = "https://api.letsdeel.com/rest/v2/eor/employment_cost"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_token}"
    }
    payload = {
        "data": {
            "country": request.country,
            "salary": request.salary,
            "currency": request.currency
        }
    }

    # Make API request
    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(url, json=payload, headers=headers)
            response.raise_for_status()
            return response.json()
        except httpx.HTTPStatusError as e:
            raise HTTPException(
                status_code=e.response.status_code,
                detail=f"Deel API error: {e.response.text}"
            )
        except Exception as e:
            raise HTTPException(
                status_code=500,
                detail=f"Request failed: {str(e)}"
            )

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8080))
    uvicorn.run(app, host="0.0.0.0", port=port)

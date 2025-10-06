#!/usr/bin/env python3
import os
import httpx
from typing import Optional
from fastmcp import FastMCP

# Initialize FastMCP server
mcp = FastMCP("deel-eor-cost")

@mcp.tool()
async def calculate_eor_cost(
    country: str,
    salary: float,
    currency: str,
    token: Optional[str] = None
) -> dict:
    """
    Calculate the full employment cost breakdown using Deel's EOR API.

    Args:
        country: The country for employment (e.g., "Netherlands")
        salary: The salary amount
        currency: The currency code (e.g., "EUR", "USD")
        token: Deel API bearer token (if not provided, uses DEEL_API_TOKEN env var)

    Returns:
        Full breakdown of employment costs from Deel API
    """
    # Get token from parameter or environment variable
    api_token = token or os.getenv("DEEL_API_TOKEN")
    if not api_token:
        return {
            "error": "API token not provided. Set DEEL_API_TOKEN environment variable or pass token parameter."
        }

    # Prepare API request
    url = "https://api.letsdeel.com/rest/v2/eor/employment_cost"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_token}"
    }
    payload = {
        "data": {
            "country": country,
            "salary": salary,
            "currency": currency
        }
    }

    # Make API request
    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(url, json=payload, headers=headers)
            response.raise_for_status()
            return response.json()
        except httpx.HTTPStatusError as e:
            return {
                "error": f"API request failed with status {e.response.status_code}",
                "details": e.response.text
            }
        except Exception as e:
            return {
                "error": f"Request failed: {str(e)}"
            }

if __name__ == "__main__":
    # Run with both SSE and WebSocket support
    mcp.run()

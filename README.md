# Deel EOR Cost Calculator MCP Server

MCP server that calculates employment costs using Deel's EOR API.

## Installation

```bash
pip install -r requirements.txt
```

## Configuration

Set your Deel API token as an environment variable:

```bash
export DEEL_API_TOKEN="your_token_here"
```

## Running the Server

```bash
python server.py
```

The server supports both SSE and WebSocket transports automatically.

## Tool

### calculate_eor_cost

Calculates the full employment cost breakdown for a given country, salary, and currency.

**Parameters:**
- `country` (string): Country name (e.g., "Netherlands")
- `salary` (number): Salary amount
- `currency` (string): Currency code (e.g., "EUR", "USD")
- `token` (string, optional): Deel API token (uses DEEL_API_TOKEN env var if not provided)

**Example:**
```json
{
  "country": "Netherlands",
  "salary": 5000,
  "currency": "EUR"
}
```

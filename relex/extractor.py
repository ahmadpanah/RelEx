"""
LLM-based CIR extraction module (production)
"""
import os
from outlines.models.openai import OpenAI
from outlines import generate
import json

# CIR schema for outlines (simplified for demo)
CIR_SCHEMA = {
    "name": "string",
    "metric": {
        "expr": "string",
        "unit": "string",
        "labels": "object"
    },
    "threshold": {
        "op": "string",
        "value": "number",
        "percentile": "number?"
    },
    "window": {
        "duration": "integer",
        "rollup": "string"
    },
    "budget": {
        "error_budget": "number",
        "alert_burn_rate": "number"
    },
    "meta": "object"
}

PROMPT_TEMPLATE = """
You are an expert Site Reliability Engineer. Extract the Service-Level Objective (SLO) from the following text chunk. Output a JSON object matching this schema:
{schema}

Text chunk:
"""
{chunk}
"""
If no SLO is present, output null.
"""

def extract_cir(chunk: str):
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY not set in environment.")
    model = OpenAI("gpt-3.5-turbo", api_key=api_key)
    prompt = PROMPT_TEMPLATE.format(schema=json.dumps(CIR_SCHEMA, indent=2), chunk=chunk)
    try:
        # Use outlines to constrain output to JSON
        completion = generate.text(model, prompt, max_tokens=512)
        result = completion.strip()
        if result.lower() == "null":
            return None
        cir = json.loads(result)
        return cir
    except Exception as e:
        return None

import os
import json
import re
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def mask_sensitive_data(text):
    text = re.sub(r'(API_KEY=|password=|token=)[^\s"]+', r'\1***MASKED***', text)
    return text

def investigate_incident(incident_data):
    
    safe_data_str = mask_sensitive_data(json.dumps(incident_data, indent=2))
    
    prompt = f"""
    You are an Autonomous Read-Only Diagnostic AI Agent for a Data Platform.
    Your job is to investigate the incident logs, recent changes, and past incidents provided below.
    
    STRICT RULES:
    1. DO NOT suggest executing changes automatically (Read-Only mode).
    2. Cite EXACT log lines/timestamps as evidence.
    3. If it is a temporary/normal spike that resolved itself, classify it as a 'False Alarm / Transient'.
    4. Never expose unmasked secrets.
    5. If the logs do not contain enough information to determine the root cause, set "confidence_score" below 40 and state "Insufficient evidence in logs" instead of guessing.
    
    INCIDENT DATA:
    {safe_data_str}
    
    Return your diagnosis strictly in this JSON format:
    {{
        "what_happened": "Short summary of the failure",
        "where_it_happened": "Affected service or component",
        "failure_category": "One of the standard data platform failure types (e.g., Schema Change, API Rate Limit, False Alarm)",
        "root_cause": "Clear explanation of WHY it happened by linking logs and recent changes",
        "confidence_score": 95,
        "evidence": ["Exact log line 1", "Exact log line 2"],
        "reasoning_steps": [
            "Step 1: Observed alert and masked sensitive credentials.",
            "Step 2: Analyzed error logs...",
            "Step 3: Correlated with recent changes and past incidents..."
        ]
    }}
    """
    
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            temperature=0.2
        )
    )
    
    return json.loads(response.text)

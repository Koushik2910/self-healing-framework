import json
from groq import Groq
from config import GROQ_API_KEY, CONFIDENCE_THRESHOLD

client = Groq(api_key=GROQ_API_KEY)

def get_healed_selector(old_selector: str, dom_snippet: str, context: str = "") -> dict:
    prompt = f"""You are a QA automation expert specializing in Playwright selectors.

A test failed because this selector no longer works: {old_selector}
Context about what this element does: {context}

Here is the relevant HTML from the page:
{dom_snippet}

Your task:
1. Find the best matching element for the broken selector
2. Return a NEW selector that will work
3. Rate your confidence 1-10

Respond ONLY with this JSON format, no other text:
{{
  "new_selector": "your_selector_here",
  "confidence": 8,
  "reason": "why you chose this selector",
  "element_type": "button/input/link/etc"
}}"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.1,
        max_tokens=300
    )
    
    raw = response.choices[0].message.content.strip()
    
    # Clean JSON if wrapped in backticks
    if raw.startswith("```"):
        lines = raw.split("\n")
        raw = "\n".join(lines[1:-1])
    
    try:
        result = json.loads(raw)
        return result
    except:
        return {
            "new_selector": None,
            "confidence": 0,
            "reason": "Failed to parse AI response",
            "element_type": "unknown"
        }

def should_auto_heal(confidence: int) -> bool:
    return confidence >= CONFIDENCE_THRESHOLD
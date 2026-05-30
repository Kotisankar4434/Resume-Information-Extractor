PROMPT_TEMPLATE = """
Extract the following information from the resume text.

Return ONLY valid JSON.
Do not use markdown.
Do not use ```json or ```.

Format:

{{
    "name": "string",
    "email": "string",
    "phone": "string",
    "skills": ["string"],
    "total_experience_years": "number"
}}

Rules:
- If phone is missing return "not_available"
- If experience is missing return "not_available"
- If candidate is a fresher return "not_available"
- Do not hallucinate values

Resume Text:
{resume}
"""
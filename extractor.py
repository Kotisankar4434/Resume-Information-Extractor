from groq import Groq
from prompt import PROMPT_TEMPLATE

client = Groq(
    api_key=""
)

def extract_resume_info(resume_text):

    prompt = PROMPT_TEMPLATE.format(
        resume=resume_text
    )

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0,
        response_format={"type": "json_object"}
    )

    return response.choices[0].message.content
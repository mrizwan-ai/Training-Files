

import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

patient_message = """
Hi, my name is Rizwan. I want to book an
appointment on 20 January 2027 at 3 PM.
My phone number is 9961778337.
"""

prompt = f"""
Extract the patient's information from the
following message.

Return ONLY a valid JSON object.

Required fields:
- patient_name
- appointment_date
- appointment_time
- phone_number

Rules:
- Date format: YYYY-MM-DD
- Time format: HH:MM (24-hour)
- Phone number must be a string.
- Use null if information is missing.

Customer message:
{patient_message}
"""

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ],
    response_format={"type": "json_object"}
)

result = response.choices[0].message.content

data = json.loads(result)

print(data)
print(data["patient_name"])
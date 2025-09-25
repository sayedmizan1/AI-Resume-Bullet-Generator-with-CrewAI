import google.genai as genai
from google.genai.errors import ClientError

# Initialize Gemini AI client
client = genai.Client(api_key="###")  # Replace with your key

def generate_bullets(info, ats_keywords=None):
    prompt = f"""
You are a resume expert. Generate 3-5 concise, professional resume bullets for this project:
Project Name: {info['project_name']}
Role: {info['role']}
Technologies: {', '.join(info['technologies'])}
Responsibilities: {', '.join(info['responsibilities'])}
Achievements: {', '.join(info['achievements'])}

Include ATS keywords if provided: {', '.join(ats_keywords) if ats_keywords else 'None'}

Format bullets as:
- Bullet 1
- Bullet 2
- Bullet 3
...
"""
    try:
        response = client.models.generate_content(
            model="models/gemini-2.5-flash",
            contents=prompt
        )
        bullets_text = response.text
        bullets = [b.strip("- ").strip() for b in bullets_text.split("\n") if b.strip()]
        return bullets
    except ClientError as e:
        print(f"API Error: {e}")
        return []

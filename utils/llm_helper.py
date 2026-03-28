import os
from openai import OpenAI

def get_improvement_suggestions(resume_text, job_description, missing_skills):
    """
    Uses OpenAI to analyze the resume against the job description and suggest improvements.
    """
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key or api_key == "YOUR_OPENAI_API_KEY_HERE":
        return "OpenAI API Key not configured. Please set OPENAI_API_KEY in .env file to enable AI suggestions.\n\n" + \
               "Once configured, the AI will provide personalized, actionable tips on how to improve your resume specifically for this job."

    try:
        client = OpenAI(api_key=api_key)
        
        prompt = f"""
        You are an expert career coach and technical recruiter.
        I will provide a candidate's resume and a job description. The candidate is missing some key skills.
        
        Job Description:
        {job_description[:1000]}...
        
        Missing Key Skills / Keywords identified:
        {", ".join(missing_skills)}
        
        Based on this, what are 3-5 concise, actionable suggestions for the candidate to improve their resume and chances of getting this job? Format as a bulleted list. Keep sentences short.
        """
        
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful career coach."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=250,
            temperature=0.7
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Could not generate suggestions: {str(e)}"

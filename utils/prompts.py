def roadmap_prompt(goal):
    return f"""
You are an expert AI career mentor.
Create a detailed learning roadmap to become {goal}.
Include:
- Skills
- Tools
- Projects
- Timeline
"""

def interview_prompt(role):
    return f"""
Generate 5 technical interview questions and answers for {role}.
"""

def resume_prompt(resume):
    return f"""
Act as HR.
Review this resume and give improvements:

{resume}
"""

def project_prompt(domain):
    return f"""
Generate 5 unique AI/DS projects in {domain}.
Explain:
- Problem
- Solution
- Tech Stack
- Impact
"""
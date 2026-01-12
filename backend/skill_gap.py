from collections import Counter
from skills import extract_skills

def skill_gap_analysis(resume_text:str,job_description:str):
    resume_skills=set(extract_skills(resume_text))
    jd_skills=extract_skills(job_description)
    
    jd_skill_freq=Counter(jd_skills)
    
    missing=[]
    for skill,frq in jd_skill_freq.items():
        if skill not in resume_skills:
            missing.append((skill,frq))
            
    missing.sort(key=lambda x:x[1],reverse=True)
    
    return {"matched":list(resume_skills & set(jd_skills)),"missing_ranked": [s[0] for s in missing]}
import os
from resumescreener import extract_text
from similarity import calculate_similarity
from skills import extract_skills
from parser import split_sections
from skill_gap import skill_gap_analysis


def normalize_score(score):
    score=float(score)
    score=max(score,0.0)
    return round(score*100,2)

def calculate_keyword_score(resume_text, jd_text):
    resume_skills = set(extract_skills(resume_text))
    jd_skills = set(extract_skills(jd_text))
    
    if not jd_skills:
        return 0.0
        
    matched = resume_skills.intersection(jd_skills)
    return len(matched) / len(jd_skills)

    

def score_single_resume(resume_text, job_description):



    print(f"\n--- Debugging Score Calculation ---")

    print(f"Job Description: {job_description[:100]}...") 

    print(f"Resume Text (first 200 chars): {resume_text[:200]}...")



    sections = split_sections(resume_text)

    print(f"Parsed Sections: {sections.keys()}")

    for sec, content in sections.items():

        print(f"  {sec.capitalize()} Section Length: {len(content)}")

        

    skills_text = sections.get("skills") or resume_text

    experience_text = sections.get("experience") or resume_text

    projects_text = sections.get("projects") or resume_text

    

    print(f"Skills Text Length (after fallback): {len(skills_text)}")

    print(f"Experience Text Length (after fallback): {len(experience_text)}")

    print(f"Projects Text Length (after fallback): {len(projects_text)}")



    skills_sem_score = calculate_similarity(skills_text, job_description)

    experience_sem_score = calculate_similarity(experience_text, job_description)

    projects_sem_score = calculate_similarity(projects_text, job_description)

    

    print(f"Semantic Skills Score: {skills_sem_score}")

    print(f"Semantic Experience Score: {experience_sem_score}")

    print(f"Semantic Projects Score: {projects_sem_score}")

    


    keyword_score = calculate_keyword_score(resume_text, job_description)

    print(f"Keyword Score: {keyword_score}")



  

    avg_semantic_score = (

        0.4 * skills_sem_score +

        0.4 * experience_sem_score +

        0.2 * projects_sem_score

    )

    

    final_score_raw = (0.6 * avg_semantic_score) + (0.4 * keyword_score)

    final_score = normalize_score(final_score_raw)



    gap_info = skill_gap_analysis(resume_text, job_description)

    

    print(f"Final Raw Score: {final_score_raw}")

    print(f"Final Normalized Score: {final_score}%")

    print(f"--- Debugging End ---")

    return {        "final_score": final_score,
        "keyword_score": normalize_score(keyword_score),
        "semantic_score": normalize_score(avg_semantic_score),
        "section_scores": {
            "skills": normalize_score(skills_sem_score),
            "experience": normalize_score(experience_sem_score),
            "projects": normalize_score(projects_sem_score),
        },
        "matched_skills": gap_info["matched"],
        "missing_skills_ranked": gap_info["missing_ranked"]
    }

def rank_resumes(resume_folder,job_description):
    print("Scanning folder:", resume_folder)
    print("Files found:", os.listdir(resume_folder))

    results=[]
    for file in os.listdir(resume_folder):
        if file.endswith(".pdf"):
            path=os.path.join(resume_folder,file)
            resume_text=extract_text(path)
            
            result = score_single_resume(resume_text, job_description)
            result["resume"] = file # Add filename to result
            results.append(result)

    results.sort(key=lambda x: x["final_score"], reverse=True)

    return results
    
if __name__=="__main__":
    jd = """
    Looking for a Python developer with experience in NLP,
    transformers, machine learning, and backend development.
    """
    ranked=rank_resumes("resumes",jd)
    print("Ranked Resumes")
    print("-"*40)
    for r in ranked:
        print(f"\nResume: {r['resume']}")
        print(f"Final Match Score: {r['final_score']}%")
        print("Section Scores:")
        for sec, sc in r["section_scores"].items():
            print(f"  - {sec.capitalize()}: {sc}%")
    print("Matched Skills:", r["matched_skills"])

    print("High-Priority Missing Skills:")
    for skill in r["missing_skills_ranked"]:
        print(f"  - {skill}")
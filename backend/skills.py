import re

# Comprehensive list of skills with aliases
SKILL_DB = {
    # Programming Languages
    "python": ["python", "py"],
    "java": ["java"],
    "c": ["c"],
    "c++": ["c++", "cpp"],
    "c#": ["c#", "csharp"],
    "javascript": ["javascript", "js", "es6"],
    "typescript": ["typescript", "ts"],
    "go": ["golang", "go"],
    "rust": ["rust"],
    "sql": ["sql", "mysql", "postgres", "postgresql"],
    "swift": ["swift"],
    "kotlin": ["kotlin"],
    "html": ["html", "html5"],
    "css": ["css", "css3"],
    
    # Web Frameworks & Libraries
    "react": ["react", "reactjs", "react.js"],
    "angular": ["angular", "angularjs"],
    "vue": ["vue", "vuejs", "vue.js"],
    "django": ["django"],
    "flask": ["flask"],
    "fastapi": ["fastapi"],
    "spring boot": ["spring boot", "spring"],
    "node.js": ["node.js", "nodejs", "node"],
    "express": ["express", "express.js"],
    
    # Machine Learning & AI
    "machine learning": ["machine learning", "ml"],
    "deep learning": ["deep learning", "dl"],
    "nlp": ["nlp", "natural language processing"],
    "computer vision": ["computer vision", "cv", "opencv"],
    "transformers": ["transformers", "huggingface", "bert", "gpt", "llm"],
    "tensorflow": ["tensorflow", "tf"],
    "pytorch": ["pytorch"],
    "scikit-learn": ["scikit-learn", "sklearn"],
    "pandas": ["pandas"],
    "numpy": ["numpy"],
    
    # Cloud & DevOps
    "aws": ["aws", "amazon web services"],
    "azure": ["azure"],
    "gcp": ["gcp", "google cloud"],
    "docker": ["docker"],
    "kubernetes": ["kubernetes", "k8s"],
    "jenkins": ["jenkins"],
    "terraform": ["terraform"],
    "linux": ["linux", "unix"],
    "git": ["git", "github", "gitlab"],
    
    # Cybersecurity
    "ethical hacking": ["ethical hacking", "pen testing", "penetration testing", "pentest"],
    "network security": ["network security"],
    "web security": ["web security"],
    "owasp": ["owasp", "owasp top 10"],
    "vulnerability assessment": ["vulnerability assessment", "vulnerability management"],
    "cryptography": ["cryptography", "encryption"],
    "security": ["security", "infosec", "information security"],

    # Databases
    "mongodb": ["mongodb", "mongo"],
    "redis": ["redis"],
    "elasticsearch": ["elasticsearch", "elk"],
    
    # Soft Skills (Harder to match accurately with just keywords, but useful)
    "communication": ["communication", "verbal communication", "written communication"],
    "leadership": ["leadership", "team lead", "mentoring"],
    "problem solving": ["problem solving", "analytical skills"],
    "teamwork": ["teamwork", "collaboration"]
}

def extract_skills(text: str) -> list:
    """
    Extracts skills from text using regex word boundaries to prevent partial matches.
    """
    text = text.lower()
    found_skills = set()

    for canonical, aliases in SKILL_DB.items():
        for alias in aliases:
            # Escape the alias to handle special characters like C++ or Node.js
            # \b matches word boundaries. 
            # Note: \b doesn't work well with +, #, . at the end of words in some regex engines, 
            # so we need to be careful.
            
            # Custom boundary check:
            # If alias contains special chars (c++, c#, node.js), we can't blindly use \b at the end.
            
            escaped_alias = re.escape(alias)
            
            # Pattern logic:
            # 1. Start with a word boundary or start of string
            # 2. Match the alias
            # 3. End with a word boundary or end of string OR a non-word char (like space, comma, newline)
            
            # Simplification: use \b for standard words.
            # For "c++", "c#", etc., we manually handle boundaries if \b fails.
            
            if alias in ["c++", "c#", "node.js", ".net", "c"]:
                 # For 'c', we strictly need boundaries to avoid matching 'c' in 'cat'
                 if alias == "c":
                     pattern = rf"(?:^|\s|[(),.]){escaped_alias}(?:$|\s|[(),.])"
                 else:
                     pattern = rf"(?:^|\s|[(),.]){escaped_alias}(?:$|\s|[(),.])"
            else:
                 pattern = rf"\b{escaped_alias}\b"

            if re.search(pattern, text):
                found_skills.add(canonical)
                # Once a canonical skill is found via one alias, move to next skill
                break

    return list(found_skills)

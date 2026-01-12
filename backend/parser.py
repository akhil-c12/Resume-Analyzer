import re

# Map canonical section names to regex patterns capturing common variations
SECTION_PATTERNS = {
    "summary": r"(summary|profile|professional\s+summary|about\s+me|objective)",
    "skills": r"(skills|technical\s+skills|technologies|competencies|tech\s+stack|core\s+competencies)",
    "experience": r"(experience|work\s+experience|employment|work\s+history|professional\s+experience)",
    "projects": r"(projects|personal\s+projects|academic\s+projects|portfolio)",
    "education": r"(education|academic\s+background|qualifications|certifications)"
}

def split_sections(text: str) -> dict:
    sections = {key: "" for key in SECTION_PATTERNS} # Initialize with empty strings
    text = text.lower()
    
    # Normalize line endings
    text = re.sub(r"\r", "\n", text)
    
    header_matches = []
    
    # Find all headers in the text
    for canonical, pattern in SECTION_PATTERNS.items():
        # Look for the pattern on its own line or with minimal surrounding text
        # \b ensures word boundaries, (?:...)? allows for optional things like colons
        regex = rf"(?m)^\s*{pattern}\s*(?::)?\s*$"
        for match in re.finditer(regex, text):
            header_matches.append({
                "canonical": canonical,
                "start": match.start(),
                "end": match.end()
            })
            
    # Sort matches by position in text
    header_matches.sort(key=lambda x: x["start"])
    
    # Filter out overlapping or duplicate headers (keep first occurrence of each type usually, or sequential?)
    # For simplicity, we'll take the sorted list and extract text between them.
    # If multiple headers of same type appear, we might concatenate or just take the first. 
    # Let's just extract segments based on sorted headers.
    
    for i, match in enumerate(header_matches):
        current_section = match["canonical"]
        content_start = match["end"]
        
        if i + 1 < len(header_matches):
            content_end = header_matches[i + 1]["start"]
        else:
            content_end = len(text)
            
        segment = text[content_start:content_end].strip()
        
        # Append to existing content (in case of split sections) or overwrite
        # Usually resumes have one contiguous section, so overwrite/set is fine.
        # But if we found multiple "Experience" headers, we might want to join them.
        if sections[current_section]:
             sections[current_section] += "\n" + segment
        else:
            sections[current_section] = segment

    return sections
    

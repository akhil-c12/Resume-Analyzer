import pdfplumber
import re

def extract_text(pdf_path):
    full_text=""
    with pdfplumber.open(pdf_path)as pdf:
        for page in pdf.pages:
            text=page.extract_text()
            if text:
            
                text = text.replace("(cid:127)", "-")
                full_text+=text+"\n"
    
    full_text = re.sub(r'\n+', '\n', full_text)
    full_text = re.sub(r'[ \t]+', ' ', full_text)
    
    return full_text.strip()
    
if __name__=="__main__":
    pdf_path=r"C:\Users\chama\Documents\Akhil\Resume.pdf"
    text=extract_text(pdf_path)
    print(text)
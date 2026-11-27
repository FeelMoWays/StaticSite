import re

def extract_title(markdown: str) -> str:
    match = re.search(r"^#(?!#)\s+(.+?)\s*$",markdown,re.MULTILINE)
    if not match:
        raise Exception('No h1 header found in markdown')
    
    return match.group(1).strip()
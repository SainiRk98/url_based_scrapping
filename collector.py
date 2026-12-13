import requests
import re
from bs4 import BeautifulSoup
 
 
def normalize_text(text):
    return re.sub(r"\s+", " ", text).strip()
 
 
def collect_data(url, config):
 
    response = requests.get(
        url,
        headers=config["headers"],
        timeout=config["timeout"]
    )
 
    response.raise_for_status()
 
    soup = BeautifulSoup(response.content, "html.parser")
 
    title_element = soup.select_one("#firstHeading")
 
    title = (
    title_element.get_text()
    if title_element
    else soup.title.get_text() if soup.title else ""
    )
 
    content = None
 
    for selector in config["content_selectors"]:
        content = soup.select_one(selector)
 
        if content is not None:
            break
 
    if content is None:
        raise ValueError("Article content not found")
 
    for selector in config["exclude_selectors"]:
        for element in content.select(selector):
            element.decompose()
 
    excluded_sections = {
        section.casefold()
        for section in config["exclude_sections"]
    }
 
    paragraphs = []
    skip_level = None
 
    elements = content.find_all(config["extract_tags"])
 
    for element in elements:
 
        value = normalize_text(element.get_text())
 
        if re.fullmatch(r"h[1-6]", element.name):
 
            level = int(element.name[1])
 
            if skip_level is not None and level <= skip_level:
                skip_level = None
 
            if value.casefold() in excluded_sections:
                skip_level = level
                continue
 
        if skip_level is not None:
            continue
 
        if element.find_parent("li"):
            continue
 
        if value:
            paragraphs.append(value)
 
    text = "\n\n".join(paragraphs)
 
    if not text:
        raise ValueError("Extracted text is empty")
 
    return {
        "source": url,
        "title": normalize_text(title),
        "text": text
    } 
import requests
from bs4 import BeautifulSoup
from typing import Optional


class WikipediaPage:
    target_word: str = "effervescence"
    
    def __init__(self, keyword: str) -> None:
        self.keyword = keyword
        url = f"https://en.wikipedia.org/wiki/{keyword}"
        
        headers = {
            'User-Agent': 'CS2100-HW8-Bot/1.0 (Educational purposes)'
        }
        
        response = requests.get(url, headers=headers)
        
        if response.status_code != 200:
            raise ValueError(f"No Wikipedia page found for keyword: {keyword}")
        
        soup = BeautifulSoup(response.text, 'html.parser')
        
        content_div = soup.find('div', {'id': 'mw-content-text'})
        if content_div:
            self.text = content_div.get_text()
        else:
            self.text = soup.get_text()
        
        links = set()
        for link in soup.find_all('a', href=True):
            href = link['href']
            if href.startswith('/wiki/') and ':' not in href:
                page_name = href[6:]
                links.add(page_name)
        
        self.links = sorted(list(links))
        
        self.children: list['WikipediaPage'] = []
    
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, WikipediaPage):
            return False
        return self.keyword.lower() == other.keyword.lower()
    
    def __hash__(self) -> int:
        return hash(self.keyword.lower())
    
    def __repr__(self) -> str:
        return self.keyword
    
    def __str__(self) -> str:
        count = self.text.lower().count(self.target_word.lower())
        return f"{self.keyword}: {count} instances of '{self.target_word}'"
    
    def __lt__(self, other: 'WikipediaPage') -> bool:
        self_count = self.text.lower().count(self.target_word.lower())
        other_count = other.text.lower().count(self.target_word.lower())
        return self_count < other_count
    
    def __le__(self, other: 'WikipediaPage') -> bool:
        self_count = self.text.lower().count(self.target_word.lower())
        other_count = other.text.lower().count(self.target_word.lower())
        return self_count <= other_count
    
    def __gt__(self, other: 'WikipediaPage') -> bool:
        self_count = self.text.lower().count(self.target_word.lower())
        other_count = other.text.lower().count(self.target_word.lower())
        return self_count > other_count
    
    def __ge__(self, other: 'WikipediaPage') -> bool:
        self_count = self.text.lower().count(self.target_word.lower())
        other_count = other.text.lower().count(self.target_word.lower())
        return self_count >= other_count

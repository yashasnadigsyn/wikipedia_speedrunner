import lxml
from bs4 import BeautifulSoup
import requests

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'
}

def get_wiki_urls(URL: str) -> list[dict[str, str]]:
    r = requests.get(URL, headers=headers)
    soup = BeautifulSoup(r.content, 'lxml')
    wiki_data = []
    for link in soup.find_all('a'):
        href = link.get('href')
        if href and href.startswith('/wiki/') and ':' not in href:
            url = 'https://en.wikipedia.org' + href
            title = link.get_text().strip() or href.split('/')[-1].replace('_', ' ')
            
            context = link.parent.get_text().strip()[:200] if link.parent else ""
            
            full_text = f"{title}: {context}" if context else title
            
            wiki_data.append({
                'url': url,
                'title': title,
                'text_to_embed': full_text
            })
            
    seen_urls = set()
    unique_data = []
    for item in wiki_data:
        if item['url'] not in seen_urls:
            seen_urls.add(item['url'])
            unique_data.append(item)
            
    return unique_data
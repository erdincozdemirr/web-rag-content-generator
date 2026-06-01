import requests
from bs4 import BeautifulSoup
import re
from ddgs import DDGS
from website_analyzer import get_clean_text_from_url

def search_and_scrape(keyword, max_results=3):
    print(f"🔍 '{keyword}' için Web araması yapılıyor...")
    try:
        ddgs = DDGS()
        search_results = list(ddgs.text(keyword, max_results=max_results))
    except Exception as e:
        print(f"⚠️ Arama hatası: {e}")
        return []

    scraped_data = []
    for i, res in enumerate(search_results, 1):
        url = res.get('href')
        title = res.get('title')
        body_snippet = res.get('body', '')
        print(f"🌐 [{i}] Scraping: {url}")
        
        # Web sayfasından detaylı metni çekmeye çalış
        full_text = get_clean_text_from_url(url)
        # Hata aldıysak snippet ile yetin
        if "Web sitesi içeriği alınamadı" in full_text or len(full_text) < 100:
            full_text = body_snippet
        
        # Metni kısaltıp temizle (bağlam sınırları için)
        full_text = full_text[:1200]
        scraped_data.append({
            'index': i,
            'title': title,
            'url': url,
            'text': full_text
        })
    return scraped_data

def format_context_for_prompt(scraped_list):
    if not scraped_list:
        return ""
    
    formatted = "Aşağıdaki internet üzerinden anlık taranan güncel web sayfalarından elde edilen referans bilgilerdir:\n\n"
    for item in scraped_list:
        formatted += f"Kaynak [{item['index']}]:\n"
        formatted += f"Başlık: {item['title']}\n"
        formatted += f"URL: {item['url']}\n"
        formatted += f"İçerik: {item['text']}\n\n"
    return formatted

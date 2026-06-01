import requests
from bs4 import BeautifulSoup
import re

def get_clean_text_from_url(url):
    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        # <script>, <style> ve <noscript> gibi gereksiz tag’leri kaldır
        for tag in soup(["script", "style", "noscript", "header", "footer", "svg"]):
            tag.decompose()

        # Sadece metin içeren tag’leri al
        text_elements = soup.find_all(["p", "h1", "h2", "h3", "li", "span", "a"])
        combined_text = " ".join([el.get_text(strip=True) for el in text_elements])

        # Gereksiz boşlukları temizle
        cleaned_text = re.sub(r"\s+", " ", combined_text)
        return cleaned_text.strip()

    except Exception as e:
        return f"Web sitesi içeriği alınamadı: {e}"

import re
from llm import call_local_llm

def clean_output(text):
    # Remove markdown styling
    text = text.replace("*", "").replace("`", "")
    lines = text.split('\n')
    cleaned_lines = []
    for l in lines:
        line_lower = l.strip().lower()
        if not line_lower:
            cleaned_lines.append("")
            continue
        # Check if the line is a filler intro/outro
        if (line_lower.startswith('here is') or 
            line_lower.startswith('here are') or 
            line_lower.startswith('sure') or 
            line_lower.startswith('let me know') or 
            line_lower.startswith('işte') or
            line_lower.startswith('aşağıdaki') or
            line_lower.startswith('bu metin') or
            line_lower.startswith('lütfen')):
            continue
            
        # Strip out any source references like [1], [2], [1](URL) etc.
        l = re.sub(r'\[\d+\](\(.*?\))?', '', l)
        
        # Remove emojis and non-standard characters (keep alphanumerics, Turkish chars and basic punctuation)
        # \w matches any word character (including Turkish). \s is space.
        # We also keep common punctuation marks
        l = re.sub(r'[^\w\s,.!?;:()\'"%\-#]', '', l)
        
        cleaned_lines.append(l.strip())
    
    # Reassemble and strip excessive newlines
    result = '\n'.join(cleaned_lines).strip()
    result = re.sub(r'\n{3,}', '\n\n', result)
    return result

def generate_insta_post(keyword, rag_context=None):
    if rag_context:
        prompt = f"""
Sen profesyonel bir sosyal medya uzmanısın.
Görev: Aşağıda verilen bağlamdaki (context) bilgileri kullanarak '{keyword}' hakkında KISA, SEO ve AEO uyumlu bir Instagram gönderi metni yaz.

Kurallar:
- KESİNLİKLE TÜRKÇE YAZ. İngilizce cevap verme.
- KESİNLİKLE EMOJİ KULLANMA.
- KESİNLİKLE [1], [2] gibi kaynakça numaraları veya URL KULLANMA.
- Makale gibi yazma. Doğrudan ilgi çekici kısa bir metin yaz. Maksimum 3-4 cümle.
- Sonuna 3-4 adet uygun hashtag (#) ekle.
- "Here is the post", "İşte metin" gibi giriş/çıkış cümleleri KULLANMA. Doğrudan metni yaz.

Bağlam (Context):
{rag_context}

Şimdi sadece metni üret:
"""
    else:
        prompt = f"""
Sen profesyonel bir sosyal medya uzmanısın.
Görev: '{keyword}' hakkında KISA, SEO ve AEO uyumlu bir Instagram gönderi metni yaz.

Kurallar:
- KESİNLİKLE TÜRKÇE YAZ. İngilizce cevap verme.
- KESİNLİKLE EMOJİ KULLANMA.
- Makale gibi yazma. Doğrudan ilgi çekici kısa bir metin yaz. Maksimum 3-4 cümle.
- Sonuna 3-4 adet uygun hashtag (#) ekle.
- "Here is the post", "İşte metin" gibi giriş/çıkış cümleleri KULLANMA. Doğrudan metni yaz.

Şimdi sadece metni üret:
"""
    return clean_output(call_local_llm(prompt))

from steps.step_insta import generate_insta_post
from web_rag import search_and_scrape, format_context_for_prompt

def agent(keyword, use_rag=False):
    rag_context_text = None
    if use_rag:
        print("\n🌐 [RAG] İnternet taranıyor...")
        context_data = search_and_scrape(keyword)
        rag_context_text = format_context_for_prompt(context_data)
        if rag_context_text:
            print("✅ [RAG] İnternet bağlamı başarıyla oluşturuldu.")
        else:
            print("⚠️ [RAG] Bağlam oluşturulamadı, normal üretime devam ediliyor.")

    mode_str = "AEO (RAG Destekli)" if use_rag else "SEO (Geleneksel)"
    print(f"\n🚀 {mode_str} modunda Instagram Post üretiliyor...")

    print("🔹 İçerik yazılıyor...")
    post_text = generate_insta_post(keyword, rag_context=rag_context_text)
    print("✅ İçerik hazır.")
    
    # Kullanıcı adı oluşturma (ilk 2 kelime, Türkçe karakterler temizlenir)
    words = keyword.split()[:2]
    handle = "_".join(words).lower()
    tr_map = {'ç':'c', 'ğ':'g', 'ı':'i', 'ö':'o', 'ş':'s', 'ü':'u'}
    for tr, en in tr_map.items():
        handle = handle.replace(tr, en)
    import re
    handle = re.sub(r'[^a-z0-9_]', '', handle)
    if not handle:
        handle = "seo_ajani"

    # Wrap in simple HTML card
    html_content = f"""
    <div style="max-width: 600px; margin: 20px auto; padding: 25px; border: 1px solid #e1e8ed; border-radius: 12px; background: #ffffff; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; box-shadow: 0 4px 12px rgba(0,0,0,0.05); overflow: hidden;">
        <div style="display: flex; align-items: center; margin-bottom: 15px; max-width: 100%;">
            <div style="min-width: 40px; width: 40px; height: 40px; border-radius: 50%; background: linear-gradient(45deg, #f09433 0%, #e6683c 25%, #dc2743 50%, #cc2366 75%, #bc1888 100%); margin-right: 15px;"></div>
            <h3 style="margin: 0; color: #262626; font-size: 16px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap;">@{handle}_official</h3>
        </div>
        <p style="white-space: pre-wrap; line-height: 1.6; color: #262626; font-size: 15px; margin-bottom: 15px; word-wrap: break-word;">{post_text}</p>
        <div style="color: #0095f6; font-size: 14px; cursor: pointer;">Daha fazla gör</div>
    </div>
    """

    return html_content

def compare_modes(keyword):
    print("="*50)
    print(f"[{keyword}] İÇİN RAG vs NON-RAG KARŞILAŞTIRMASI (INSTA POST)")
    print("="*50)

    # 1. Non-RAG (Geleneksel SEO)
    html_seo = agent(keyword, use_rag=False)

    # 2. RAG (AEO)
    html_aeo = agent(keyword, use_rag=True)

    # 3. İkisini yan yana gösterecek bir arayüz HTML'i oluştur
    comparison_html = f"""
    <!DOCTYPE html>
    <html lang="tr">
    <head>
        <meta charset="UTF-8">
        <title>RAG vs Non-RAG Insta Karşılaştırması</title>
        <style>
            body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; margin: 0; padding: 20px; background: #fafafa; }}
            h1.main-title {{ text-align: center; color: #262626; margin-bottom: 30px; font-weight: 300; }}
            .container {{ display: flex; gap: 30px; max-width: 1300px; margin: 0 auto; }}
            .column {{ flex: 1; }}
            .column h2 {{ text-align: center; color: #8e8e8e; border-bottom: 1px solid #efefef; padding-bottom: 15px; font-size: 18px; font-weight: 400; }}
        </style>
    </head>
    <body>
        <h1 class="main-title">Anahtar Kelime: <strong>{keyword}</strong></h1>
        <div class="container">
            <div class="column seo">
                <h2>Geleneksel Üretim (RAG Yok)</h2>
                <div class="content">
                    {html_seo}
                </div>
            </div>
            <div class="column aeo">
                <h2>Dinamik Web-RAG (Cevap Motoru / AEO)</h2>
                <div class="content">
                    {html_aeo}
                </div>
            </div>
        </div>
    </body>
    </html>
    """

    with open("seo_aeo_comparison.html", "w", encoding="utf-8") as f:
        f.write(comparison_html)

    print("\n🎉 Karşılaştırma tamamlandı! Çıktı: seo_aeo_comparison.html dosyasına kaydedildi.")

if __name__ == "__main__":
    keyword = input("📝 Anahtar kelimeyi girin: ")
    compare_modes(keyword)

from flask import Flask, render_template, request, render_template_string
from app2 import agent

app = Flask(__name__)

@app.route('/')
def index():
    # Basit bir form dönelim
    html = """
    <!DOCTYPE html>
    <html lang="tr">
    <head>
        <meta charset="UTF-8">
        <title>Web-RAG SEO/AEO İçerik Üretici</title>
        <style>
            body { font-family: Arial, sans-serif; max-width: 800px; margin: auto; padding: 20px; }
            input[type="text"] { width: 100%; padding: 10px; margin: 10px 0; }
            button { padding: 10px 20px; background-color: #4CAF50; color: white; border: none; cursor: pointer; }
            button:hover { background-color: #45a049; }
        </style>
    </head>
    <body>
        <h1>Web-RAG Tabanlı SEO/AEO İçerik Üretim Sistemi</h1>
        <form action="/submit" method="post">
            <label for="keyword">Anahtar Kelime:</label>
            <input type="text" id="keyword" name="keyword" placeholder="Örn: Yapay Zeka" required>
            <br><br>
            <label>
                <input type="checkbox" name="use_rag" value="1" checked> Web-RAG Kullan (AEO Uyumlu)
            </label>
            <br><br>
            <button type="submit">İçerik Üret</button>
        </form>
    </body>
    </html>
    """
    return render_template_string(html)

@app.route('/submit', methods=['POST'])
def submit():
    keyword = request.form.get('keyword')
    use_rag = request.form.get('use_rag') == '1'

    if not keyword:
        return "Lütfen bir anahtar kelime girin.", 400

    try:
        html_output = agent(keyword, use_rag=use_rag)
        return html_output
    except Exception as e:
        return f"<h2>Hata oluştu:</h2><pre>{str(e)}</pre>", 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)

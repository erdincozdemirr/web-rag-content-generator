from rake_nltk import Rake
import nltk
nltk.download('punkt_tab')
nltk.download('stopwords', quiet=True)

def extract_keywords_rake(text, num_keywords=10):
    rake = Rake()
    rake.extract_keywords_from_text(text)
    ranked_phrases = rake.get_ranked_phrases()

    # En anlamlı ilk 10 keyword/grup
    return ranked_phrases[:num_keywords]

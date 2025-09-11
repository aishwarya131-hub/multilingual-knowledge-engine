import streamlit as st
from langdetect import detect
from googletrans import Translator
import requests
import wikipedia
import re

# --- Streamlit Page Config ---
st.set_page_config(page_title="🌍 Multilingual Knowledge Engine", layout="wide")

# --- Title ---
st.markdown("<h1 style='text-align: center; color: #4B0082;'>🌍 AI-Powered Multilingual Knowledge Engine</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-size:16px;'>Ask questions in English, Hindi, Telugu, Kannada, Tamil, etc.</p>", unsafe_allow_html=True)
st.markdown("---")

# --- Session State for History ---
if "history" not in st.session_state:
    st.session_state.history = []

# --- Translator ---
translator = Translator()

# --- Input ---
query = st.text_input("Enter your query:")

if query:
    # Detect language
    lang = detect(query)
    lang_flag = {
        'en':'🇺🇸', 'hi':'🇮🇳', 'te':'🇮🇳', 'kn':'🇮🇳', 'ta':'🇮🇳'
    }.get(lang, '🌐')
    
    st.markdown(f"**Detected Language:** {lang_flag} {lang}")
    
    # Add to history
    st.session_state.history.append(query)
    
    # Translate query to English for processing
    query_en = query if lang=='en' else translator.translate(query, src=lang, dest='en').text
    st.markdown(f"*Query in English for processing:* {query_en}")
    
    # --- Tabs for Results ---
    tab1, tab2 = st.tabs(["Exact Answer 🌟", "Wikipedia Summary 📚"])
    
    # --- Exact Answer (Wikidata) ---
    with tab1:
        match = re.search(r'capital of (.+)', query_en.lower())
        if match:
            entity = match.group(1).strip()
            sparql = f"""
            SELECT ?capitalLabel WHERE {{
              ?country rdfs:label "{entity.title()}"@en.
              ?country wdt:P36 ?capital.
              SERVICE wikibase:label {{ bd:serviceParam wikibase:language "en". }}
            }}
            """
            url = "https://query.wikidata.org/sparql"
            headers = {"Accept": "application/sparql-results+json"}
            response = requests.get(url, params={"query": sparql}, headers=headers)
            data = response.json()
            
            if data["results"]["bindings"]:
                capital = data["results"]["bindings"][0]["capitalLabel"]["value"]
                capital_translated = capital if lang=='en' else translator.translate(capital, src='en', dest=lang).text
                
                st.markdown(f"""
                <div style='
                    background-color:#e6f2ff; 
                    padding:20px; 
                    border-radius:15px; 
                    box-shadow: 2px 2px 10px #aaa;'>
                    <h3>🌟 Answer: {capital_translated}</h3>
                    <p style='font-size:14px;'>Exact fact retrieved from Wikidata.</p>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.warning("No exact answer found. Try rephrasing your question.")
        else:
            st.info("Exact answer available for questions like 'capital of <place>'.")
    
    # --- Wikipedia Summary ---
    with tab2:
        try:
            wikipedia.set_lang(lang)
            results = wikipedia.search(query)
            if results:
                page = results[0]
                summary = wikipedia.summary(page, sentences=3)
                
                with st.expander(f"📖 {page} Summary (click to expand)"):
                    st.markdown(f"""
                    <div style='
                        background-color:#fff0f5; 
                        padding:15px; 
                        border-radius:12px; 
                        box-shadow: 1px 1px 8px #bbb;'>
                        {summary}
                    </div>
                    """, unsafe_allow_html=True)
            else:
                st.warning("No Wikipedia summary found for your query.")
        except Exception as e:
            st.error(f"Error fetching Wikipedia summary: {e}")

# --- Query History Panel ---
if st.session_state.history:
    st.markdown("---")
    st.markdown("### 🕘 Recent Queries")
    for q in reversed(st.session_state.history[-5:]):
        st.write(f"• {q}")

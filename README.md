# ShopEasy Customer Support Chatbot

A RAG chatbot that answers customer questions only from ShopEasy policy documents.

## Files
- app.py: chat interface
- rag.py: loads and searches the FAISS index
- llm.py: calls the Groq API
- config.py: settings
- vector_store/: index.faiss and chunks.json

## Deploy on Streamlit Community Cloud
1. Push these files to GitHub.
2. Create an app and select app.py.
3. In Advanced settings, under Secrets, add: GROQ_API_KEY = "your-key"

## Run locally
Create .streamlit/secrets.toml with the same line, then run:

    pip install -r requirements.txt
    streamlit run app.py

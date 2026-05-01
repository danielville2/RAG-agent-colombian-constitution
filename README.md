
# RAG Agent — Colombian Constitution

Conversational chatbot that answers questions about the Colombian Constitution using Retrieval-Augmented Generation (RAG).

## What does it do?

You can ask questions about the Colombian Constitution and get grounded, context-aware answers. The agent loads the official PDF, splits it, embeds it, and uses OpenAI models to answer your queries.

## How to use locally

1. **Clone the repo & install dependencies**
	```bash
	git clone https://github.com/your-username/rag-agent-colombian-constitution.git
	cd rag-agent-colombian-constitution
	pip install -r requirements.txt
	```

2. **Set up environment variables**
	- Copy `.env.example` to `.env` and add your OpenAI API key:
	  ```bash
	  cp .env.example .env
	  # Edit .env and set OPENAI_API_KEY=your_openai_api_key_here
	  ```

3. **Add the Constitution PDF**
	- Download the Colombian Constitution PDF and place it as:
	  ```
	  data/colombian_constitution.pdf
	  ```

4. **Run the ingestion pipeline (only once, or when PDF changes)**
	```bash
	python3 ingest.py
	```

5. **Start the chatbot**
	```bash
	streamlit run app.py
	```
	Open [http://localhost:8501](http://localhost:8501) in your browser.

---

**Tech:** Python, LangChain, ChromaDB, OpenAI, Streamlit

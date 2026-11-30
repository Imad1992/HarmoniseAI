# HarmoniseAI
Independent interview prototype, inspired by the research problem addressed by Harmony. Not affiliated with or a replacement for Harmony.

## Run
Install Python 3.11, then `pip install -r requirements.txt`. In one terminal run `uvicorn api:app --port 8000`; in another run `streamlit run app.py`. Open http://localhost:8501. First comparison downloads the public MiniLM model; internet is needed initially. API docs: http://localhost:8000/docs. Alternatively run `docker compose up --build`.

## Architecture
Streamlit → FastAPI → SentenceTransformer → cosine similarity → candidate ranking and polarity review → Plotly and CSV export. CSVs should contain a question column; maximum 100 items per dataset. Synthetic examples are built in.

## Interview demo (5 minutes)
1. Explain why differently worded questionnaires are difficult to combine.
2. Compare built-in examples; show scores, heatmap and polarity warning.
3. Change threshold and compare again; explain precision/recall tradeoff.
4. Open API docs and explain separation of UI and backend, Docker and CI.
5. Explain limitations: semantic similarity is not measurement equivalence; expert labels, response scales, timeframes and multilingual validation are future work. Evaluate on held-out questionnaire families using precision, recall, F1 and ranking metrics. No empirical performance claim is made.

## Azure deployment plan (not deployed)
Build the Docker image and push to Azure Container Registry. Deploy API and UI as separate Azure Container Apps using the same image and appropriate startup commands from compose.yaml. Configure API_URL to the API's internal ingress URL, expose only UI publicly, enable monitoring and authentication before real research use. This prototype has no authentication and should only use synthetic or public questionnaire text.

## Tests
`python -m pytest` tests deterministic matching logic without downloading a model. Real-model integration and deployment tests are still required.

## GitHub
Create an empty repository named harmonise-ai, then run:
```
git init
git add .
git commit -m "Initial interview prototype"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/harmonise-ai.git
git push -u origin main
```
Review and understand the AI-assisted code before presenting it; describe your own contributions accurately.

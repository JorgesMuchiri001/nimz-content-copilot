# Nimz Content Copilot

**Nimz** is a multi-agent AI assistant for a Kenyan influencer focused on **Lifestyle, Travel, and Football**, with brand context for **Vaseline, Rexona, and Heineken**.

It generates:
- Trend angles
- Reel ideas
- Reel scripts
- Captions and hashtags
- Brand partnership angles
- Quality review scores
- Saved content concept notes

## Project Structure

```text
nimz-content-copilot-full/
├── app.py
├── streamlit_app.py
├── requirements.txt
├── .env.example
├── config/
│   └── nimz_knowledge_base.json
├── agents/
│   ├── base_agent.py
│   ├── trend_agent.py
│   ├── ideation_agent.py
│   ├── script_agent.py
│   ├── hashtag_agent.py
│   ├── brand_agent.py
│   └── quality_agent.py
├── workflows/
│   └── content_workflow.py
├── data/
│   ├── sample_historical_posts.csv
│   ├── sample_analytics.csv
│   └── sample_trends.csv
├── notebooks/
│   └── nimz_colab_demo.py
└── outputs/
```

## Run Locally

```bash
pip install -r requirements.txt
cp .env.example .env
# Add your OPENAI_API_KEY to .env
python app.py
```

## Run Streamlit UI

```bash
streamlit run streamlit_app.py
```

## Run on Google Colab

1. Upload the ZIP file to Colab.
2. Run:

```python
!unzip nimz-content-copilot-full.zip
%cd nimz-content-copilot-full
!pip install -r requirements.txt
```

3. Add your API key:

```python
import os
os.environ["OPENAI_API_KEY"] = "YOUR_API_KEY_HERE"
```

4. Run:

```python
!python app.py
```

## Notes

This is a RAG-style prototype using a structured knowledge base and sample datasets. It is not fine-tuned yet. To improve it, add real Instagram analytics exports, historical reels, captions, brand campaign performance, and trend data.

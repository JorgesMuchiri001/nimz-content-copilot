import os
import json
import streamlit as st
from dotenv import load_dotenv
from workflows.content_workflow import run_nimz_workflow
from rag_utils import load_csv_context, save_concept_note


load_dotenv()

st.set_page_config(page_title="Nimz Content Copilot", page_icon="🎬", layout="wide")

st.title("🎬 Nimz Content Copilot")
st.caption("Multi-agent AI assistant for Lifestyle, Travel and Football content.")

with open("config/nimz_knowledge_base.json", "r", encoding="utf-8") as f:
    knowledge_base = json.load(f)

with st.sidebar:
    st.header("Nimz Settings")
    st.write("Core pillars: Lifestyle, Travel, Football")
    st.write("Brands: Vaseline, Rexona, Heineken")
    api_key = st.text_input("OpenAI API Key", type="password")
    if api_key:
        os.environ["OPENAI_API_KEY"] = api_key

content_goal = st.text_area(
    "Enter content goal",
    value="Create a Kenyan Instagram Reel concept around football match-day lifestyle that naturally aligns with Vaseline, Rexona or Heineken. Target Kenyan men aged 25-34.",
    height=120
)

if st.button("Generate Content Concept"):
    if not os.getenv("OPENAI_API_KEY"):
        st.error("Please provide your OpenAI API key.")
    else:
        with st.spinner("Nimz agents are working..."):
            context = load_csv_context("data")
            results = run_nimz_workflow(content_goal, knowledge_base, context)
            save_concept_note(results)

        tabs = st.tabs(["Trends", "Ideas", "Script", "Caption", "Brand Fit", "Quality Review"])

        tab_keys = ["trends", "ideas", "script", "caption_hashtags", "brand_fit", "quality_review"]

        for tab, key in zip(tabs, tab_keys):
            with tab:
                st.markdown(results[key])

        st.success("Concept note generated and saved in outputs/nimz_content_concept_note.txt")

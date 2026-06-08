"""Biodiversity Extinction Risk Dashboard"""
import streamlit as st
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent / 'src'))
from main import ExtinctionRiskPredictor

st.set_page_config(page_title="Extinction Risk Prediction", layout="wide")
st.title("🦁 Biodiversity Extinction Risk Prediction")
st.markdown("**Ensemble Learning for Species Extinction Risk Assessment**")

if st.button("🚀 Assess Extinction Risk"):
    predictor = ExtinctionRiskPredictor()
    df = predictor.generate_synthetic_data(n_species=5000)
    metrics = predictor.train(df)
    predictor.export_artifacts('thesis_outputs')
    
    col1, col2, col3 = st.columns(3)
    col1.metric("ROC-AUC", f"{metrics['roc_auc']:.4f}")
    col2.metric("Threatened Species", f"{metrics['threatened_species_identified']}")
    col3.metric("Endangered %", f"{metrics['endangered_percentage']:.1f}%")

st.divider()
artifacts_dir = Path('thesis_outputs')
if (artifacts_dir / 'evaluation_metrics.json').exists():
    with open(artifacts_dir / 'evaluation_metrics.json') as f:
        st.json(json.load(f))

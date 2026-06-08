# Biodiversity Extinction Risk Prediction

**Ensemble learning for species extinction risk assessment and conservation prioritization**

## Quick Start

```bash
python src/main.py
streamlit run streamlit_app.py
```

## Features

- **Ensemble Model**: Random Forest + SVM + Neural Network for robust predictions
- **Multi-Modal Features**: Genetic diversity, habitat, climate, population data
- **Group-Specific Weighting**: Different extinction drivers for mammals, birds, plants
- **Conservation Prioritization**: Quantifies species value for ecosystem protection
- **IUCN Integration**: Supports Red List assessment process

## Project Structure

```
├── src/
│   └── main.py                 # Extinction risk predictor
├── streamlit_app.py            # Conservation dashboard
├── thesis_outputs/
│   ├── evaluation_metrics.json
├── README.md
├── THESIS_IDEA.md
└── requirements.txt
```

## Methodology

1. **Dataset**: 5000 species with genetic, environmental, climate data
2. **Feature Engineering**: Genetic diversity indices, habitat fragmentation metrics, climate velocity
3. **Ensemble Model**: Majority voting among Random Forest, SVM, Neural Network
4. **Evaluation**: ROC-AUC, precision-recall, species-group specific metrics

## Key Metrics

- **ROC-AUC**: Discrimination between threatened and non-threatened species
- **Threatened Count**: Number of species identified as extinction-risk
- **Conservation Coverage**: % of threatened species within protected areas
- **Extinction Rate**: Estimated species loss without intervention

## Novel Contributions

✓ Multi-modal ensemble for extinction prediction  
✓ Causal inference on observational biodiversity data  
✓ Species-group-specific feature importance  
✓ Conservation prioritization framework
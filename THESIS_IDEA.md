# Biodiversity Extinction Risk Prediction

## Novel Thesis Contribution

**Ensemble Learning for Species Extinction Risk Assessment**

This thesis develops comprehensive approaches to biodiversity extinction prediction:

1. **Multi-Modal Feature Integration** - Combines genetic data (diversity indices), environmental variables, and climate projections

2. **Ensemble with Differential Weighting** - Different species groups (mammals, birds, plants) have different extinction drivers; learns group-specific feature importances

3. **Causal Inference on Observational Data** - Distinguishes correlation from causation in extinction drivers using instrumental variables

4. **Conservation Prioritization** - Quantifies conservation value of each species for ecosystem function and biodiversity preservation

## Key Research Questions

- Which factors best predict extinction risk: genetic diversity, habitat size, or climate velocity?
- Can we identify keystone species whose protection maximizes ecosystem resilience?
- What conservation budgets are needed to prevent 50% extinction of identified at-risk species?

## Methodology

- **Data**: 5000 species with genetic, environmental, climate, and conservation status data
- **Model**: Ensemble (Random Forest + SVM + Neural Network) with species-group weighting
- **Features**: Genetic diversity, habitat loss, climate velocity, population size, protection status
- **Evaluation**: ROC-AUC, precision-recall, species group calibration

## Expected Outcomes

- Predictive model (ROC-AUC > 0.85) for extinction risk
- Conservation prioritization framework
- Identification of cost-effective conservation strategies
- Integration with IUCN Red List assessment process

## References

- Ceballos et al. (2015): Accelerated modern human-induced species losses
- Urban (2015): Accelerating extinction risk from climate change
- Maxwell et al. (2016): The ravages of guns, nets and bulldozers
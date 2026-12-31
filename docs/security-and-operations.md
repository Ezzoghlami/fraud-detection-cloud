# Security and Operations

## Required configuration

The API and Streamlit dashboard both require `DATABASE_URL`. Configure it separately
in each deployment service's environment. For local development, copy
`.env.example` to `.env` and supply a database URL. Do not commit the real
value, paste it into issue reports, or include it in screenshots.

**Credential response:** the previous version of this repository contained a
database username and password in source code. Treat that credential as
compromised. Rotate the database password with the database provider, update
the API and dashboard deployment environment variables, and review database
access logs. Removing the value from the current branch does not remove it
from Git history. History rewriting and force-pushing, if required, should be
coordinated with anyone using the repository.

## Model artifact

The API loads the trusted model artifact from the repository-root path
`xgb_fraud_model.pkl`. The artifact is expected to contain a two-item
`(model, decision_threshold)` tuple, and the model must implement
`predict_proba`. Do not load model files from untrusted sources: Python
pickle/joblib artifacts can execute code during deserialization.

The training scripts and deployed inference path must use identical feature
preprocessing and feature ordering. The current repository has a material
preprocessing inconsistency to resolve before relying on predictions:
training scales `Time` and `Amount`, while the API currently submits raw
values to the model. The included root model artifact has not been inspected
or regenerated as part of this change. Validate its training pipeline and
retrain/package the preprocessing transformer with the model before treating
inference results as production-grade.

## Dataset and evaluation

The tracked `data/transactions.csv` is a small synthetic transaction file;
it is not the `creditcard.csv` dataset referenced by the training/evaluation
scripts. Obtain the intended dataset from its legitimate source and place it
locally at the path expected by the pipeline. Do not commit private or
restricted financial data.

The evaluation script in the original project evaluates predictions against
the full dataset and uses a hard-coded threshold. Those metrics should not be
presented as held-out performance. Use a stratified held-out test set and the
threshold selected using training/validation data for credible evaluation.

## Operational checks

- Set `DATABASE_URL` in both the API and dashboard deployment environments.
- Confirm the database schema exists before sending prediction requests.
- Confirm the model artifact is present and matches the expected format.
- Check the API root and `/health` endpoints after deployment.
- Check dashboard database connectivity and verify that an empty database is
  handled as an empty state.
- Do not send real cardholder data to this demonstration application.

## Scope of this change

This document records known limitations; it does not claim that the model has
been retrained, that the preprocessing mismatch has been resolved, that the
database credential has been rotated, or that a production deployment has
been validated.

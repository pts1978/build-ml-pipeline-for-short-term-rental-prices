RESUBMISSION-CHECKLISTE

RESUBMISSION – MINIMUM FOR TONIGHT

[x] 1. Remove the secret
    [x] Revoke/replace the W&B API key
    [x] Remove it from the repo/files
    [x] Check that no secret is left anywhere in the project

[x] 2. Make main.py config-driven
    [x] Ensure test_size comes from config.yaml
    [x] Ensure random_seed comes from config.yaml
    [x] Ensure stratify_by comes from config.yaml
    [x] Remove hard-coded values for these settings

[x] 3. Align config.yaml with the best run
    [x] Verify the best W&B run
    [x] Set max_tfidf_features to the best-run value
    [x] Check other final parameters for consistency
    [x] Make sure config.yaml reflects the actual final release setup

[x] 4. Fix logging and EDA
    [x] Add meaningful logger usage in basic_cleaning
    [x] Add real markdown explanations in EDA.ipynb
    [x] Re-run the notebook from top to bottom
    [x] Save the notebook with clean execution order

[x] 5. Re-run, verify, and resubmit
    [x] Run the full pipeline again
    [x] Verify outputs/artifacts are consistent
    [x] Commit final changes
    [x] Create a new tag (for example 1.0.2)
    [x] Push commits and tag
    [x] Submit again

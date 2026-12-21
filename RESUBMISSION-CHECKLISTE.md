RESUBMISSION-CHECKLISTE

RESUBMISSION – MINIMUM FOR TONIGHT

[ ] 1. Remove the secret
    [x] Revoke/replace the W&B API key
    [x] Remove it from the repo/files
    [x] Check that no secret is left anywhere in the project

[ ] 2. Make main.py config-driven
    [ ] Ensure test_size comes from config.yaml
    [ ] Ensure random_seed comes from config.yaml
    [ ] Ensure stratify_by comes from config.yaml
    [ ] Remove hard-coded values for these settings

[ ] 3. Align config.yaml with the best run
    [ ] Verify the best W&B run
    [ ] Set max_tfidf_features to the best-run value
    [ ] Check other final parameters for consistency
    [ ] Make sure config.yaml reflects the actual final release setup

[ ] 4. Fix logging and EDA
    [ ] Add meaningful logger usage in basic_cleaning
    [ ] Add real markdown explanations in EDA.ipynb
    [ ] Re-run the notebook from top to bottom
    [ ] Save the notebook with clean execution order

[ ] 5. Re-run, verify, and resubmit
    [ ] Run the full pipeline again
    [ ] Verify outputs/artifacts are consistent
    [ ] Commit final changes
    [ ] Create a new tag (for example 1.0.2)
    [ ] Push commits and tag
    [ ] Submit again

--- detaillierte Todoliste ---

[ ] 1. Sicherheitsproblem beheben
    [ ] alten W&B API-Key widerrufen / neu generieren
    [ ] Key aus ShellSetupWorkspace.sh entfernen
    [ ] prüfen, ob noch irgendwo im Repo ein Key steht
    [ ] falls nötig: README / Setup so anpassen, dass Keys nicht im Code liegen

[ ] 2. EDA.ipynb inhaltlich verbessern
    [ ] zu jedem wichtigen Schritt erklärende Markdown-Zellen ergänzen
    [ ] Missing Values beschreiben
    [ ] price-Verteilung / Ausreißer erklären
    [ ] last_review als Datumsfeld erklären
    [ ] Filter 10 bis 350 begründen
    [ ] erklären, warum Imputation nicht hier, sondern später in der Pipeline passiert
    [ ] nach dem Cleaning Ergebnis sichtbar prüfen (z. B. info(), shape, isnull().sum())
    [ ] Notebook komplett von oben nach unten neu ausführen
    [ ] speichern mit sauberer, aufsteigender Zellreihenfolge

[ ] 3. Logging in basic_cleaning ergänzen
    [ ] logger beim Laden des Input-Artefakts verwenden
    [ ] logger beim Anwenden des price-Filters verwenden
    [ ] logger bei der Umwandlung von last_review verwenden
    [ ] logger beim geografischen Filter verwenden
    [ ] logger beim Speichern/Export des Outputs verwenden

[ ] 4. main.py auf config.yaml umstellen
    [ ] prüfen, wo test_size gesetzt wird
    [ ] prüfen, wo random_seed gesetzt wird
    [ ] prüfen, wo stratify_by gesetzt wird
    [ ] sicherstellen, dass diese Werte aus config.yaml kommen
    [ ] keine hart codierten Werte dafür übrig lassen

[ ] 5. config.yaml mit bestem W&B-Run abgleichen
    [ ] besten Run in W&B identifizieren
    [ ] max_tfidf_features auf Best-Run-Wert setzen
    [ ] alle anderen relevanten Parameter ebenfalls vergleichen
    [ ] sicherstellen, dass config.yaml wirklich die finale Release-Konfiguration enthält

[ ] 6. Pipeline erneut ausführen
    [ ] Datenvorbereitung erneut laufen lassen
    [ ] Training erneut laufen lassen
    [ ] Evaluation erneut laufen lassen
    [ ] prüfen, ob alles ohne manuelle Sonderwege reproduzierbar läuft

[ ] 7. Release-Reproduzierbarkeit prüfen
    [ ] sample2-Run erneut ausführen
    [ ] prüfen, ob der Release-Lauf mit der finalen config reproduzierbar ist
    [ ] sicherstellen, dass Artefakte / Outputs konsistent erzeugt werden

[ ] 8. Abschlussprüfung vor Neueinreichung
    [ ] README auf Konsistenz prüfen
    [ ] keine Secrets mehr im Repo
    [ ] Notebook gespeichert
    [ ] Logs vorhanden
    [ ] config final
    [ ] main.py final
    [ ] alles committen
    [ ] neuen Tag erstellen (z. B. 1.0.2)
    [ ] push inkl. Tag
    [ ] neue Einreichung absenden

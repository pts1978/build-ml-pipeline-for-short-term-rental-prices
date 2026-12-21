#!/usr/bin/env python
"""Download a W&B artifact, perform basic cleaning, and log the result."""

import argparse
import logging

import wandb


logging.basicConfig(level=logging.INFO, format="%(asctime)-15s %(message)s")
logger = logging.getLogger()


def go(args):
    run = wandb.init(job_type="basic_cleaning")
    run.config.update(args)

    # Download input artifact. This will also log that this script is using this
    # particular version of the artifact.
    
    import pandas as pd

    artifact_local_path = run.use_artifact(args.input_artifact).file()
    df = pd.read_csv(artifact_local_path)
    logger.info(f"Daten geladen: {args.input_artifact}")

    # Drop outliers
    idx = df['price'].between(args.min_price, args.max_price)
    df = df[idx].copy()
    logger.info(f"Preisfilter angewendet: {args.min_price} zwischen {args.max_price}")

    # Convert last_review to datetime
    df['last_review'] = pd.to_datetime(df['last_review'])
    logger.info("Datumsspalte in Datumformat konvertiert")

    # Implement geographical boundaries
    idx = df["longitude"].between(-74.25, -73.50) & df["latitude"].between(40.5, 41.2)
    df = df[idx].copy()
    logger.info("Filterung nach geografischen Grenzen für NYC durchgeführt")

    import os
    import tempfile
    
    with tempfile.TemporaryDirectory() as tmp_dir:
        # 1. Temporären Dateipfad erstellen
        temp_file = args.output_artifact
        local_path = os.path.join(tmp_dir, temp_file)
        # 2. DataFrame temporär als CSV speichern (index=False verhindert eine unnötige Index-Spalte)
        df.to_csv(local_path, index=False)
        # 3. Neues W&B-Artefakt anlegen
        artifact = wandb.Artifact(
            name=args.output_artifact,
            type=args.output_type,
            description=args.output_description
            )
        # 4. Temporäre CSV-Datei hinzufügen und hochladen
        artifact.add_file(local_path)
        run.log_artifact(artifact)
        logger.info("Bereinigte Daten hochgeladen und in wandb geloggt.")
        # Warten bis der Upload fertig ist, bevor der temporäre Ordner gelöscht wird
        artifact.wait()


    # finish wandb run
    logger.info("Datenbereinigung abgeschlossen")
    run.finish()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Perform basic data cleaning")

    parser.add_argument(
        "--input_artifact",
        type=str,
        help="sample data file",
        required=True,
    )
    parser.add_argument(
        "--output_artifact",
        type=str,
        help="cleaned sample data file",
        required=True,
    )
    parser.add_argument(
        "--output_type",
        type=str,
        help="cleaned data",
        required=True,
    )
    parser.add_argument(
        "--output_description",
        type=str,
        help="date format correction and min-max-filter",
        required=True,
    )
    parser.add_argument(
        "--min_price",
        type=float,
        help="min price filter",
        required=True,
    )
    parser.add_argument(
        "--max_price",
        type=float,
        help="max price filter",
        required=True,
    )

    args = parser.parse_args()
    go(args)

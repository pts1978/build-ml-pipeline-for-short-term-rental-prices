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
    
    ######################
    # YOUR CODE HERE     #
    ######################
    import pandas as pd

    artifact_local_path = run.use_artifact(args.input_artifact).file()
    df = pd.read_csv(artifact_local_path)

    ### start rework
    # Drop outliers
    idx = df['price'].between(min_price, max_price)
    df = df[idx].copy()
    
    # Convert last_review to datetime
    df['last_review'] = pd.to_datetime(df['last_review'])

    # finish wandb run
    run.finish()
    ### end rework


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

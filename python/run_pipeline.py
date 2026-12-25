import subprocess
import sys
from pathlib import Path

from pipeline_logger import get_logger

PROJECT_DIR = Path(__file__).resolve().parent.parent
PYTHON_DIR = PROJECT_DIR / "python"
DBT_DIR = PROJECT_DIR / "financial_data_dbt"

PIPELINE_STAGES = [
    ("CSV Ingestion", "load_csv_to_postgres.py"),
    ("SQL Transformations", "run_sql_pipeline.py"),
    ("Data Quality Validation", "validate_data_quality.py"),
    ("dbt Build and Tests", None),
    ("Delivery File Exports", "export_delivery_files.py"),
    ("Delivery Manifest", "create_delivery_manifest.py"),
]


def run_stage(stage_name, script_name, logger):
    print(f"\n{'=' * 55}")
    print(f"STARTING STAGE: {stage_name}")
    print(f"{'=' * 55}")

    logger.info("Starting stage: %s", stage_name)

    if script_name is None:
        subprocess.run(
            ["dbt", "build"],
            cwd=DBT_DIR,
            check=True,
        )
    else:
        script_path = PYTHON_DIR / script_name

        if not script_path.exists():
            raise FileNotFoundError(
                f"Script not found: {script_path}"
            )

        subprocess.run(
            [sys.executable, str(script_path)],
            cwd=PROJECT_DIR,
            check=True,
        )

    print(f"\nCOMPLETED STAGE: {stage_name}")
    logger.info("Completed stage: %s", stage_name)


def main():
    logger = get_logger()

    logger.info("Financial data pipeline started.")

    print("\nENTERPRISE FINANCIAL DATA PROCESSING PIPELINE")
    print("Starting end-to-end execution...")

    try:
        for stage_name, script_name in PIPELINE_STAGES:
            run_stage(stage_name, script_name, logger)

        print("\n" + "=" * 55)
        print("PIPELINE COMPLETED SUCCESSFULLY!")
        print("=" * 55)

        logger.info("Pipeline completed successfully.")

    except subprocess.CalledProcessError as error:
        print("\nPIPELINE FAILED!")
        print(f"Failed command: {error.cmd}")
        print(f"Exit code: {error.returncode}")

        logger.exception("Pipeline failed during execution.")

        sys.exit(error.returncode)

    except Exception:
        print("\nPIPELINE FAILED!")

        logger.exception("Pipeline failed due to an unexpected error.")

        sys.exit(1)


if __name__ == "__main__":
    main()
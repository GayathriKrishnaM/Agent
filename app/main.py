import json
import logging
from pathlib import Path

from app.parser import extract_text_from_pdf
from app.extractor import extract_fields
from app.validator import validate_fields
from app.router import determine_route
from app.models import ClaimResult


BASE_DIR = Path(__file__).resolve().parents[1]
SAMPLES_FOLDER = BASE_DIR / "samples"
OUTPUT_FOLDER = BASE_DIR / "output"
LOGS_FOLDER = BASE_DIR / "logs"
LOG_FILE = LOGS_FOLDER / "process.log"


def setup_logger():

    LOGS_FOLDER.mkdir(exist_ok=True)

    logger = logging.getLogger("claims_processor")
    logger.setLevel(logging.INFO)

    for handler in logger.handlers[:]:
        handler.close()
        logger.removeHandler(handler)

    handler = logging.FileHandler(
        LOG_FILE,
        mode="a",
        encoding="utf-8"
    )
    handler.setFormatter(
        logging.Formatter(
            "%(asctime)s | %(levelname)s | %(message)s"
        )
    )

    logger.addHandler(handler)
    logger.propagate = False

    return logger


def close_logger(logger):

    for handler in logger.handlers[:]:
        handler.close()
        logger.removeHandler(handler)


def process_file(pdf_path):
    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        raise FileNotFoundError(
            f"File not found: {pdf_path}"
        )

    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError(
            f"Unsupported file type: {pdf_path.name}"
        )

    text = extract_text_from_pdf(str(pdf_path))

    fields = extract_fields(text)

    missing_fields, invalid_fields = validate_fields(fields)

    route, reasoning = determine_route(
        fields,
        missing_fields,
        invalid_fields
    )

    result = ClaimResult(
        extractedFields=fields,
        missingFields=missing_fields,
        recommendedRoute=route,
        reasoning=reasoning
    )

    return result


def run():
    logger = setup_logger()

    try:
        OUTPUT_FOLDER.mkdir(exist_ok=True)

        if not SAMPLES_FOLDER.exists():
            message = (
                f"Samples folder not found: {SAMPLES_FOLDER}"
            )
            logger.error(message)
            print(message)
            return

        pdf_files = sorted(SAMPLES_FOLDER.glob("*.pdf"))

        if not pdf_files:
            message = (
                f"No PDF files found in: {SAMPLES_FOLDER}"
            )
            logger.warning(message)
            print(message)
            return

        logger.info(
            "Run started for %s PDF file(s).",
            len(pdf_files)
        )

        for pdf_path in pdf_files:

            try:
                result = process_file(pdf_path)

                output_file = OUTPUT_FOLDER / f"{pdf_path.stem}.json"

                with output_file.open("w", encoding="utf-8") as f:

                    json.dump(
                        result.model_dump(),
                        f,
                        indent=4
                    )

                print(f"Processed: {pdf_path.name}")
                logger.info(
                    "Processed successfully: %s",
                    pdf_path.name
                )
            except Exception as exc:
                print(f"Failed: {pdf_path.name} -> {exc}")
                logger.error(
                    "Failed to process %s: %s",
                    pdf_path.name,
                    exc,
                    exc_info=True
                )

        logger.info("Run finished.")
    finally:
        close_logger(logger)


if __name__ == "__main__":
    run()

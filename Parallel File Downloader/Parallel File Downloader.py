import argparse
import logging
import os
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from contextlib import contextmanager
from urllib.parse import urlparse

import requests

# -----------------------------
# Logging Configuration
# -----------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler("downloader.log"),
        logging.StreamHandler(sys.stdout),
    ],
)

logger = logging.getLogger(__name__)

# -----------------------------
# Context Manager for Session
# -----------------------------
@contextmanager
def requests_session():
    session = requests.Session()
    try:
        yield session
    finally:
        session.close()

# -----------------------------
# Helper Functions
# -----------------------------
def parse_filename(url):
    parsed = urlparse(url)
    filename = os.path.basename(parsed.path)
    return filename or "downloaded_file"

def download_file(session, url, output_dir):
    filename = parse_filename(url)
    temp_path = os.path.join(output_dir, filename + ".part")
    final_path = os.path.join(output_dir, filename)

    try:
        logger.info(f"Starting download: {url}")

        response = session.get(url, stream=True, timeout=30)
        response.raise_for_status()

        with open(temp_path, "wb") as f:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)

        os.replace(temp_path, final_path)
        logger.info(f"Completed download: {filename}")
        return filename, True

    except Exception as e:
        logger.error(f"Failed download {url}: {e}")
        if os.path.exists(temp_path):
            os.remove(temp_path)
        return url, False

# -----------------------------
# Main Download Logic
# -----------------------------
def download_files(urls, output_dir, workers):
    os.makedirs(output_dir, exist_ok=True)

    completed = 0
    failed = 0

    with requests_session() as session:
        with ThreadPoolExecutor(max_workers=workers) as executor:
            future_to_url = {
                executor.submit(download_file, session, url, output_dir): url
                for url in urls
            }

            for future in as_completed(future_to_url):
                _, success = future.result()
                if success:
                    completed += 1
                else:
                    failed += 1

    logger.info("Download Summary")
    logger.info(f"Successful: {completed}")
    logger.info(f"Failed: {failed}")

# -----------------------------
# CLI Argument Parsing
# -----------------------------
def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Parallel File Downloader"
    )
    parser.add_argument(
        "url_file",
        help="Text file containing URLs (one per line)",
    )
    parser.add_argument(
        "--workers",
        type=int,
        default=4,
        help="Number of parallel download threads (default: 4)",
    )
    parser.add_argument(
        "--output",
        default="downloads",
        help="Output directory (default: downloads)",
    )
    return parser.parse_args()

# -----------------------------
# Entry Point
# -----------------------------
def main():
    args = parse_arguments()

    if not os.path.exists(args.url_file):
        logger.error("URL file does not exist.")
        sys.exit(1)

    with open(args.url_file, "r") as f:
        urls = [line.strip() for line in f if line.strip()]

    if not urls:
        logger.error("No URLs found in file.")
        sys.exit(1)

    logger.info(f"Starting downloads with {args.workers} workers")
    download_files(urls, args.output, args.workers)

if __name__ == "__main__":
    main()
# This script is designed to download files in parallel from a list of URLs provided in a text file.
# It uses threading to handle multiple downloads simultaneously and logs the progress and results.
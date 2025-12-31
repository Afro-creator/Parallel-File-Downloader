PARALLEL FILE DOWNLOADER (Week 12 Python Capstone)

Author: Edwin Koech Based on:
Python 3

  -------------------------------------------------
  PROJECT OVERVIEW
  -------------------------------------------------
  This project is a command-line based Parallel
  File Downloader built as a Week 12 capstone
  project. It demonstrates real-world Python skills
  including multithreading, CLI tools, HTTP
  requests, logging, and clean software design.

  The program downloads multiple files
  simultaneously from URLs provided in a text file.
  -------------------------------------------------

FEATURES

-   Parallel downloads using multithreading
-   Command-line interface using argparse
-   Robust logging (console + log file)
-   Safe file writing using temporary files
-   Error handling and graceful failures
-   Clean, readable, production-style Python code

  -------------------------------------------------
  REQUIREMENTS
  -------------------------------------------------
  - Python 3.8+ - requests library

  Install dependencies: pip install requests
  -------------------------------------------------

USAGE

1.  Create a text file containing URLs (one per line):

    urls.txt

    https://example.com/file1.zip https://example.com/file2.pdf

2.  Run the downloader:

    python downloader.py urls.txt –workers 5 –output downloads

  -------------------------------------------------
  COMMAND-LINE ARGUMENTS
  -------------------------------------------------
  url_file : Text file containing download URLs
  –workers : Number of parallel threads (default:
  4) –output : Output directory (default:
  downloads)

  -------------------------------------------------

PROJECT STRUCTURE

downloader.py -> Main application urls.txt -> Input URLs downloader.log
-> Download logs downloads/ -> Downloaded files

  -------------------------------------------------
  PYTHON CONCEPTS USED
  -------------------------------------------------
  - argparse (CLI tools) - requests (HTTP
  requests) - ThreadPoolExecutor (multithreading) -
  context managers - logging - exception handling -
  file I/O - modular design

  -------------------------------------------------

EXTENSIONS & IMPROVEMENTS

-   Retry mechanism
-   Progress bars (tqdm)
-   Async version using asyncio
-   Resume partial downloads
-   Unit testing with pytest
-   GUI or Web interface

  ---------
  LICENSE
  ---------

This project is for educational purposes.

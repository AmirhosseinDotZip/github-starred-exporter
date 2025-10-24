# GitHub Starred Repositiries Exporter

A simple Python command-line script to fetch all of a GitHub user's starred repositories and export them to `json`, `csv`, or `txt` formats, sorted by star count.

## Features

  * **Fetch All Repos:** Automatically handles GitHub API pagination to fetch *all* starred repositories, not just the first page.
  * **Sort by Stars:** Sorts the complete list of repositories by their star count in descending order.
  * **Multiple Export Formats:** Export the sorted list to `json`, `csv`, and/or `txt`.
  * **Organized Output:** Creates a new directory named after the user (e.g., `./<username>/`) to store the exported files.
  * **Quick Summary:** Prints the Top 5 most-starred repos directly to your console after fetching.

## Requirements

  * Python 3.x
  * `requests` library

## Installation

1.  **Clone or Download:**
    Clone this repository or just download the `github_stars.py` script.

2.  **Install Dependency:**
    The script requires the `requests` library. You can install it using pip:

    ```bash
    pip install requests
    ```

## Usage

You must provide two arguments to run the script: the `--user` and the desired `--formats`.

```bash
python github_stars.py --user <github_username> --formats <format1> [format2]...
```

### Arguments

  * `--user`: **(Required)** The GitHub username to fetch.
  * `--formats`: **(Required)** The file format(s) to export.
      * **Choices:** `json`, `csv`, `txt`
      * You can specify one or multiple formats.

### Example

To fetch all starred repos for the user `octocat` and export them to both `json` and `csv` files:

```bash
python github_stars.py --user octocat --formats json csv
```

#### Example Console Output:

```
Output will be saved in: ./octocat/

Starting to fetch starred repos for octocat...
  ...fetched page 1 (8 repos)
Finished fetching. Found 8 total starred repos.

Sorting repos by star count...

--- Top 5 Starred Repos ---
github/docs (Stars: 16048)
github/github-services (Stars: 1599)
desktop/desktop (Stars: 1000)
electron/electron.atom.io (Stars: 111)
atom/atom (Stars: 100)

--- Exporting Files ---
Successfully exported data to octocat/github_stars.json
Successfully exported data to octocat/github_stars.csv

All tasks complete.
```

This command will create a new directory named `octocat` in your current folder. Inside `octocat/`, you will find two files:

  * `github_stars.json`
  * `github_stars.csv`

## License

This project is licensed under the baniminator License.
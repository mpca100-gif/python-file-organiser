# Python File Organiser

A dependency-free Python automation tool by **Siddharth Singh Sengar** that tidies a messy folder by moving files into category subfolders based on their extension.

## Categories

| Folder | Examples |
| --- | --- |
| Documents | `.pdf`, `.docx`, `.txt`, `.xlsx`, `.csv`, `.pptx` |
| Images | `.jpg`, `.png`, `.gif`, `.svg`, `.webp` |
| Audio | `.mp3`, `.wav`, `.flac` |
| Video | `.mp4`, `.mkv`, `.mov` |
| Archives | `.zip`, `.tar`, `.gz`, `.rar`, `.7z` |
| Code | `.py`, `.js`, `.html`, `.css`, `.ipynb` |
| Others | anything else |

## Features

- `--dry-run` preview so nothing moves until you are happy
- Never overwrites: duplicate names become `name (1).ext`, `name (2).ext`, and so on
- Skips hidden files and existing subfolders
- Prints a summary count per category
- Unit tests included

## Requirements

- Python 3.10 or newer
- No external packages

## Run it

```bash
git clone https://github.com/mpca100-gif/python-file-organiser.git
cd python-file-organiser

# Preview first (recommended)
python file_organiser.py ~/Downloads --dry-run

# Then organise for real
python file_organiser.py ~/Downloads
```

## Example output

```text
Would move: invoice.pdf -> Documents/invoice.pdf
Would move: holiday.jpg -> Images/holiday.jpg
Would move: song.mp3 -> Audio/song.mp3

Summary:
  Audio: 1 file(s)
  Documents: 1 file(s)
  Images: 1 file(s)
```

## Run the tests

```bash
python -m unittest -v
```

## What I learnt

`pathlib`, `shutil`, dictionary-driven categorisation, safe file handling, and testing filesystem code with temporary directories.

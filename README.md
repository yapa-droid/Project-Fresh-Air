# CO₂ Prediction Prototype

This project uses a trained simple linear regression model to estimate CO₂ 30 minutes ahead. It uses the current CO₂ reading as its input.

## Files needed to run it

Keep `model.joblib`, `predict.py`, the `src` folder, and `requirements.txt` together in the project folder. The prediction script also needs `new_data.csv` as its input file.

## Input file

The CSV must include `time` and `co2` columns. Time values should be in UTC, and CO₂ values should be in ppm. The script uses the latest valid CO₂ reading.

## Run the prototype

Run the two commands for your operating system from the project folder.


## Before you start

Install Python 3.14 if it is not already on your computer. Download it from the official [Python website](https://www.python.org/downloads/), then follow the installer instructions for your operating system.

To check that Python is installed, open PowerShell (Windows) or Terminal (macOS/Linux) and enter:

- Windows: `py --version`
- macOS or Linux: `python3 --version`

Continue once the command displays a Python version.

### Windows (PowerShell)

```bash
py -m pip install -r requirements.txt
py predict.py --input new_data.csv
```

### macOS or Linux

```bash
python3 -m pip install -r requirements.txt
python3 predict.py --input new_data.csv
```

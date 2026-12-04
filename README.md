# CO₂ Prediction Prototype

This project uses a trained simple linear regression model to estimate CO₂ 30 minutes ahead. It uses the current CO₂ reading as its input.

## Files needed to run it

Keep `model.joblib`, `predict.py`, the `src` folder, and `requirements.txt` together in the project folder. The prediction script also needs `new_data.csv` as its input file.

## Input file

The CSV must include `time` and `co2` columns. Time values should be in UTC, and CO₂ values should be in ppm. The script uses the latest valid CO₂ reading.

## Before you start

Install Python 3.14 if Python is not already installed. Download it from the official [Python website](https://www.python.org/downloads/).

Check that Python is available by opening PowerShell or Terminal and entering the command for your system:

- Windows: `py --version`
- JupyterHub/Linux: `python --version`
- macOS: `python3 --version`

## Run the prototype

Open PowerShell or Terminal in the project folder. Run the two commands for your system.

### Windows (PowerShell)

```bash
py -m pip install -r requirements.txt
py predict.py --input new_data.csv
```

### JupyterHub or Linux

```bash
python -m pip install -r requirements.txt
python predict.py --input new_data.csv
```

### macOS

```bash
python3 -m pip install -r requirements.txt
python3 predict.py --input new_data.csv
```

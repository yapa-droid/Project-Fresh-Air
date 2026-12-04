
# CO₂ Prediction Prototype

This project uses a trained simple linear regression model to estimate CO₂
30 minutes ahead. It uses the current CO₂ reading as its input.

## Files needed to run it

Keep `model.joblib`, `predict.py`, the `src` folder, and `requirements.txt`
together in the project folder. The prediction script also needs `new_data.csv`
as its input file.

## Input file

The CSV must include `time` and `co2` columns. Time values should be in UTC,
and CO₂ values should be in ppm. The script uses the latest valid CO₂ reading.

## Run the prototype

Run these two commands from the project folder:

```bash
pip install -r requirements.txt
python predict.py --input new_data.csv

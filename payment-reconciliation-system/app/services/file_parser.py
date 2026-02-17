import pandas as pd

def parse_csv(file):
    try:
        df = pd.read_csv(file.file)
        return df
    except Exception as e:
        raise Exception(f"Error parsing CSV: {str(e)}")

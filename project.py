
import sklearn 
import pandas as pd
import numpy as np

from IPython.display import display


games_df = pd.read_json(r"archive\games.json",orient='records').transpose()


# Pre processing

## Check first 5 entries 
display(games_df.head())

## Get name of columns
games_df.columns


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


"""
COLUMNS TO FILTER OUT:

'detailed_description', 'about_the_game', 'short_description',
'reviews', 'header_image', 'website', 'support_url', 'support_email'
'metacritic_url', 'notes'

'full_audio_languages', 'packages'
'screenshots', 'movies'

so a total of 14 columns out of the 39
"""

columns_to_drop = ['detailed_description', 'about_the_game', 'short_description',
            'reviews', 'header_image', 'website', 'support_url', 'support_email',
            'metacritic_url', 'notes','full_audio_languages', 'packages','screenshots', 'movies']

new_df = games_df.drop(columns=columns_to_drop)

new_df = new_df.infer_objects()
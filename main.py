from typing import List

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from pandas import DataFrame


def get_graph_data(path: str, nation: str) -> dict[str, DataFrame]:
    temp_df = pd.read_excel(path)

    # temp_df = temp_df.rename(columns={'Voter Turnout': nation})
    temp_df['Date'] = pd.to_datetime(temp_df['Date'])
    # print(temp_df)
    #
    # if old_df.empty:
    #     return temp_df

    # new_df = pd.merge(left=old_df, right=temp_df, on='Date', how='left', validate='one_to_one')
    return {nation: temp_df}



#  CODE ITSELF
init_path = 'voter_turnout/origional/'

files = {
    "Estonia": 'est_parliament_voter_turnout.xls',
    "Latvia": 'lat_parliament_voter_turnout.xls',
    "Lithuania": 'lit_parliament_voter_turnout.xls'
}



# df = DataFrame({'Date'})
# df = DataFrame()

dateFrames: list[dict[str, DataFrame]] = [{}]
# dates: list[str] = []
# https://www.geeksforgeeks.org/python/how-to-plot-multiple-dataframes-in-subplots-in-python/
figs, axs = plt.subplots(nrows=len(dateFrames)-1, sharex=True, sharey=True)


for key, value in files.items():
    dateFrames.append(get_graph_data(init_path + value, key))


print(dateFrames)

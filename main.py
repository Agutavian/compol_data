from typing import List

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import PercentFormatter
from pandas import DataFrame


def get_graph_data(path: str, nation: str) -> DataFrame:
    temp_df = pd.read_excel(path)

    # temp_df = temp_df.rename(columns={'Voter Turnout': nation})
    temp_df['Date'] = pd.to_datetime(temp_df['Date'])
    # Remove %
    temp_df['Voter Turnout'] = (temp_df['Voter Turnout'].str.strip('%').astype(float))
    # print(temp_df)
    #
    # if old_df.empty:
    #     return temp_df

    # new_df = pd.merge(left=old_df, right=temp_df, on='Date', how='left', validate='one_to_one')
    return temp_df



#  CODE ITSELF
init_path = 'voter_turnout/origional/'

files = {
    "Estonia": ['est_parliament_voter_turnout.xls',"#0073cf"],
    "Latvia": ['lat_parliament_voter_turnout.xls', "#ae222f"],
    "Lithuania": ['lit_parliament_voter_turnout.xls', "#006a44"],
    "Lithuania (Presidential)": ['lit_pres_voter_turnout.xls', "#00d889"]
}



# df = DataFrame({'Date'})
# df = DataFrame()

# dateFrames: list[dict[str, DataFrame]] = [{}]
# dates: list[str] = []
# https://www.geeksforgeeks.org/python/how-to-plot-multiple-dataframes-in-subplots-in-python/
print(len(files))

def get_three_charts():
    figs, axs = plt.subplots(nrows=3, sharex=True, sharey=True, figsize=(8, 10))
    index = 0
    for key, value in files.items():
        data = get_graph_data(init_path + value[0], key)
        print(data)
        axs[index].plot(data['Date'], data['Voter Turnout'], marker='o', linestyle='-', color=value[1], label=key)

        axs[index].set_title(key)
        if key == "Lithuania (Presidential)":
            axs[index].set_title("Lithuania")

        axs[index].legend()
        # axs[index].set_ylim(20,100)
        axs[index].yaxis.set_major_formatter(PercentFormatter(xmax=100))

        # Because we want to merge the lithuania ones, just skip going to the next subplot (Which would cause an overflow anyways) if its lithuania
        if key != "Lithuania":
            index += 1
    plt.tight_layout()
    plt.show()



# https://groups.google.com/g/pydata/c/4g3W77HDILQ?pli=1
def unified_line_chart():
    for key, value in files.items():
        data = get_graph_data(init_path + value[0], key)
        # fig = data.plot.line(x='Date', y='Voter Turnout', axs=axs)
        # axs.plot(data['Date'], data['Voter Turnout'])

        plt.plot(data['Date'], data['Voter Turnout'], linestyle='--', marker='o', color=value[1], label=key)


    plt.ylabel('Voter Turnout %')
    plt.xlabel('Year')
    plt.title('Voter Turnout in the Baltic States')

    plt.legend()
    plt.ylim(30, 100)
    plt.show()


# unified_line_chart()
get_three_charts()


# print(dateFrames)

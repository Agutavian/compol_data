import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import PercentFormatter
from pandas import DataFrame

init_path = 'epart_index/'

def get_graph_data(path: str) -> DataFrame:
    temp_df = pd.read_csv(filepath_or_buffer=path, index_col="Date")

    temp_df = temp_df.T
    temp_df.index = temp_df.index.astype(int)
    temp_df = temp_df.sort_index()

    print(list(temp_df.columns))

    return temp_df

def get_voter_turnout_data(path: str) -> DataFrame:
    temp_df = pd.read_excel(path)

    # temp_df = temp_df.rename(columns={'Voter Turnout': nation})
    temp_df['Date'] = pd.to_datetime(temp_df['Date'])
    # Remove %
    temp_df['Voter Turnout'] = (temp_df['Voter Turnout'].str.strip('%').astype(float))
    print(temp_df['Date'])
    # print(temp_df)
    #
    # if old_df.empty:
    #     return temp_df

    # new_df = pd.merge(left=old_df, right=temp_df, on='Date', how='left', validate='one_to_one')
    return temp_df

files = {
    "Estonia": ['est.csv',"#0073cf"],
    "Latvia": ['lat.csv', "#ae222f"],
    "Lithuania": ['lit.csv', "#006a44"],
}

voter_init_path = 'voter_turnout/origional/'

voter_turnout_files = {
    "Estonia": ['est_parliament_voter_turnout.xls',"#0073cf"],
    "Latvia": ['lat_parliament_voter_turnout.xls', "#ae222f"],
    "Lithuania": ['lit_parliament_voter_turnout.xls', "#006a44"],
    "Lithuania (Presidential)": ['lit_pres_voter_turnout.xls', "#00d889"]
}
def get_three_charts():
    figs, axs = plt.subplots(nrows=3, sharex=True, sharey=True, figsize=(8, 10))
    index = 0
    for key, value in files.items():
        ax = axs[index]
        data = get_graph_data(init_path + value[0])
        # print(data)
        data.index = pd.to_datetime(data.index)
        print(data.index)
        ax.plot(data.index, data['E-Government Development Index value'], marker='o', linestyle='-', color=value[1], label=key)


        ax.set_title(key)
        ax.legend()
        ax.yaxis.set_major_formatter(PercentFormatter(xmax=100))

        # Because we want to merge the lithuania ones, just skip going to the next subplot (Which would cause an overflow anyways) if its lithuania
        if key != "Lithuania":
            index += 1
    figs.suptitle('E-Government Index by Baltic State', fontsize=20)
    plt.xlabel('Year')
    plt.tight_layout()
    plt.show()

def get_three_charts_plus_turnout():
    figs, axs = plt.subplots(nrows=3, sharex=True, sharey=True, figsize=(8, 100))
    index = 0
    for key, value in files.items():
        ax = axs[index]

        data = get_graph_data(init_path + value[0])
        data.index = pd.to_datetime(data.index, format="%Y")

        print(data)
        ax_key = key + " Index Value"
        e_participation_plot = ax.plot(data.index, data['E-Government Development Index value'], marker='o', linestyle='-', color='black', label=ax_key)


        # turnout data
        voter_data = get_voter_turnout_data(voter_init_path + voter_turnout_files[key][0])
        # https://www.geeksforgeeks.org/python/matplotlib-axes-axes-twinx-in-python/
        axs_twin = ax.twinx()
        axs_twin.set_ylabel("Voter Turnout %")
        label = key + " Turnout %"
        voter_turnout_plot = axs_twin.plot(voter_data['Date'], voter_data['Voter Turnout'], marker='o', linestyle='-', color = value[1], label=label)
        # axs_twin.legend()

        ax.set_title(key)
        # ax.legend()
        # axs[index].set_ylim(20,100)
        ax.yaxis.set_major_formatter(PercentFormatter(xmax=100))

        # From https://stackoverflow.com/questions/5484922/secondary-axis-with-twinx-how-to-add-to-legend
        lns = e_participation_plot + voter_turnout_plot
        labs = [l.get_label() for l in lns]
        ax.legend(lns, labs, loc=0)

        # Because we want to merge the lithuania ones, just skip going to the next subplot (Which would cause an overflow anyways) if its lithuania
        if key != "Lithuania":
            index += 1
    figs.suptitle('Voter Turnout Index', fontsize=20)
    plt.xlabel('Year')
    plt.tight_layout()
    plt.show()




def e_part_unified_line_chart():
    for key, value in files.items():
        data = get_graph_data(init_path + value[0])
        # fig = data.plot.line(x='Date', y='Voter Turnout', axs=axs)
        # axs.plot(data['Date'], data['Voter Turnout'])
        print(data)
        plt.plot(data.index, data['E-Government Development Index value'], linestyle='--', marker='o', color=value[1], label=key)




    plt.ylabel('E-Government Development Index')
    plt.xlabel('Year')
    plt.title('E-Government Development Index in the Baltic States')

    plt.legend()
    # plt.ylim(30, 100)
    plt.savefig("graphs/E_gov_index in the Baltic States (2002-2024).png", bbox_inches="tight", pad_inches=0.3, transparent=True)
    plt.show()





def GetEGovIndex():
    e_part_unified_line_chart()
    get_three_charts()
    get_three_charts_plus_turnout()
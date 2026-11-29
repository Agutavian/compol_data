import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import PercentFormatter
from pandas import DataFrame

init_path = 'epart_index/'

def get_e_part_data(path: str) -> DataFrame:
    temp_df = pd.read_csv(filepath_or_buffer=path, index_col="Date")

    temp_df = temp_df.T
    temp_df.index = temp_df.index.astype(int)
    temp_df = temp_df.sort_index()

    print(list(temp_df.columns))

    return temp_df

def get_civil_society_data(path: str) -> DataFrame:
    temp_df = pd.read_csv(path)

    # temp_df = temp_df.rename(columns={'Voter Turnout': nation})
    temp_df['Year'] = pd.to_datetime(temp_df['Year'], format="%Y")
    # Remove %
    # temp_df['Civil society participation index'] = (temp_df['Civil society participation index'].str.strip('%').astype(float))
    # print(temp_df['Date'])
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

civil_society_index_path_init = 'civil_society_index/'




def get_three_charts():
    figs, axs = plt.subplots(nrows=3, sharex=True, sharey=True, figsize=(8, 10))
    index = 0
    for key, value in files.items():
        ax = axs[index]
        data = get_e_part_data(init_path + value[0])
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
    plt.tight_layout()
    plt.show()

def get_three_charts_plus_e_gov():
    figs, axs = plt.subplots(nrows=3, sharex=True, sharey=True, figsize=(8, 10))
    index = 0
    for key, value in files.items():
        ax = axs[index]

        e_part_data = get_e_part_data(init_path + value[0])

        e_part_data.index = pd.to_datetime(e_part_data.index, format="%Y")
        ax.set_ylim(0, 1)
        ax_key = "E-Government Development Index"
        e_participation_plot = ax.plot(e_part_data.index, e_part_data['E-Government Development Index value'], marker='o', linestyle='-', color='black', label=ax_key)


        # civil society data
        civil_society_data = get_civil_society_data(civil_society_index_path_init + files[key][0])
        # https://www.geeksforgeeks.org/python/matplotlib-axes-axes-twinx-in-python/
        axs_twin = ax.twinx()
        axs_twin.set_ylabel("Civil Society Participation Index Score")
        axs_twin.set_ylim(0, 1)
        civil_society_data = civil_society_data.sort_index().loc[:"1990"]
        print("yo")
        label = "Civil Society Index"
        voter_turnout_plot = axs_twin.plot(civil_society_data['Year'], civil_society_data['Civil society participation index'], marker='o', linestyle='-', color = value[1], label=label)
        # axs_twin.legend()

        ax.set_title(key)
        # ax.legend()
        # axs[index].set_ylim(20,100)
        # ax.yaxis.set_major_formatter(PercentFormatter(xmax=100))

        ax.set_ylabel("E-Government Development Index Score")

        # From https://stackoverflow.com/questions/5484922/secondary-axis-with-twinx-how-to-add-to-legend
        lns = e_participation_plot + voter_turnout_plot
        labs = [l.get_label() for l in lns]
        ax.legend(lns, labs, loc=3)

        index += 1

    figs.suptitle('E-Gov./Civil Soc. Part. Index in the Baltic States (2003-2025)', fontsize=15)
    plt.tight_layout()
    plt.savefig("graphs/egov_civilsoc_index.png", bbox_inches="tight", pad_inches=0.3, transparent=True)
    plt.show()




def unified_line_chart():
    fig, ax = plt.subplots()

    for key, (filename, color) in files.items():
        civil = get_civil_society_data(civil_society_index_path_init + filename)
        civil = civil.sort_values('Year')

        ax.plot(civil['Year'],
                civil['Civil society participation index'],
                marker='o', linestyle='-', color=color, label=key)

    ax.set_xlabel('Year')
    ax.set_ylabel('Civil Society Participation Index')
    ax.set_ylim(.4, 1)
    ax.set_title('Civil Society Participation Index in the Baltic States')
    ax.legend()
    plt.tight_layout()
    plt.savefig("graphs/Civil Society in the Baltic States (1990-2024).png", bbox_inches="tight", pad_inches=0.3, transparent=True)
    plt.show()



def GetCivilSocietyGraphs():
    # unified_line_chart()
    get_three_charts_plus_e_gov()
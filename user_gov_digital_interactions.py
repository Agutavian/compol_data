import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import PercentFormatter
from pandas import DataFrame

def get_used_the_internet_for_interaction_with_public_authorities_data() -> DataFrame:
    temp_df = pd.read_csv(filepath_or_buffer='civil society manual/estat_isoc_r_gov_i_en.csv', usecols=["geo", "TIME_PERIOD", "OBS_VALUE"])
    # print(temp_df['TIME_PERIOD'])
    print(temp_df)
    temp_df['TIME_PERIOD'] = pd.to_datetime(temp_df['TIME_PERIOD'], format="%Y")


    return temp_df

def get_estat_data() -> DataFrame:
    temp_df = pd.read_csv(filepath_or_buffer='civil society manual/isoc_ciegi_ac__custom_24477182_linear_2_0.csv', usecols=["geo", "TIME_PERIOD", "OBS_VALUE", "Information society indicator"])
    # print(temp_df['TIME_PERIOD'])
    # print(temp_df)
    temp_df['TIME_PERIOD'] = pd.to_datetime(temp_df['TIME_PERIOD'], format="%Y")


    return temp_df

files = {
    "EE": ['Estonia',"#0073cf"],
    "LV": ['Latvia', "#ae222f"],
    "LT": ['Lithuania', "#006a44"],
}



def get_four_charts_pub_authority_interaction():
    figs, axs = plt.subplots(nrows=3, sharex=True, sharey=True)
    index = 0




    usr_gov_inter_data = get_used_the_internet_for_interaction_with_public_authorities_data()

    for country, group in usr_gov_inter_data.groupby('geo'):
        print(country)
        group = group.sort_values(by='TIME_PERIOD')
        axs[index].plot(group['TIME_PERIOD'], group['OBS_VALUE'], label=files[country][0], color=files[country][1])

        axs[index].set_title("% Used Internet for Interaction with Public Authorities")
        axs[index].legend(loc=0)
        index += 1




    # turnout data
    # voter_data = get_voter_turnout_data(voter_init_path + voter_turnout_files[key][0])
    # # https://www.geeksforgeeks.org/python/matplotlib-axes-axes-twinx-in-python/
    # axs_twin = ax.twinx()
    # axs_twin.set_ylabel("Voter Turnout %")
    # label = key + " Turnout %"
    # voter_turnout_plot = axs_twin.plot(voter_data['Date'], voter_data['Voter Turnout'], marker='o', linestyle='-', color = value[1], label=label)
    # # axs_twin.legend()
    #
    # ax.set_title(key)
    # # ax.legend()
    # # axs[index].set_ylim(20,100)
    # ax.yaxis.set_major_formatter(PercentFormatter(xmax=100))

    # From https://stackoverflow.com/questions/5484922/secondary-axis-with-twinx-how-to-add-to-legend
    # lns = ax
    # labs = [l.get_label() for l in lns]


    # Because we want to merge the lithuania ones, just skip going to the next subplot (Which would cause an overflow anyways) if its lithuania
    # if key != "Lithuania":
    #     index += 1
    figs.suptitle('Citizen/Gov. Online Interaction in the Baltic States', fontsize=15)
    figs.supylabel("% of individuals who used the internet\nfor interaction with public authorities")
    figs.supxlabel("Year")
    plt.show()

def get_four_charts():
    # figs, axs = plt.subplots(2,2, sharex=True, figsize=(9, 9))
    # axs = axs.flatten()
    figs, axs = plt.subplots(4, sharex=True, figsize=(9, 9))
    index = 0

    data = get_estat_data()


    for category_name, category in data.groupby('Information society indicator'):
        print(category_name)
        if (category_name == 'Internet use: interaction with public authorities (last 12 months) (as of 2022)'):
            continue
        for country, group in category.groupby('geo'):
            group = group.sort_values(by='TIME_PERIOD')
            axs[index].plot(group['TIME_PERIOD'], group['OBS_VALUE'], label=files[country][0], color=files[country][1])



        axs[index].set_title(category_name, fontsize=10)
        index += 1

    # Because we want to merge the lithuania ones, just skip going to the next subplot (Which would cause an overflow anyways) if its lithuania
    # if key != "Lithuania":
    #     index += 1
    figs.suptitle('Citizen/Gov. Online Interaction in the Baltic States (2008-2021)', fontsize=15, y=.95)
    figs.supylabel("% of individuals", fontsize=15, x=.05)
    figs.supxlabel("Year", fontsize=15,y=0.047)
    # figs.supxlabel("Year", fontsize=15,y=0.03, x=0.22)
    figs.legend(["Estonia", "Latvia", "Lithuania"], loc="lower center", ncol=10)
    # figs.tight_layout()
    plt.show()

    figs.savefig("graphs/Citizen_Gov. Online Interaction in the Baltic States (2008-2021).png", bbox_inches="tight", pad_inches=0.3, transparent=True)



def GetUsrGovDigitalInteractions():
    # get_four_charts_pub_authority_interaction()
    get_four_charts()
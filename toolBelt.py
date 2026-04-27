## toolbelt file with reusable functions for data analysis

# import pandas
import pandas as pd
import matplotlib.pyplot as plt

def makeHist(df, col):
    """makes a histogram for the given data frame and column

    Args:
        df (data frame): the current pandas data frame that you are working with
        col (string): the column you want to make a histogram of
    """
    plt.hist(df[col],
         color='darkseagreen',
         edgecolor='white')

    plt.title(f'Distribution for {col}')
    plt.xlabel('Value')
    plt.ylabel('Amount')

    plt.show()

def makeFrequencyChart(df, colName, width, height):
    """makes a frequency chart of the the given data frame column

    Args:
        df (data frame): the current pandas data frame that you are working with
        colName (string): the column that you want a frequency chart for
        width (int): the width of the figure
        height (int): the height of the figure
    """
    df[colName].value_counts().plot(kind='bar', figsize=(width, height))
    plt.xlabel(colName, labelpad=14)
    plt.ylabel("Count", labelpad=14)
    plt.title(f"Count of Values In {colName} Column")



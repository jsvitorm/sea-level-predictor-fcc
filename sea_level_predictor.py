import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    df = pd.read_csv('epa-sea-level.csv')

    # Create scatter plot
    plot = plt.scatter(x=df['Year'], y=df['CSIRO Adjusted Sea Level'])

    icsr_slope, icsr_intercept, _, _, _ = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])

    # Create first line of best fit
    x_values = list(range(1880, 2051))
    y_values = [icsr_slope * x + icsr_intercept for x in x_values]
    plt.plot(x_values, y_values, color='red')

    # Create second line of best fit
    df_2000 = df[df['Year'] >= 2000]
    slope_2000, intercept_2000, _, _, _ = linregress(df_2000['Year'], df_2000['CSIRO Adjusted Sea Level'])
    x_values_2 = list(range(2000, 2051))
    y_values_2 = [slope_2000 * x + intercept_2000 for x in x_values_2]


    # Add labels and title
    plt.plot(x_values_2, y_values_2, color='green')
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')
    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()
# Import libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Step 1: Load the CSV data
df = pd.read_csv("fcc-forum-pageviews.csv", parse_dates=['date'], index_col='date')

# Optional: Check first 5 rows
print("First 5 rows of the data:")
print(df.head())

# Step 2: Clean the data by removing top and bottom 2.5% of page views
df = df[(df['value'] >= df['value'].quantile(0.025)) & 
        (df['value'] <= df['value'].quantile(0.975))]

# Optional: Check first 5 rows after cleaning
print("\nFirst 5 rows after cleaning:")
print(df.head())
def draw_line_plot():
    data = df.copy()
    plt.figure(figsize=(12,6))
    plt.plot(data.index, data['value'], color='red')
    plt.title('Daily freeCodeCamp Forum Page Views 5/2016-12/2019')
    plt.xlabel('Date')
    plt.ylabel('Page Views')
    plt.tight_layout()
    plt.savefig('line_plot.png')
    return plt.gcf()
def draw_bar_plot():
    data = df.copy()
    data['year'] = data.index.year
    data['month'] = data.index.month_name()
    df_bar = data.groupby(['year','month'])['value'].mean().unstack()
    months_order = ['January','February','March','April','May','June','July','August',
                    'September','October','November','December']
    df_bar = df_bar[months_order]
    df_bar.plot(kind='bar', figsize=(12,6))
    plt.xlabel('Years')
    plt.ylabel('Average Page Views')
    plt.legend(title='Months')
    plt.tight_layout()
    plt.savefig('bar_plot.png')
    return plt.gcf()
def draw_box_plot():
    data = df.copy()
    data.reset_index(inplace=True)
    data['year'] = data['date'].dt.year
    data['month'] = data['date'].dt.strftime('%b')
    data['month_num'] = data['date'].dt.month
    data = data.sort_values('month_num')
    fig, axes = plt.subplots(1,2, figsize=(15,6))
    sns.boxplot(x='year', y='value', data=data, ax=axes[0])
    axes[0].set_title('Year-wise Box Plot (Trend)')
    axes[0].set_xlabel('Year')
    axes[0].set_ylabel('Page Views')
    sns.boxplot(x='month', y='value', data=data, ax=axes[1])
    axes[1].set_title('Month-wise Box Plot (Seasonality)')
    axes[1].set_xlabel('Month')
    axes[1].set_ylabel('Page Views')
    plt.tight_layout()
    plt.savefig('box_plot.png')
    return plt.gcf()

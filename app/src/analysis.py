import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


# First table data
data1 = {
    'A': [0.428571, 0.857143, 0.642857],
    'B': [0.357143, 1.357143, 1.285714],
    'C': [0.714286, 1.071429, 1.642857]
}

# Second table data
data2 = {
    'A': [57.5, 47.5, 60.0],
    'B': [55.0, 50.0, 52.5],
    'C': [62.5, 37.5, 65.0]
}

# Creating DataFrames
df1 = pd.DataFrame(data1)
df2 = pd.DataFrame(data2)

# Melting DataFrames to have a 'long-form' for Seaborn
df1_melted = df1.melt(var_name='Category', value_name='Values')
df2_melted = df2.melt(var_name='Category', value_name='Values')

# Creating the first violin plot (for the first DataFrame)
plt.figure(figsize=(8, 6))
sns.violinplot(x='Category', y='Values', data=df1_melted, palette="Set2")
sns.stripplot(x='Category', y='Values', data=df1_melted, color='black', size=5, jitter=True)
plt.title('Distribution of Humanness scores')
plt.show()

plt.figure(figsize=(8, 6))
sns.violinplot(x='Category', y='Values', data=df2_melted, palette="husl")
sns.stripplot(x='Category', y='Values', data=df2_melted, color='black', size=5, jitter=True)  # Add individual data points
plt.title('Distribution of Usability scores')
plt.show()
#print(scores)
# sns.violinplot(x=[""])
# Create a figure and axis object

# Create the violin plot
#sns.violinplot(data=scores.melt(id_vars='Participant', var_name='Variable', value_name='Value'), ax=ax)

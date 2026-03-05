import matplotlib.pyplot as plt
import pandas as pd
import os
def dv(output):
    sentiment_score = output
    df = pd.DataFrame(sentiment_score)
    pd.set_option('display.max_rows', None)
    pd.set_option('display.max_columns', None)
    csv_filename = "sentiment_scores.csv"
    df.to_csv(csv_filename, index=False)

    sentiment_scores_df = pd.read_csv('sentiment_scores.csv')

    negative_list = []
    positive_list = []
    neutral_list = []

    for index, row in sentiment_scores_df.iterrows():
        neutral_value = row['compound']
        
        if neutral_value < -0.1:
            negative_list.append(row)
        elif neutral_value > 0.1:
            positive_list.append(row)
        else:
            neutral_list.append(row)

    # Extract the scores for each category (negative, neutral, positive)
    negative_score = sum(entry['negative'] for entry in negative_list)
    neutral_score = sum(entry['neutral'] for entry in neutral_list)
    positive_score = sum(entry['positive'] for entry in positive_list)

    # Labels for the pie chart
    labels = ['Negative', 'Neutral', 'Positive']

    # Values for each category
    values = [negative_score, neutral_score, positive_score]

    # Colors for each category
    colors = ['red', 'gray', 'green']

    # Explode a slice if needed (e.g., 'explode' Neutral)
    explode = (0, 0.1, 0)

    # Create the pie chart
    plt.figure(figsize=(8, 8))
    plt.pie(values, labels=labels, colors=colors, autopct='%1.1f%%', explode=explode, startangle=140)
    plt.axis('equal')  # Equal aspect ratio ensures that the pie chart is circular.

    # Title
    plt.title('Sentiment Distribution')

    # Show the pie chart
    output_directory = 'static\images'

    # Ensure the directory exists, or create it if it doesn't
    os.makedirs(output_directory, exist_ok=True)

    # Save the pie chart to the specified directory with a filename
    plt.savefig(os.path.join(output_directory, 'pie_chart.png'), bbox_inches='tight')


    #pd.reset_option('display.max_rows')
    #pd.reset_option('display.max_columns')


    os.remove('sentiment_scores.csv')


sentiment_scores = [
{'negative': 0.418, 'neutral': 0.582, 'positive': 0.0, 'compound': -0.7841},
{'negative': 0.0, 'neutral': 0.743, 'positive': 0.257, 'compound': 0.0696},
{'negative': 0.0, 'neutral': 0.903, 'positive': 0.097, 'compound': 0.4215},
# Add more sentiment score dictionaries here
]

out = dv(sentiment_scores)

#os.remove('pie_chart.png')
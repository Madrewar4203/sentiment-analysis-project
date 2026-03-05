from youtube_comment_downloader import *
from itertools import islice
from instabot import Bot
import requests
from bs4 import BeautifulSoup as bs
from deep_translator import GoogleTranslator
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import time
from selenium import webdriver
from bs4 import BeautifulSoup
import matplotlib.pyplot as plt
import pandas as pd
import os


from transformers import AutoTokenizer
from transformers import AutoModelForSequenceClassification
from scipy.special import softmax

MODEL = f"cardiffnlp/twitter-roberta-base-sentiment"
tokenizer = AutoTokenizer.from_pretrained(MODEL)
model = AutoModelForSequenceClassification.from_pretrained(MODEL)


def polarity_scores_roboto(sentences):
    sentiment_scores = []
    for sentence in sentences:
        if sentence is not None:      
            encoded_text = tokenizer(sentence, padding=True, truncation=True, return_tensors="pt", max_length=512)
            output = model(**encoded_text)
            scores = output[0][0].detach().numpy()
            scores = softmax(scores)
            scores_dict = {
                'roberta_neg' : scores[0],
                'roberta_neu' : scores[1],
                'roberta_pos' : scores[2]
            }
            sentiment_scores.append(scores_dict)
    return sentiment_scores

def ana(sentences):
    for sentence in sentences:
        outs = polarity_scores_roboto(sentence)
    return outs

def sorturl(url):      
    sliceurl = url[0:15]
    anothersliceurl = url[15:]
    totalurl = sliceurl + anothersliceurl
    
    
    if sliceurl == 'https://www.ama':
        scrapeamazon = scrapeama(totalurl)  
        return scrapeamazon 
    elif sliceurl == 'https://www.you':   
        scrapeyoutube = scrapeyou(totalurl)
        return scrapeyoutube
    elif sliceurl == 'https://www.fac':
        scrapefacebook = scrapefac(totalurl)
        return scrapefacebook
    elif sliceurl == 'https://www.lin':
        scrapelinkedln = scrapelin(totalurl)
        return scrapelinkedln
    elif sliceurl == 'https://www.ins':
        scrapeinstagram = scrapeins(totalurl)
        return scrapeinstagram
    elif sliceurl == 'https://www.fli':
        scrapeflipkart = scrape_reviews(totalurl)
        return scrapeflipkart
    elif sliceurl == 'https://www.twi':
        scrapetwitter = scrapetwi(totalurl)
        return scrapetwitter
    
    else:
        return 'Unknown Domain'


def scrapeama(url):
    link = url
    page = requests.get(link)   #loading the page
    page.content  # the out obtained 
    soup =  bs(page.content, 'html.parser')
    print(soup.prettify())

    rating = soup.find_all('i', class_='review-rating') # to know review rating 
    rate = []                           
    for i in range (0, len(rating)):
        rate.append(rating[i].get_text())#now save the data
    len(rate)
    rate.pop(0)
    review = soup.find_all("span", {"data-hook":"review-body"})
    review_content = []                           
    for i in range (0, len(review)):
        review_content.append(review[i].get_text())#now save the data
    review_content[:] = [reviews.lstrip('\n') for reviews in review_content]
    len(review_content)
    return review_content


 
def scrapeins(url):
    pass


def scrapeyou(url):
    downloader = YoutubeCommentDownloader()
    comments = downloader.get_comments_from_url(url, sort_by=SORT_BY_POPULAR)
    comment_list = []
    for comment in islice(comments, 10):
        comment_text = comment['text'].replace('\n', ' ').replace('\xa0', '').replace('\u200d♂️', '').replace('\u200b', '').replace('\r', '').replace('%', ' percent').replace('\ ','')
        comment_list.append(comment_text)
    comment_dict = comment_list
    return comment_dict
    
    
    
def scrapefac(url):
    pass



def cus_rev(soup):
    reviews = []
    review_blocks = soup.find_all('div', {'class': '_27M-vq'})
    for block in review_blocks:
        sum_elem = block.find('div', {'class': 't-ZTKy'})

        review = sum_elem.text.strip()[:-9]
        
        reviews.append(review)
    return reviews



def scrape_reviews(url):
    driver = webdriver.Chrome()

    reviews = []
    page = 1

    try:
        while True:
            page_url = url + "&page=" + str(page)
            print(page, "st page is scraping")

            # Visit the page using Selenium
            driver.get(page_url)

            # Wait for a few seconds to let the page load
            time.sleep(0.5)

            # Extract the page source
            page_source = driver.page_source

            # Parse the page source with BeautifulSoup
            soup = BeautifulSoup(page_source, "html.parser")

            # Scrape reviews on this page
            page_reviews = cus_rev(soup)

            if not page_reviews:
                break

            reviews.extend(page_reviews)
            page += 1
    except Exception as e:
        print("An error occurred:", str(e))
    finally:
        # Close the Selenium webdriver
        driver.quit()

    return reviews

   
   
    
def scrapetwi(url):
    pass

def scrapelin(url):
    pass


def translate(text_list):
    translator = GoogleTranslator(source='auto', target='en')

    # List of texts to translate
    texts_to_translate = text_list

    translations = []

    # Translate each text and append the translations to the 'translations' list
    for text in texts_to_translate:
        translated_text = translator.translate(text)
        translations.append(translated_text)

    return translations



'''
def analyzer(sentences):
    sentiment_scores = []
    valuue = []
    analyzer = SentimentIntensityAnalyzer()
    for sentence in sentences:
        if sentence is not None:
            vs = analyzer.polarity_scores(sentence)
            value = sentence
            valuue.append(value)
            sentiment_scores.append(vs)
    df = pd.DataFrame(valuue)
    pd.set_option('display.max_rows', None)
    pd.set_option('display.max_columns', None)
    csv_filename = "comments.csv"
    df.to_csv(csv_filename, index=False)
    return sentiment_scores
'''




#---------------------------------------------------------------------DATA VISUALIZATION-------------------------------------------------------------------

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
        neg = row['roberta_neg']
        neu = row['roberta_neu']
        pos = row['roberta_pos']
        
        if neg > 0.3:
            negative_list.append(row)
        elif pos >= 0.3:
            positive_list.append(row)
        elif neu > 0.1:
            neutral_list.append(row)

    # Extract the scores for each category (negative, neutral, positive)
    negative_score = sum(entry['roberta_neg'] for entry in negative_list)
    neutral_score = sum(entry['roberta_neu'] for entry in neutral_list)
    positive_score = sum(entry['roberta_pos'] for entry in positive_list)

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


    pd.reset_option('display.max_rows')
    pd.reset_option('display.max_columns')


    #os.remove('sentiment_scores.csv')

    
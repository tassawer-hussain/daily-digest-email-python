import csv
import random

from tkinter import NO
from urllib import request
import json
import datetime

import tweepy


"""
Retrieve a random quote from the specified CSV file.
"""
def get_random_quote( quotes_file = 'assets/quotes.csv' ):
    # load all quotes from the CSV file
    try:
        with open(quotes_file) as csvfile:
            quotes = [ { 'author': line[0], 'quote': line[1] }  for line in csv.reader(csvfile, delimiter='|') ]

    # use a default quote to help things  turn out for the best
    except Exception as e:
        quotes = [ { 'author': 'Eric Idle',
                    'quote': 'Always Look on the Bright Side of Life.'} ]
        
    return random.choice(quotes)

"""
Retrieve the current weather forecast from OpenWeatherMap.
"""
# default location at Saddar Round About, Lahore Punjab Pakistan
def get_weather_forecast( coords={'lat': 31.5498626, 'lon': 74.3773736} ):
    try:
        # retrieve forcast for specified coordinates.
        api_key = '839ec0712ad7971734cfb8d77295ffc41b38'; # replace with your own API KEY from https://home.openweathermap.org/api_keys
        url = f'https://api.openweathermap.org/data/2.5/forecast?lat={coords['lat']}&lon={coords['lon']}&appid={api_key}&units=metric'

        data = json.load(request.urlopen(url))

        forecast = {
            'city' : data['city']['name'], # city name
            'country': data['city']['country'], # country name
            'periods': list() # list to hold forecast data for future periods
        }

        # populate list with next 9 forecst periods
        for period in data['list'][0:9]:
            forecast['periods'].append(
                {
                    'timestamp': datetime.datetime.fromtimestamp(period['dt']), # time of data forcasted
                    'temp': round( period['main']['temp'] ),
                    # 'description': period['weather'][0]['description'], # Both are same
                    'description': period['weather'][0]['description'].title(),
                    'icon': f'https://openweathermap.org/img/wn/{period['weather'][0]['icon']}.png'
                    # 'icon': f'https://openweathermap.org/img/wn/10d@2x.png'
                }
            )

        return forecast

    except Exception as e:
        print(e)

"""
Retrieve the current trends from Twitter. This is not available in the free version. So not using this function.
"""
def get_twitter_trends(woeid=23424977): # default WOEID for United States. Pakistan 23424922
    try: # retrieve Twitter trends for specified location
        api_key = '01cpvHyjvS9U6sXo51ahgfabd8338' # replace with your own API key
        api_secret_key = '38RYADmh3LHTww9swlMUmpHavjgGNz60nqUnX2DDjnTMbzTAzMkl83'
        auth = tweepy.AppAuthHandler(api_key, api_secret_key)

        # return tweepy.API(auth).trends_place(woeid)[0]['trends'] # NOTE: Tweepy 4.0.0 renamed the 'trends_place' method to 'get_place_trends'

        return tweepy.API(auth).get_place_trends(woeid)[0]['trends']
    
    except Exception as e:
        print(e)

def get_user_tweets(username='Cristiano'): # default WOEID for United States. Pakistan 23424922
    try: # retrieve Twitter trends for specified location
        
        # Replace with your Bearer Token
        BEARER_TOKEN = "AAAAAAAAAAAAAAAAAAAAAMwi1QEAAAAAiCwWWqMLb6hlLUsI3JC4bWEX%2BuM%3DQVzWWITJSivn8uQ7ub04MdY5q8rAN5lPJ6fmY9aXrWGfNc65YT3883"

        # Initialize Tweepy client (v2)
        client = tweepy.Client(bearer_token=BEARER_TOKEN)

        # Twitter username to fetch tweets from
        if username is None:
            username = "elonmusk"  # Example

        # Step 1: Get User ID
        user_response = client.get_user(username=username)
        user_id = user_response.data.id

        # Step 2: Get recent tweets from that user (max 5 allowed in free tier)
        tweets = client.get_users_tweets(id=user_id, max_results=5)

        # Step 3: Print tweets
        # print(f"Recent tweets by @{username}:\n")
        # for tweet in tweets.data:
        #     print(f"- {tweet.text}")
        # user_tweets = list(f"Recent tweets by @{username}:\n")
        user_tweets = [f"Recent tweets by @{username}:\n"]
        for tweet in tweets.data:
            user_tweets.append(f"- {tweet.text}")

        # return client.get_users_tweets(id=user_id, max_results=5)
        return user_tweets
    
    except Exception as e:
        print(e)

"""
Retrieve the summary extract for a random Wikipedia article.
"""
def get_wikipedia_article():
    try: # retrieve random Wikipedia article
        data = json.load(request.urlopen('https://en.wikipedia.org/api/rest_v1/page/random/summary'))

        return {
            'title': data['title'],
            'extract': data['extract'],
            'url': data['content_urls']['desktop']['page']
        }

    except Exception as e:
        print(e)


if __name__ == '__main__':
    
    # ##### test get_random_quote() #####
    # print('\nTesting quote generation...')

    # quote = get_random_quote()
    # print(f' - Random quote is "{quote["quote"]}" - {quote["author"]}')
    
    # quote = get_random_quote(quotes_file = None)
    # print(f' - Default quote is "{quote["quote"]}" - {quote["author"]}')

    # ##### test get_weather_forecast() #####
    # print('\nTesting weather forecast retrieval...')

    # forecast = get_weather_forecast() # get forecast for default location
    # if forecast:
    #     print(f'\nWeather forecast for {forecast["city"]}, {forecast["country"]} is...')
    #     for period in forecast['periods']:
    #         print(f' - {period["timestamp"]} | {period["temp"]}°C | {period["description"]}')

    # austin = {'lat': 30.2748,'lon': -97.7404} # coordinates for Texas State Capitol
    # forecast = get_weather_forecast(coords = austin) # get Austin, TX forecast
    # if forecast:
    #     print(f'\nWeather forecast for {forecast["city"]}, {forecast["country"]} is...')
    #     for period in forecast['periods']:
    #         print(f' - {period["timestamp"]} | {period["temp"]}°C | {period["description"]}')

    # invalid = {'lat': 1234.5678 ,'lon': 1234.5678} # invalid coordinates
    # forecast = get_weather_forecast(coords = invalid) # get forecast for invalid location
    # if forecast is None:
    #     print('Weather forecast for invalid coordinates returned None')


    # ##### test get_twitter_trends() #####
    # print('\nTesting Twitter trends retrieval...')

    # trends = get_twitter_trends() # get trends for default location of United States
    # if trends:
    #     print('\nTop 10 Twitter trends in the United States are...')
    #     for trend in trends[0:10]: # show top ten
    #         print(f' - {trend["name"]}: {trend["url"]}')

    # trends = get_twitter_trends(woeid = 44418) # get trends for London
    # if trends:
    #     print('\nTop 10 Twitter trends in London are...')
    #     for trend in trends[0:10]: # show top ten
    #         print(f' - {trend["name"]}: {trend["url"]}')

    # trends = get_twitter_trends(woeid = 23424922) # get trends for Pakistan
    # if trends:
    #     print('\nTop 10 Twitter trends in Pakistan are...')
    #     for trend in trends[0:10]: # show top ten
    #         print(f' - {trend["name"]}: {trend["url"]}')

    # trends = get_twitter_trends(woeid = -1) # invalid WOEID
    # if trends is None:
    #     print('Twitter trends for invalid WOEID returned None')

    ##### test get_user_tweets() #####
    # get_user_tweets()
    # get_user_tweets(username=None)

    ##### test get_wikipedia_article() #####
    print('\nTesting random Wikipedia article retrieval...')

    article = get_wikipedia_article()
    if article:
        print(f'\n{article["title"]}\n<{article["url"]}>\n{article["extract"]}')

    print(2+2)
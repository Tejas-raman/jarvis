import requests

def get_news():
       url = ('https://newsapi.org/v2/top-headlines?'
              'country=us&'
              'apiKey=API_KEY')
       response = requests.get(url)
       data = response.json()
       articles = data["articles"]
       if not articles:
              print("No news articles found.")
              return
       for article in articles[:5]:
              print(article["title"])
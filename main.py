import requests
from bs4 import BeautifulSoup

url = "https://timesofindia.indiatimes.com/"
header = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.'
}

response = requests.get(url,headers=header)
soup = BeautifulSoup(response.content, "html.parser")

news_heading = soup.find_all(class_="Kt6Pm style_change T5Q6J",limit=10)
news_description = soup.find_all(class_="hEoJ3",limit=10)

def extract_news():
    if not news_heading or not news_description:
        print("No news data found.")
        return
    count = 1
    for heading, description in zip(news_heading,news_description):
        print("\nNews:-",count)
        print("Heading: ",heading.get_text(strip=True))
        print("Description:\n         ",description.get_text(strip=True))
        print("\n"+"*"*50)
        count += 1

extract_news()
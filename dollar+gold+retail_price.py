import requests
from bs4 import BeautifulSoup

def dollar_price():
    print('-' * 50)
    url="https://www.tgju.org/profile/price_dollar_rl"
    r=requests.get(url)
    soup=BeautifulSoup(r.text,"html.parser")

    tit=soup.find('h1',class_='title').text.strip()
    price=soup.find('span',class_='price').text.strip()

    print(f"{tit} --> {price}")
    print('-' * 50)
def Gold_price():
    print('-' * 50)
    url="https://www.tgju.org/profile/geram18"
    r=requests.get(url)
    soup=BeautifulSoup(r.text,"html.parser")
    tit=soup.find('h1',class_='title').text.strip()
    price=soup.find('span',class_='price').text.strip()
    print(f"{tit} --> {price}")
    print('-' * 50)
def seke_price():
    url=["https://www.tgju.org/profile/sekee","https://www.tgju.org/profile/sekeb","https://www.tgju.org/profile/nim","https://www.tgju.org/profile/rob","https://www.tgju.org/profile/retail_gerami"]
    print('-' * 50)
    for i in url:
        r=requests.get(i)
        soup=BeautifulSoup(r.text,"html.parser")
        tit=soup.find('h1',class_='title').text.strip()
        price=soup.find('span',class_='price').text.strip()
        print(f"{tit} --> {price}")
    print('-' * 50)

dollar_price()
Gold_price()
seke_price()
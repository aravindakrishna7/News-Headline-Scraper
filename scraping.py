import requests
from bs4 import BeautifulSoup
url='https://www.bbc.com'
response=requests.get(url)
soup=BeautifulSoup(response.text,'html.parser')
headlines=soup.find_all(['h1','h2','h3'])
with open ('headlines.txt','w') as todayheadlines:
    for headlines in headlines[:10]:
        text = headlines.get_text(strip=True)
        todayheadlines.write(text + '\n')
print('Scraping completed,data is saved in headlines.txt')
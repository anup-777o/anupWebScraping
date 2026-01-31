import requests
from bs4 import BeautifulSoup

#url 
url = 'https://kathmandupost.com/'

#fetching page
res = requests.get(url)
#check if the response is valid 
if res.status_code != 200:
    print('failed to get data')
    exit()
soup = BeautifulSoup(res.text, 'html.parser')
trending_section = soup.find('ul', class_='trending-topics-list')
if not trending_section:
    print("Trending section not found")
    exit()

links = []
for li in trending_section.find_all('li'):
    a_tag = li.find('a')
    if a_tag and a_tag.get('href'):
        links.append(a_tag['href'])




full_links = ['https://kathmandupost.com' + path for path in links]
with open('trending_links.txt', 'a') as f:
    for link in full_links:
        f.write(link + '\n')


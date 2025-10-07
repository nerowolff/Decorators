import re
from functools import wraps
from datetime import datetime
import requests
import bs4
from fake_headers import Headers
import re
from time import sleep
import os


def logger(old_function):
    @wraps(old_function)
    def new_function(*args, **kwargs):
        time = datetime.now()
        args = [*args]
        kwargs = {**kwargs}
        result = old_function(*args, **kwargs)
        if not args:
            args = str('Нет позиционных аргументов')
        if not kwargs:
            kwargs = str('Нет именованных агрументов')
        
        with open('log_web_scrapping.log', 'a', encoding='utf-8') as f:
            f.write(f'Функция {old_function.__name__}\n')
            f.write(f'{time}\n')
            f.write(f'{args}\n')
            f.write(f'{kwargs}\n')
            f.write(f'{result}\n\n\n\n')
        return result

    return new_function

path = 'log_web_scrapping.log'
if os.path.exists(path):
    os.remove(path)

headers = Headers(browser='chrome', os='windows').generate()

KEYWORDS = ['дизайн', 'фото', 'web', 'python']

url = "https://habr.com/ru/articles/"

response = requests.get(url, headers=headers)

@logger
def find_word(KEYWORDS,text):
    for word in KEYWORDS:
            pattern =fr'.*({word}).*'
            result = re.findall(pattern,text, re.I)
            if result:
                return True

if response.status_code == 200:
    soup = bs4.BeautifulSoup(response.text, features='lxml')

    articles_list = soup.select('article.tm-articles-list__item')
    for article in articles_list:
        sleep(2)
        add_= False
        article_head = article.select_one('h2').text
        add_=find_word(KEYWORDS,article_head)
        article_time = article.select_one('time')['title']
        article_text = ''
        article_preview_div = article.select('p')
        link = 'https://habr.com' + article.select_one('a.tm-article-snippet__readmore')['href']
        for art in article_preview_div:
            add_= find_word(KEYWORDS,art.text )
        if add_:
            print(f'<{article_time}> - <{article_head}> - <{link}>')

else:
    print('Страница не найдена')
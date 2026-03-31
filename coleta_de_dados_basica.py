# https://stooq.com/q/d/?i=d&s=%5Ebvp

import requests
#
from bs4 import BeautifulSoup as bs
import pandas as pd # Bibliotecas para trabalhar com dados em forma de tabelas DATA FRAMES
import os
from time import sleep
headers = {

'User-Agent': 'Mozilla/5.0  '

}

url = "https://maisretorno.com/indice/ibov"
print("request: ")

response = requests.get(url, headers=headers)
print(response.text[:600]) # Mostra os primeiros 200 caracteres do HTML
sleep(5)
print("BeatifulSoap: ")

soup = bs(response.text, "html.parser") #fazer uma analise em html (PARSER é um interpretador)
print(soup.prettify()[:600])

print("pandas: ")

df = pd.read_html(url)
print(df[0].head(10))

tabela = df[0]
tabela.to_csv("ibov.csv", index=False)


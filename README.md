# **WEB SCRAPING**

## Após muitas tentativas e erros, consegui uma alternativa para pegar arquivos, não utilizei a referência de site do curso, pórem, apesar de cansativo, fiz minha pesquisa externa e adquiri novas habilidades que serão importantes futuramente. 

código utilizado:


```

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


```
tambem, utilizei de uma de minhas novas habilidades e passei para um arquivo que pode ser utilzado em tabelas, além do que o pandas faz.


# print(response.text[:200]) # Mostra os primeiros 200 caracteres do HTML

texto = "extrair msg de texto"

subtexto = texto[8:]
print(subtexto) #começa a extração  a partir do 8 caractere

subtexto = texto[:11]
print(subtexto) #extrai até o caractere 11

subtexto = texto[8:20]
print(subtexto) #extrai do caratere especificado até o próximo caractere especificado

subtexto = texto[ - 5:]
print(subtexto) #começa a extrair a ordem contraria do, porem, contando com o caractere especifcado

texto = list(range(1,21))

subtexto = texto[8:]
print(subtexto) #começa a extração  a partir do 8 caractere

subtexto = texto[:11]
print(subtexto) #extrai até o caractere 11

subtexto = texto[8:20]
print(subtexto) #extrai do caratere especificado até o próximo caractere especificado

subtexto = texto[ - 5:]
print(subtexto) #começa a extrair a ordem contraria do, porem, contando com o caractere especifcado



# https://stooq.com/q/d/?i=d&s=%5Ebvp

import requests
#
from bs4 import BeautifulSoup
import pandas # Bibliotecas para trabalhar com dados em forma de tabelas DATA FRAMES

# Headers para simular um navegador

headers = {

'User-Agent': 'Mozilla/5.0  '

}

url = 'https://stooq.com/q/d/?i=d&s=%5Ebvp'

response = requests.get(url, headers=headers) # Parece um navegador, não identificando como bot

"""print("<table" in response.text) # Teste importante # Mostra os primeiros 600 caracteres do HTML)"""

"""print(response.text.find("<table")) # Teste importante para achar onde começa a tabela) """

#Não esqueça de escrever tudo corretammente

soup = BeautifulSoup(response.text, "html.parser") #fazer uma analise em html (PARSER é um interpretador)
print(soup.prettify()[:100])

print("pandas: ")

url_dados = pandas.read_html(response.text, flavor="html5lib" [1000])
""""
print(url_dados[0].head(5))"""

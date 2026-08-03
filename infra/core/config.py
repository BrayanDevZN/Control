
"""
Carrega as variaveis de ambiente
"""
from dotenv import load_dotenv

load_dotenv()

"""
Pega as variaveis de ambiente
"""
import os

#Url de conexão com banco de dados
url = os.getenv("url")

#Se não exisitr a variavel de ambiente, ele usa a url padão do sqlalchemy
if url is None:

    #Cria o caminho onde o banco local vai ser armazenado
    os.makedirs("../database/storage")

    url = "sqlite:///../database/storage/control.db"





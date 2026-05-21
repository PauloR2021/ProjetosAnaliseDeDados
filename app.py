from dotenv import load_dotenv
import requests
import pandas as pd
import os
import pyodbc

LISTA = []

def CONEXAO_BANCO():
    
    load_dotenv()
    
    server = os.getenv("DB_SERVER")
    database = os.getenv("DB_DATABASE")
    username = os.getenv("DB_USERNAME")
    password = os.getenv("DB_PASSWORD")
    
    conn = pyodbc.connect(
        f'Driver={{ODBC Driver 17 for SQL Server}};'
        f'Server={server};'
        f'Database={database};'
        'Trusted_Connection=yes;'
        
    )
    
    
    return conn

    

def API_REQUEST():
    url = "https://economia.awesomeapi.com.br/json/last/USD-BRL,EUR-BRL,BTC-BRL"
    resposta = requests.get(url=url)
    dados = resposta.json()
    return dados

def TRATAR_DADOS():
    
    api_response = API_REQUEST()

    for moeda in api_response.values():
        
        LISTA.append({
            "Code" : moeda["code"],
            "Moeda" : moeda["name"], 
            "valor" : float(moeda["bid"]),
            "Data" : moeda["create_date"]
        })
    
    df = pd.DataFrame(LISTA)
    print(df)



TRATAR_DADOS()
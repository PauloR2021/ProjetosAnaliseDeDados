from dotenv import load_dotenv
from datetime import datetime
import requests
import pandas as pd
import os
import pyodbc



load_dotenv()



def conexao_banco():
    server = os.getenv("DB_SERVER")
    database = os.getenv("DB_DATABASE")
    
    conn = pyodbc.connect(
        f'Driver={{ODBC Driver 17 for SQL Server}};'
        f'Server={server};'
        f'Database={database};'
        'Trusted_Connection=yes;'  
    )
    
    return conn

    

def api_request():
    url = "https://economia.awesomeapi.com.br/json/last/USD-BRL,EUR-BRL,BTC-BRL"
    
    response = requests.get(url)
    
    dados = response.json()
    
    return dados

def tratar_dados():
    
    api_response = api_request()
    
    moedas = []

    for moeda in api_response.values():
        
        moedas.append(
            (
                moeda["code"],
                moeda["name"],
                float(moeda["bid"]),
                datetime.strptime(moeda["create_date"], "%Y-%m-%d %H:%M:%S")
                
            )
        )
        
        
    return moedas
        
            
def inserir_dados(dados):
    conn = conexao_banco()
    cursor = conn.cursor()
    
    sql = """
        INSERT INTO moeda (
            Code,
            Moeda,
            Valor,
            Data_Create
        )
        VALUES (?, ?, ?, ?)
    """
    
    cursor.executemany(sql, dados)
    conn.commit()
    
    cursor.close()
    conn.close()
    
    print(f"{len(dados)} registrados com sucesso")


def main():
    try:
        dados = tratar_dados()
        print(dados)
        inserir_dados(dados)
        
    except Exception as error:
        print(f"Erro: {error}")
        
if __name__ == "__main__":
    main()
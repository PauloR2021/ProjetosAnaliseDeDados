import pandas as pd


class Dados:

    def __init__(self):
        
        self.df_produtos = None
        self.df_item = None
        self.df_vendedor = None
        self.df_pagamento = None
        self.lista_dados = []
    
    def baixar_base(self):
        
        self.df_produtos = pd.read_csv("olist_products_dataset.csv")    
        self.df_item = pd.read_csv("olist_order_items_dataset.csv")  
        self.df_vendedor = pd.read_csv("olist_sellers_dataset.csv")
        self.df_pagamento = pd.read_csv("olist_order_payments_dataset.csv")
        
        print("Dados Carregados com Sucesso...")
        
    def mostrar_dados(self):
        
        #Tratando os dados, verificando os comparativos das tabelas
        
        dados = pd.merge(
        self.df_item,
        self.df_produtos,
        on="product_id",
        how="inner"
        )

        dados = pd.merge(
            dados,
            self.df_pagamento,
            on="order_id",
            how="inner"
        )

        dados = pd.merge(
            dados,
            self.df_vendedor,
            on="seller_id",
            how="inner"
        )
        
        #Adicionando as colunas dentro da Lista de Dados sem trtamento de nome
        
        dados_final = dados[[
            "order_id",
            "product_id",
            "product_category_name",
            "product_weight_g",
            "price",
            "seller_id",
            "seller_zip_code_prefix",
            "seller_city",
            "seller_state",
            "shipping_limit_date",
            "payment_sequential",
            "payment_type",
            "payment_installments",
            "payment_value",
            "freight_value"
        ]]

        #Renomeando as colunas
        
        dados_final = dados_final.rename(columns={
            "order_id": "ordem",
            "product_id": "produto_id",
            "product_category_name": "categoria",
            "product_weight_g": "peso",
            "price": "preco",
            "seller_id": "vendedor_id",
            "seller_zip_code_prefix": "codigo_postal",
            "seller_city": "cidade",
            "seller_state": "estado",
            "shipping_limit_date": "data_limite",
            "payment_sequential": "sequencia_pagamento",
            "payment_type": "tipo_pagamento",
            "payment_installments": "parcelas",
            "payment_value": "valor",
            "freight_value": "valor_frete"
        })

        print("Quantidade de registros encontrados:", len(dados_final))

        #Converte o data frame em uma lista de dicionário
        self.lista_dados = dados_final.to_dict("records")
              

if __name__ == "__main__":

    dados = Dados()
    dados.baixar_base()
    dados.mostrar_dados()

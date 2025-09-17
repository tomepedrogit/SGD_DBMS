import pandas as pd
import numpy as np
import psycopg2
import numpy
from psycopg2.extensions import register_adapter, AsIs
def addapt_numpy_float64(numpy_float64):
    return AsIs(numpy_float64)
def addapt_numpy_int64(numpy_int64):
    return AsIs(numpy_int64)
register_adapter(numpy.float64, addapt_numpy_float64)
register_adapter(numpy.int64, addapt_numpy_int64)



df = pd.read_excel(r'C:\Users\pedro\OneDrive\Ambiente de Trabalho\2º ano\SGD\sgd_2021_data_v1.xlsx')

# a é a morada de todos os supermercados

#Tudo isto está por ordem de index
morada_lojas = df["store address"].unique()
numeros_lojas = []
stock_lojas = []
for j in range (len(morada_lojas)):
    for i in range(len(df)):
        if df.iloc[i]["store address"]==morada_lojas[j]:
            numero_loja = df.iloc[i]["store phone"]
            numeros_lojas.append(numero_loja)
            break


for j in range (len(morada_lojas)):
    for i in range(len(df)-1,0,-1):
        if df.iloc[i]["store address"]==morada_lojas[j]:
            stock_lojas.append((df.iloc[i]["store stock"]))
            break




nomes_caixa = []
nif_caixas = []
address_caixas = []
numero_caixas = []
loja_caixas = []
for i in range(len(df)):
    nif_comp = df.iloc[i]["cashier nif"]
    if ((nif_comp not in nif_caixas)==True):
        nif_caixas.append(df.iloc[i]["cashier nif"])
        address_caixas.append(df.iloc[i]["cashier address"])
        numero_caixas.append(df.iloc[i]["cashier phone"])
        loja_caixas.append(df.iloc[i]["store address"])
        nomes_caixa.append(df.iloc[i]["cashier name"])


nomes_clientes = []
nif_clientes = []
address_clientes = []
numero_clientes = []
for i in range(len(df)):
    customer_name = df.iloc[i]["customer name"]
    if customer_name != "Direct Sale":
        nif_compp = df.iloc[i]["customer nif"]
        if ((nif_compp not in nif_clientes)==True):
            nif_clientes.append(df.iloc[i]["customer nif"])
            nomes_clientes.append(customer_name)
            address_clientes.append(df.iloc[i]["customer address"])
            numero_clientes.append(df.iloc[i]["customer phone"])



# nomes_clientes = df["customer name"].unique()
# nif_clientes = []
# address_clientes = []
# numero_clientes = []
# for j in range (len(nomes_clientes)):
#     elem_j = nomes_clientes[j]
#     if elem_j==("Direct Sale"):
#         np.delete(nomes_clientes,j)
#
#
# for j in range (len(nomes_clientes)):
#     for i in range (len(df)):
#         if df.iloc[i]["customer name"]==nomes_clientes[j]:
#             nif_clientes.append(df.iloc[i]["customer nif"])
#             address_clientes.append(df.iloc[i]["customer address"])
#             numero_clientes.append(df.iloc[i]["customer phone"])
#             break



id_produtos = []
tipo_produtos = [0]*196
nome_produtos = [0]*196
preco_produtos = [0]*196
# Como só existem 195 produtos existem
for i in range(196):
    id_produtos.append(i)

id_vistos = []
for j in range (len(df)):
    prod_linha = df.iloc[j]["products"]
    #passar para lista
    prod_linha = str(prod_linha[0:len(prod_linha)])
    prod_linha = eval(prod_linha)
    for i in prod_linha:
        id_i = i["id"]
        if ((id_i not in id_vistos)==True):
            id_vistos.append(id_i)
            tipo_i = i["type"]
            nome_i = i["name"]
            preco_i = i["price"]
            tipo_produtos[id_i]= tipo_i
            nome_produtos[id_i]= nome_i
            preco_produtos[id_i]=preco_i


#id_produtos é tabela com todos os produtos
#tipo_produtos é tabela com todos os tipos ordenados
#nome produtos é a tabela com todos os tipos ordenados
#preco_produtos é a tabela com todos os produtos


id_compra = []
for i in range(len(df)):
    id_compra.append(i)

datas_compras = []
valores_compras = []
loja_compras=[]
numero_loja_compras = []
nif_cashier_compras = []
clientes_compras = []
produtos_compras = []
for j in range(len(df)):
    data_compra_j = df.iloc[j]["purchase date"]
    data_compra_j = str(data_compra_j)
    datas_compras.append(data_compra_j)
    valor_compra_j = df.iloc[j]["purchase value"]
    valores_compras.append(valor_compra_j)
    loja_compra_j = df.iloc[j]["store address"]
    loja_compras.append(loja_compra_j)
    numero_loja_j = df.iloc[j]["store phone"]
    numero_loja_compras.append(numero_loja_j)
    nome_cashier_j = df.iloc[j]["cashier nif"]
    nif_cashier_compras.append(nome_cashier_j)
    cliente_compra_j = df.iloc[j]["customer name"]
    clientes_compras.append(cliente_compra_j)
    produto_compra_j = df.iloc[j]["products"]
    produto_compra_j = str(produto_compra_j[0:len(produto_compra_j)])
    produto_compra_j = eval(produto_compra_j)
    #lista de dicionários com os produtos comprados
    produtos_compras.append(produto_compra_j)







############# COMEÇAR A INSERIR A PARTIR DAQUI#############


connection = psycopg2.connect(user="postgres",
                                  password="postgres",
                                  host="127.0.0.1",
                                  port="5432",
                                  database="Trabalho")
cursor = connection.cursor()

#Inserir lojas
#
# len_lojas = len(morada_lojas)
#
# for i in range (len_lojas):
#     sql_lojas = """INSERT INTO loja (store_adress,store_phone) VALUES (%s,%s)"""
#     record_to_insert = (morada_lojas[i],numeros_lojas[i])
#     cursor.execute(sql_lojas,record_to_insert)
#     connection.commit()
#
#
# # Inserir Produtos
#
#
# for i in range (len(id_compra)):
#     sql_produtos = """INSERT INTO produto (product_id,type,prod_name,price) values (%s,%s,%s,%s)"""
#     record_to_insert = (id_produtos[i],tipo_produtos[i],nome_produtos[i],preco_produtos[i])
#     cursor.execute(sql_produtos,record_to_insert)
#     connection.commit()

# Inserir Stocks
#
#
# stock_lojas_1 = []
# for i in range(len(stock_lojas)):
#     str_i = stock_lojas[i]
#     dic_i = eval(str_i)
#     stock_lojas_1.append(dic_i)
#
# for i in range(len(stock_lojas_1)):
#     morada_loja_i = morada_lojas[i]
#     dic_stock_loja_i = stock_lojas_1[i]
#     for j in dic_stock_loja_i:
#         id_produto_add = j
#         quantidade_prod = dic_stock_loja_i[j]
#         sql_stock = """INSERT INTO stock (quant,produto_product_id,loja_store_adress) VALUES (%s,%s,%s)"""
#         record_to_insert = (quantidade_prod,id_produto_add,morada_loja_i)
#         cursor.execute(sql_stock,record_to_insert)
#         connection.commit()


#Inserir funcionários
# depois de inserir na  tabela funcionarios basta inserir os mesmos valores mais uma key na tabela empregado_caixa para facilitar na prática do modelo
# for i in range(len(nif_caixas)):
#     nome_add = nomes_caixa[i]
#     nif_add = nif_caixas[i]
#     address_add = address_caixas[i]
#     phone_add = numero_caixas[i]
#     loja_add = loja_caixas[i]
#     sql_funcionarios = """INSERT INTO empregado_caixa (funcionarios_nif,cash_nome,cash_phone,cash_address,cash_loja_store_address) VALUES (%s,%s,%s,%s,%s)"""
#     record_to_insert = (nif_add,nome_add,phone_add,address_add,loja_add)
#     cursor.execute(sql_funcionarios,record_to_insert)
#     connection.commit()



#Inserir Clientes
#
# for i in range ( len(nif_clientes)):
#     nome_cliente_add = nomes_clientes[i]
#     nif_cliente_add = nif_clientes[i]
#     address_cliente_add = address_clientes[i]
#     numero_cliente_add = numero_clientes[i]
#     sql_clientes = """INSERT INTO cliente (nome,phone_num,adress,cliente_nif) VALUES (%s,%s,%s,%s)"""
#     record_to_insert = (nome_cliente_add,numero_cliente_add,address_cliente_add,nif_cliente_add)
#     cursor.execute(sql_clientes,record_to_insert)
#     connection.commit()



#
# Inserir Informações das compras
#
# for i in range(len(id_compra)):
#     id_add = id_compra[i]
#     data_compra_add = datas_compras[i]
#     empregado_caixa_compra_add = nif_cashier_compras[i]
#     loja_compra_add = loja_compras[i]
#     value_compra_add = valores_compras[i]
#     sql_tabela_puchase = """INSERT INTO purchase (compra_id,purchase_date,empregado_caixa_funcionarios_nif,loja_store_adress,purchase_value) VALUES (%s,%s,%s,%s,%s)"""
#     record_to_insert = (id_add,data_compra_add,empregado_caixa_compra_add,loja_compra_add,value_compra_add)
#     cursor.execute(sql_tabela_puchase,record_to_insert)
#     connection.commit()

#Inserir infos na tabela que liga  uma compra a um cliente
# for i in range(len(id_compra)):
#     id_add = id_compra[i]
#     cliente_faz_compra = clientes_compras[i]
#     if cliente_faz_compra!="Direct Sale":
#         nif_cliente_compra = df.iloc[i]["customer nif"]
#         sql_tabela_purchase_cliente = """INSERT INTO purchase_cliente (purchase_compra_id,cliente_nif) VALUES (%s,%s)"""
#         record_to_insert = (id_add,nif_cliente_compra)
#         cursor.execute(sql_tabela_purchase_cliente,record_to_insert)
#         connection.commit()


#Inserir infos na tabela que diz a quantidade de um produto numa compra
# for i in range(len(id_compra)):
#     id_compra_i = id_compra[i]
#     produtos_comprados_i = produtos_compras[i]
#     for j in range(len(produtos_comprados_i)):
#         produto_j = produtos_comprados_i[j]
#         id_produto_j = produto_j["id"]
#         quantidade_produto_j = produto_j["quantity"]
#         sql_tabela_quant_prod = """INSERT INTO quant_prod (quantidade,produto_product_id,purchase_compra_id) VALUES (%s,%s,%s)"""
#         record_to_insert = (quantidade_produto_j,id_produto_j,id_compra_i)
#         cursor.execute(sql_tabela_quant_prod,record_to_insert)
#         connection.commit()






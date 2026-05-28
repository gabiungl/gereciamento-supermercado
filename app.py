from fastapi import FastAPI
from pydantic import BaseModel
import csv
import os

app = FastAPI()

#criar o arquivos cvc
file_path1 = "Clientes.csv"
file_path2 = "Produtos.csv"
file_path3 = "OrdemDeVendas.csv"


def read_csv_rows(file_path):
    with open(file_path, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        return [row for row in reader if row and row[0] != 'ID']


def id_exists(file_path, id_value):
    return any(row[0] == str(id_value) for row in read_csv_rows(file_path))

#///////////////csv Clientes//////////////////////
if not os.path.exists(file_path1):    
    with open(file_path1, mode='w', newline='', encoding='utf-8') as file:
        data = [
            ["ID", "NOME", "SOBRENOME", "DATA DE NASCIMENTO", "CPF"]
        ]
        writer = csv.writer(file)
        writer.writerows(data)
else:
    print('O arquivo já existe!')

#///////////////csv Produtos//////////////////////
if not os.path.exists(file_path2):
    with open(file_path2, mode='w', newline='', encoding='utf-8') as file:
        data = [
            ["ID", "NOME", "FORNECEDOR", "QUANTIDADE"]
        ]
        writer = csv.writer(file)
        writer.writerows(data)
else:
    print('O arquivo já existe!')
    
#///////////////csv OrdemDeVendas//////////////////////
if not os.path.exists(file_path3):
    with open(file_path3, mode='w', newline='', encoding='utf-8') as file:
        data = [
            ["ID DA ORDEM", "CLIENTE", "PRODUTO"]
        ]
        writer = csv.writer(file)
        writer.writerows(data)
else:
    print('O arquivo já existe!')

class Cliente(BaseModel):
    id: int
    nome: str
    sobrenome: str
    data_de_nascimento: str
    cpf: str

class Produto(BaseModel):
    id: int
    nome: str
    fornecedor: str
    quantidade: int

class OrdemDeVendas(BaseModel):
    id_da_ordem: int
    cliente: int
    produto: int

#/////////////////////Clientes////////////////////////
@app.get("/clientes")
def clientes():
    Clientes = {}
    with open(file_path1, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] == 'ID':
                continue
            else:
                Clientes[row[0]] = [row[1], row[2], row[3], row[4]]

    return Clientes

@app.get("/clientes/{clientes_id}")
def read_client(clientes_id:str):
    with open(file_path1, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] == clientes_id:
                return {row[0]: [row[1], row[2], row[3], row[4]]}
            
    return {"ERRO":"ID não localizado"}


@app.post("/add_cliente")
async def add_cliente(cliente:Cliente):
    if id_exists(file_path1, cliente.id):
        return {"ERRO": "ID já existe"}

    with open(file_path1, mode='a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow([cliente.id, cliente.nome, cliente.sobrenome, cliente.data_de_nascimento, cliente.cpf])

    Clientes = {}
    with open(file_path1, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] == 'ID':
                continue
            else:
                Clientes[row[0]] = row[1], row[2], row[3], row[4]

    return Clientes

@app.put("/edit_cliente")
async def edi_cliente(cliente:Cliente):
    data = [
        ["ID", "NOME", "SOBRENOME", "DATA DE NASCIMENTO", "CPF"]
    ]
    
    Clientes = {}

    with open(file_path1, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] == 'ID':
                continue
            else:
                data.append(row)
        
        cont = False
        for linha in data:
            if linha[0] == str(cliente.id):
                linha[1] = cliente.nome
                linha[2] = cliente.sobrenome
                linha[3] = cliente.data_de_nascimento
                linha[4] = cliente.cpf
                cont = True
        
        if cont != True:
            return {"ERRO":"ID informado não existe"}
            
        with open(file_path1, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerows(data)
        
        with open(file_path1, mode='r', newline='', encoding='utf-8') as file:
            reader = csv.reader(file)
            for row in reader:
                if row[0] == 'ID':
                    continue
                else:
                    Clientes[row[0]] = row[1], row[2], row[3], row[4]

        return Clientes

@app.delete("/del_cliente/{cliente_id}")
def del_cliente(cliente_id:str):
    data = [
        ["ID", "NOME", "SOBRENOME", "DATA DE NASCIMENTO", "CPF"]
    ]
    
    Clientes = {}

    with open(file_path1, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] == 'ID':
                continue
            else:
                data.append(row)
    
    cont = False
    for linha in data:
        if linha[0] == cliente_id:
            data.pop(data.index(linha))
            cont = True

    if cont != True:
        return {"ERRO":"ID informado não existe"}        
    
    with open(file_path1, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerows(data)
    
    with open(file_path1, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        for row in reader:  
            if row[0] == 'ID':
                continue
            else:
                Clientes[row[0]] = row[1]

    return Clientes

#/////////////////////Produtos////////////////////////
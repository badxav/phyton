import json
def bienvenido(nombre):
    print(f'Bienvenido {nombre}')
def suma():
    4000+2

bienvenido(xav)

def gastos():
    cantidad= input('cuantos gastos quieres ingresar?')
    for i in range (int(cantidad)):
        input(f'ingrese cantidad {i}:')

def read_data():
    with open('data.json','r') as file:
        config = json.load(file)
        return config
    
def save_data(data):
    with open ('data.json', 'w') as file:
        json.dump(data,file)

datos =read_data

def sumar_saldo(valor):
    config= read_data()
    config['saldo']+= valor

sumar_saldo(220)

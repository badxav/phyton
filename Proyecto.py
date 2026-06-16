import json
acumulador = 0
i=0
with open("data.json","r") as file:
    config = json.load(file)
    print(config)
for i in range (config['intentos']):
    if(i==config['intentos']):
        print('Usuario bloqueado')
        break

    user = input('usuario: ')
    password = input('contrasena: ')

    if(user == config['usuario']):
        if(password == config['clave']):
            print('te logeaste', config['usuario'])


            while(True):
            
                print('Bienvenido a tu gestor de cuentas\n')
                print('Pulse A para ingresar sus gastos\n')
                print('Pulse B para ingresar sus ingresos\n')
                print('Pulse C para ver su balance\n')
                print('Pulse D para salir\n')
                opcion = input('Ingrese una opcion')
                if (opcion =='A' or opcion =='a'):
                    cantidad_de_gastos = input('cuantos gastos quieres ingresar ?')
                    datos = list()
                    for i in range(int(cantidad_de_gastos)):
                        item ={
                                 'gasto':input('ingresa el gasto '+ str(i+1) +': '),
                                'desc': input('Concepto: ' +str(i+1)+ ': ')
                               
                               }
                        datos.append (item)
                        acumulador += float(item['gasto']) #acumulador+=i\acumulador= acumulador + int(i)

                    
            
                    if (acumulador)<config['saldo']:
                        config['saldo']-=float(acumulador)
                        with open('crea.json', 'r') as file:
                             registro = json.load(file)
                        for i in datos:
                            registro.append(i)

                        with open('crea.json', 'w') as file:
                            json.dump(registro, file)
                         


                
                        print('Se actualizo el saldo en data.json')
                        print('haz gastado',acumulador)
                        with open('data.json', 'w') as file:
                            json.dump  (config , file)
                    

                    else:
                        print ('te excediste de gastos')
                        

                        
                if (opcion == 'B' or opcion == 'b'):
                    ingresos = input ('Cuantas ganancias quieres ingresar?')
                    datos2 = list()

                    for i in range(int(ingresos)):
                        item = {
                            'bono' : input('ingresa el ingreso '+ str(i+1) +': '),
                            'desc' : input('Concepto: ')
                            }
                        datos2.append(item)
                
            
                        acumulador += float(item['bono']) #acumulador+=i\acumulador= acumulador + int(i)
                    if(acumulador>=0):
                        config['saldo']+= float(acumulador)
                        with open("crea.json", "r") as file:
                            registro2 = json.load(file)
                        for i in datos2:
                            registro2.append(i)
                        with open ('crea.json','w') as file:
                            json.dump (registro2, file)

                            print('Se actualizó el saldo en data.json')
                            print('haz ganado' , acumulador)
                            with open ('data.json', 'w') as file:
                                json.dump (config, file)
                    else:
                        print ('signo incorrecto')

                if (opcion == 'C' or opcion == 'c'):
                    with open("data.json","r") as file:
                        config = json.load(file)
                        print('Tu saldo actual es de: ',config['saldo'])
                    

                if (opcion == 'D' or opcion == 'd'):
                    print ('Nos vemos pronto')
                    break
        else:
            print('clave incorrecta')

    else:
        print('usuario incorrecto')

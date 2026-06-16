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


            while(True):
            
                print('te logeaste', config['usuario'])
                print('Bienvenido a tu gestor de cuentas\n')
                print('Pulse A para ingresar sus gastos\n')
                print('Pulse B para ingresar sus ingresos\n')
                print('Pulse C para ver su balance\n')
                print('Pulse D para salir\n')
                opcion = input('Ingrese una opcion')
                if (opcion =='A' or opcion =='a'):
                    cantidad_de_gastos = input('cuantos gastos quieres ingresar ?')
                    for i in range(int(cantidad_de_gastos)):
                        gasto = input('ingresa el gasto '+ str(i+1) +': ')
                        desc = input('Concepto: ')
            
                        acumulador += int(gasto) #acumulador+=i\acumulador= acumulador + int(i)
                        config['saldo']= -int(acumulador)
                        with open("data.json", "w") as file:
                            json.dump(config, file)
                        print('Se actualizó el saldo en data.json')
                        print('haz gastado',acumulador)
                        with open('crea.json', 'r') as file:
                         fkfkdfk = json.load(file)
                        gastos = {
                            'gasto': int(acumulador),
                            'descripcion': desc,
                            'tipo' : '-'
                        }
                        

                        
                if (opcion == 'B' or opcion == 'b'):
                    ingresos = input ('Cuantas ganancias quieres ingresar?')

                    for i in range(int(ingresos)):
                        bono = input('ingresa el ingreso '+ str(i+1) +': ')
                        desc = input('Concepto: ')
            
                        acumulador += int(bono) #acumulador+=i\acumulador= acumulador + int(i)
                        config['saldo']= +int(bono)
                        with open("data.json", "w") as file:
                            json.dump(config, file)
                        print('Se actualizó el saldo en data.json')
                        print('haz ganado' ,bono)
                        with open('crea.json', 'r') as file:
                         fkfkdfk = json.load(file)
                        gastos = {
                            'gasto': int(acumulador),
                            'descripcion': desc,
                            'tipo' : '-'
                        }

                if (opcion == 'C' or opcion == 'c'):
                    #dinero = input('cuanto dinero tienes?')
                    cantidad_de_gastos = input('cuantos gastos quieres ingresar ?')
                    for i in range(int(cantidad_de_gastos)):
                        gasto = input('ingresa el gasto '+ str(i+1) +': ')
            
                        acumulador += int(gasto) #acumulador+=i\acumulador= acumulador + int(i)
                    total = config['saldo'] - acumulador
                    print ('te quedan', (total))
                if (opcion == 'D' or opcion == 'd'):
                    print ('Nos vemos pronto')
                    break
        else:
            print('clave incorrecta')

    else:
        print('usuario incorrecto')



    
#repetir usuario de contrase;a de primero, y en bucle el while de menu de opciones



          


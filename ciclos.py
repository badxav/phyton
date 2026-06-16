acumulador = 0
dinero = input('cuanto dinero tienes?')
cantidad_de_gastos = input('cuantos gastos quieres ingresar ?')
for i in range(int(cantidad_de_gastos)):
  gasto = input('ingresa el gasto '+ str(i+1) +': ')
  
  acumulador += int(gasto) #acumulador+=i\acumulador= acumulador + int(i)
print(acumulador)
total = int(dinero) - acumulador
print ('te quedan', (total))


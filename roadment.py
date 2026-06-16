#venta de productos
nombre=input('Cual es tu nombre?')
producto1=input('Cuanto costo el primer producto'+ nombre)
producto2=input('Cuanto costo el segundo producto'+ nombre)
producto3=input('Cuanto costo el tercer producto'+ nombre) 
#totaldeproductos=float(producto1)+float(producto2)+float(producto3)
totaldeproductos1=float(producto1)+float(producto2)+float(producto3)

if totaldeproductos1>100:
    multiplicacion=totaldeproductos1*0.15
    porcentajeaplicado= totaldeproductos1-multiplicacion
    print('resultado sin el descuento',totaldeproductos1)
    print('resultado con el descuento',porcentajeaplicado)

    descuentoaplicado=float(totaldeproductos1)-float(porcentajeaplicado)
    print('con un ahorro de',descuentoaplicado) 

if totaldeproductos1>=70 and totaldeproductos1 <=100:
    multiplicacion2=totaldeproductos1*0.10
    porcentajeaplicado2=totaldeproductos1-multiplicacion2
    descuentoaplicado2= float(totaldeproductos1)-float(porcentajeaplicado)
    print('resultado sin el descuento',totaldeproductos1)
    print('resultado con el descuento',porcentajeaplicado)
    print('con un ahorro de',descuentoaplicado2)

else:
    print('resultado sin descuento',totaldeproductos1)
 

 
    
 
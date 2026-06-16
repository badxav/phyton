#Pedir usuario y contrasena HASTA QUE SEAN CORRECTOS
Usuario = 'xavier'
Usuario_password = 'shoegaze'
intentos = 3
i=0


while(True):
    i= i+1
    user =input('usuario: ')
    password = input('contrasena: ')

    if (Usuario== user):
        if(Usuario_password == password):
            print ('Bienvenido',Usuario)
            p1=input('Cuanto costo el primer producto'+ nombre) #puedo hacerlo con i
            p2=input('Cuanto costo el segundo producto'+ nombre)
            p3=input('Cuanto costo el tercer producto'+ nombre) 
            productofinal= float(p1)+float(p2)+float(p3)
            print('te gastaste',productofinal'de dinero')
        else: 
            print ('clave incorrecta')
    else:
        print('usuario incorrecto')
    if(i==intentos):
        print('Usuario bloqueado')
        break



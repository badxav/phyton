admin_user = 'admin' 
admin_password = '12345' 
user =input('usuario: ')
password = input('contrasena: ')

if(user ==admin_user):
    if(password == admin_password):
        print('te logeaste', admin_user)
    else:
        print('clave incorrecta')

else:('usuario incorrecto')
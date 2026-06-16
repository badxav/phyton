import json

with open("not.json", 'r') as file:
    config = json.load(file)
    print(config)

user = input('usuario')
password = input('contrasena')

new = { 
    "email": user,
    "name" : password,
    "edad": "18"
}

config.append(new)

with open("not.json","w" ) as file:
    
    json.dump(config,file)
    print("se escribio en el archivo")
#if(user == config['usuario']):
    #if (password ==config['clave']):
        #print ('acceso correcto')
import registro_db as registro
from trabajo import Trabajo

n = input(""" Deseas agregar algun trabajo? 
           agregar trabajo ----> 1
           Mostrar los trabajos ----> 2 
           busqueda de trabajo por ano ----> 3
           ===================== 
           : """)

if n == "1":
    titulo= input("Ingrese titulo: ")
    tipo = input("Ingrese Tipo :")
    ano = int(input("Ingrese ano: "))
    description = input("Ingrese la descripcion del trabajo: ")
    trabajo = Trabajo(titulo, tipo, ano, description)
    registro.agregar_trabajo(trabajo.to_dict())
    

elif n == "2":
    print(registro.cargar_trabajos())    

elif n == "3":
    ano = int(input("Ingresa el ano que deseas buscar los trabajos realizados: "))
    print(registro.look_for(ano))    


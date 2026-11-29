# MONTSE MORALES  ex - 25/11/26
# REGISTRO de equipos informáticos

import re # importacion de la biblioteca expresión regular de string = codigo.

# FUNCIÓN 1: VALIDAR EL CÓDIGO DEL EQUIPO
def validar_codigo(codigo): # parametro de entrada
    if len(codigo) != 10:
        return False
    if not re.search(r"^PC-[0-9]{4}", codigo):
        return False
    if not re.search(r"[A-Z]{3}$", codigo):
        return False
    return True

# FUNCIÓN 2: REGISTRAR UN EQUIPO EN LA LISTA
def registrar_equipo(equipos, codigo): # parametros de entrada
    if codigo in equipos:
        print("error: el equipo está registrado")
        return False
    else:
        equipos.append(codigo)
        return True

# FUNCIÓN 3: MOSTRAR LOS EQUIPOS REGISTRADOS
def mostrar_equipo(equipos):
    if len(equipos) == 0:
        print("no hay pc registrados")
    else:
        print("total equipos registrados", len(equipos))
        print(" EQUIPOS REGISTRADOS ")
        print("*********************")
        for equipo in equipos:
            print(f"equipo: {equipo}")
            print("____________________")

# programa principal
equipos = []
codigo = ""

while codigo != "FIN":
    codigo = input(" Introduce un codigo (FIN para terminar): ").upper()
    if codigo != "FIN":
        resultado = validar_codigo(codigo)
        if resultado == True:
            print("codigo válido")
            registrado = registrar_equipo(equipos, codigo)
            if registrado == True:
                print("equipo registrado")
            else:
                print("equipo no registrado")
        else:
            print("resultado invalido")

mostrar_equipo(equipos)

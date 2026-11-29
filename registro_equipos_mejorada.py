# TU NOMBRE Y APELLIDOS - Examen 30/11/2026
# Registro de equipos informáticos

import re  # módulo de expresiones regulares

# FUNCIÓN 1: VALIDAR EL CÓDIGO DEL EQUIPO
def validar_codigo(codigo):
    if len(codigo) != 10:                        # exactamente 10 caracteres
        return False
    if not re.search(r"^PC-[0-9]{4}", codigo):   # PC + guion + 4 números al principio
        return False
    if not re.search(r"[A-Z]{3}$", codigo):      # 3 mayúsculas al final
        return False
    return True

# FUNCIÓN 2: REGISTRAR UN EQUIPO EN LA LISTA
def registrar_equipo(equipos, codigo):
    if codigo in equipos:
        print("Error: el equipo ya está registrado")
        return False
    equipos.append(codigo)
    return True

# FUNCIÓN 3: MOSTRAR LOS EQUIPOS REGISTRADOS
def mostrar_equipos(equipos):
    if len(equipos) == 0:
        print("No hay equipos registrados")
    else:
        print("EQUIPOS REGISTRADOS")
        print("*******************")
        for equipo in equipos:
            print(f"Equipo: {equipo}")
        print("Total equipos registrados:", len(equipos))

# PROGRAMA PRINCIPAL
equipos = []
registrados = 0
invalidos = 0
duplicados = 0
codigo = ""

while codigo.upper() != "FIN":
    codigo = input("Introduce un código (FIN para terminar): ").strip()
    if codigo.upper() != "FIN":
        if validar_codigo(codigo):
            if registrar_equipo(equipos, codigo):
                registrados += 1
                print("Equipo registrado")
            else:
                duplicados += 1
        else:
            invalidos += 1
            print("Código no válido")

mostrar_equipos(equipos)
print("RESUMEN DE OPERACIONES")
print("Registrados:", registrados)
print("Rechazados por formato:", invalidos)
print("Rechazados por duplicado:", duplicados)

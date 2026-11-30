# problema 5 - clasificar jornada  laboral 
# matriz: nombre + 5 dias de trabajo 

matriz =[                           
     ["luisa",8,9,8,7,8],
     ["lucas",8,8,8,8,8],
     ["simon",9,9,8,8,7],
     ["sofia",8,10,10,9,9],
 ]

def clasificar_jornada(fila):
    nombre = fila[0]
    horas = fila[1:]
    total = sum(horas)

    if total > 40:
        clasificacion ="sobretiempo"
    else:
        clasificacion ="horario estandar"

    return nombre , total, clasificacion 

# recorremos toda la matriz
for fila in matriz:
    nombre, total , clasificacion = clasificar_jornada(fila)
    print(f"{nombre} - total:{total}horas- {clasificacion }")

input("\npresiona enter para salir....")

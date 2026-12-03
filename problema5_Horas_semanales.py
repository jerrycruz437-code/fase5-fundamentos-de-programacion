# Matriz con los datos de los trabajadores y sus horas trabajadas
trabajadores = [
    ["Carlos", 8, 8, 8, 8, 8],
    ["Maria", 8, 9, 8, 8, 8],
    ["Andres", 7, 8, 7, 8, 8],
    ["Laura", 9, 9, 8, 9, 9]
]


# Funcion para calcular las horas y clasificar la jornada
def calcular_jornada(trabajador):

    total_horas = 0

    # Sumar las horas trabajadas durante la semana
    for horas in trabajador[1:]:
        total_horas += horas

    # Clasificar la jornada laboral
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"

    return total_horas, clasificacion


# Mostrar los resultados
print("==========================================")
print("       REPORTE DE HORAS SEMANALES")
print("==========================================")

for trabajador in trabajadores:

    total, clasificacion = calcular_jornada(trabajador)

    print("Trabajador:", trabajador[0])
    print("Total de horas:", total)
    print("Clasificacion:", clasificacion)
    print("------------------------------------------")
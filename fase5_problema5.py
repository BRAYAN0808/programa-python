"""
Fundamentos de Programación (213022) - Fase 5 Evaluación Final POA
Problema 5: Horas trabajadas por un equipo durante la semana
Estudiante: Brayan Eliecer Moreno Barragan
"""

horas_equipo = [
    ["Estefani",    8,  8, 8,  8,  8],
    ["Salome", 9,  9, 9,  8,  9],
    ["Sebastian",  7,  8, 6,  8,  7],
    ["Maximiliano",  10, 9, 9, 10,  8],
]

LIMITE_HORAS = 40

def calcular_jornada(fila):

    total = 0

    for i in range(1, 6):
        total = total + fila[i]

    if total > LIMITE_HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total, clasificacion

print("INFORME DE JORNADA LABORAL SEMANAL")
print("-" * 50)

for recurso in horas_equipo:
    nombre = recurso[0]
    total_horas, clasificacion = calcular_jornada(recurso)
    print(f"Recurso: {nombre} | Total horas: {total_horas} | Jornada: {clasificacion}")

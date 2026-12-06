# ============================================================
# SISTEMA DE CONTROL DE NOTAS - ACTIVIDAD 20
# Asignatura: Actualizacion Tecnologica (SIS-2420)
# Autor: Calderon Ordonez Jhonatan Javier
# ============================================================
import os

# Ruta del archivo donde se guardan los registros
CARPETA = "datos"
RUTA = os.path.join(CARPETA, "registros.txt")


def cargar_registros():
    """Lee el archivo y devuelve una lista de diccionarios."""
    registros = []
    if os.path.exists(RUTA):
        with open(RUTA, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                linea = linea.strip()
                if linea:
                    estudiante, materia, nota = linea.split(",")
                    registros.append({
                        "estudiante": estudiante,
                        "materia": materia,
                        "nota": float(nota),
                    })
    return registros


def guardar_registro(registro):
    """Agrega un registro al final del archivo."""
    os.makedirs(CARPETA, exist_ok=True)
    with open(RUTA, "a", encoding="utf-8") as archivo:
        archivo.write(f"{registro['estudiante']},{registro['materia']},{registro['nota']}\n")


def leer_nota():
    """Pide una nota hasta que sea un numero entre 0 y 100."""
    while True:
        texto = input("Nota (0 a 100): ")
        try:
            nota = float(texto)
        except ValueError:
            print("Error: ingrese un valor numerico.")
            continue
        if 0 <= nota <= 100:
            return nota
        print("Error: la nota debe estar entre 0 y 100.")


def registrar_calificacion():
    estudiante = input("Nombre del estudiante: ").strip()
    materia = input("Materia: ").strip()
    if estudiante == "" or materia == "":
        print("Error: el estudiante y la materia son obligatorios.")
        return
    nota = leer_nota()
    guardar_registro({"estudiante": estudiante, "materia": materia, "nota": nota})
    print("Calificacion registrada correctamente.")


def mostrar_calificaciones():
    registros = cargar_registros()
    if len(registros) == 0:
        print("No hay calificaciones registradas.")
        return
    print(f"{'N':<4}{'Estudiante':<25}{'Materia':<20}{'Nota':>6}")
    print("-" * 55)
    for i, r in enumerate(registros, start=1):
        print(f"{i:<4}{r['estudiante']:<25}{r['materia']:<20}{r['nota']:>6.1f}")


def calcular_promedio():
    registros = cargar_registros()
    if len(registros) == 0:
        print("No hay calificaciones para calcular el promedio.")
        return
    # Promedio general
    total = 0
    for r in registros:
        total += r["nota"]
    general = total / len(registros)
    print(f"Promedio general: {general:.2f}")
    # Promedio por estudiante (diccionario de listas)
    por_estudiante = {}
    for r in registros:
        por_estudiante.setdefault(r["estudiante"], []).append(r["nota"])
    for nombre, notas in por_estudiante.items():
        promedio = sum(notas) / len(notas)
        estado = "Aprobado" if promedio >= 51 else "Reprobado"
        print(f"  {nombre}: {promedio:.2f} ({estado})")


def mostrar_menu():
    print("================================")
    print("   SISTEMA DE CONTROL DE NOTAS")
    print("================================")
    print("1. Registrar calificacion")
    print("2. Mostrar calificaciones")
    print("3. Calcular promedio")
    print("4. Salir")


def main():
    opcion = ""
    while opcion != "4":
        mostrar_menu()
        opcion = input("Seleccione una opcion: ").strip()
        if opcion == "1":
            registrar_calificacion()
        elif opcion == "2":
            mostrar_calificaciones()
        elif opcion == "3":
            calcular_promedio()
        elif opcion == "4":
            print("Programa finalizado.")
        else:
            print("Opcion no valida. Intente nuevamente.")
        print()


if __name__ == "__main__":
    main()

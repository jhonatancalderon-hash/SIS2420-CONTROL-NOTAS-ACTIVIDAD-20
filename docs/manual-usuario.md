# Manual de usuario - Sistema de Control de Notas

[Volver al README](../README.md)

## 1. Descripción del programa

Programa de consola que registra calificaciones de estudiantes, las muestra
en una tabla y calcula promedios. Guarda la información en `datos/registros.txt`.

## 2. Instrucciones de ejecución

1. Abrir el cuaderno de Google Colab del proyecto (o tener Python 3 instalado).
2. Ejecutar `main.py` o la celda del programa.
3. Escribir el número de la opción y presionar Enter.

```bash
python main.py
```

## 3. Explicación de las funcionalidades

| Opción | Función | Descripción |
|---|---|---|
| 1 | Registrar calificación | Pide estudiante, materia y nota (0 a 100). |
| 2 | Mostrar calificaciones | Lista todos los registros guardados. |
| 3 | Calcular promedio | Muestra el promedio general y por estudiante. |
| 4 | Salir | Finaliza el programa. |

**Reglas:**

- La nota debe ser **numérica** y estar entre **0 y 100**.
- El estudiante y la materia son **obligatorios**.
- Un promedio de **51 o más** se considera *Aprobado*.

## 4. Ejemplos de utilización

### Registrar una calificación

```text
Seleccione una opcion: 1
Nombre del estudiante: Ana Perez
Materia: Matematica
Nota (0 a 100): 70
Calificacion registrada correctamente.
```

### Calcular promedio

```text
Seleccione una opcion: 3
Promedio general: 66.67
  Ana Perez: 80.00 (Aprobado)
  Luis Rojas: 40.00 (Reprobado)
```

## 5. Capturas del funcionamiento

![Menú del programa](img/menu.png)

![Registro de calificación](img/registro.png)

![Cálculo de promedio](img/promedio.png)

> Reemplazar las imágenes por las capturas reales tomadas en Google Colab.

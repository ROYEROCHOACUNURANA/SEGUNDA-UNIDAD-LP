# Introducción a la Lógica de Programación | Segunda unidad

Universidad Nacional del Altiplano de Puno

Los números siguen el orden del cuaderno. Para ver el código, abre el título de cada ejercicio. Cada archivo se compila por separado.

[Guía de repaso por temas](Repaso.md) · 34 ejercicios. Los ejemplos 33 y 34 están al inicio del cuaderno y usan valores fijos.

## Vectores

- [01. Vectores de cuatro elementos](Vectores/01_vectores_de_cuatro_elementos.cpp)
- [02. Suma y promedio](Vectores/02_suma_y_promedio.cpp)
- [03. Máximo y posición](Vectores/03_maximo_y_posicion.cpp)
- [04. Intercambio por parejas](Vectores/04_intercambio_por_parejas.cpp)
- [05. Rotación a la derecha](Vectores/05_rotacion_a_la_derecha.cpp)
- [06. Rotación a la izquierda](Vectores/06_rotacion_a_la_izquierda.cpp)
- [25. Contar pares](Vectores/25_contar_pares.cpp)
- [26. Búsqueda lineal](Vectores/26_busqueda_lineal.cpp)
- [27. Vector inverso](Vectores/27_vector_inverso.cpp)
- [28. Ordenamiento burbuja](Vectores/28_ordenamiento_burbuja.cpp)

## Matrices

- [33. Arreglo tridimensional](Matrices/33_matriz_3d.cpp)

- [07. Matriz de dos por dos](Matrices/07_matriz_de_dos_por_dos.cpp)
- [08. Diagonales de una matriz](Matrices/08_diagonales_de_una_matriz.cpp)
- [29. Suma por filas](Matrices/29_suma_por_filas.cpp)
- [30. Determinante de orden dos](Matrices/30_determinante_de_orden_dos.cpp)

## Funciones

- [34. Sumar dos números](Funciones/34_sumar.cpp)

- [09. Funciones en C++](Funciones/09_funciones_en_c++.cpp)
- [10. Potencia por multiplicación](Funciones/10_potencia_por_multiplicacion.cpp)
- [11. Factorial con while](Funciones/11_factorial_con_while.cpp)

## Recursividad

- [12. Recursividad](Recursividad/12_recursividad.cpp)
- [31. Factorial recursivo](Recursividad/31_factorial_recursivo.cpp)

## Punteros

- [13. Punteros y memoria](Punteros/13_punteros_y_memoria.cpp)
- [24. Práctica de integración](Punteros/24_practica_de_integracion.cpp)
- [32. Puntero a un vector](Punteros/32_puntero_a_un_vector.cpp)

## Estructuras

- [14. Estructura Libro](Estructuras/14_estructura_libro.cpp)
- [15. Registro de un estudiante](Estructuras/15_registro_de_un_estudiante.cpp)
- [16. Un postulante](Estructuras/16_un_postulante.cpp)
- [17. Arreglo de postulantes](Estructuras/17_arreglo_de_postulantes.cpp)
- [18. Lectura con espacios](Estructuras/18_lectura_con_espacios.cpp)
- [19. Fichas de estudiantes](Estructuras/19_fichas_de_estudiantes.cpp)
- [20. Calificación más alta](Estructuras/20_calificacion_mas_alta.cpp)
- [21. Búsqueda por curso](Estructuras/21_busqueda_por_curso.cpp)
- [22. Registros de COVID-19](Estructuras/22_registros_de_covid-19.cpp)
- [23. Máximo de defunciones](Estructuras/23_maximo_de_defunciones.cpp)

## Prueba del ejercicio 01

Desde la carpeta principal, en Git Bash o Linux

```bash
g++ -std=c++17 Vectores/01_vectores_de_cuatro_elementos.cpp -o ejercicio
./ejercicio < Pruebas/01.in
```

Con la entrada `3 8 2 7` se obtiene `3 8 2 7`. En [Pruebas](Pruebas) están las entradas (.in) y salidas (.out) de cada ejercicio.

En el 13 la dirección de memoria cambia al ejecutar el programa. El 17 lee una palabra por campo y el 18 admite nombres completos con espacios. Los datos de los ejercicios 22 y 23 son ficticios.

# Introducción a la Lógica de Programación  /  II Unidad

## Guía de temas y ejercicios del cuaderno

Vectores y matrices     01 a 08, 25 a 30 y 33

Funciones y recursividad     09 a 12, 31 y 34

Punteros     13, 24 y 32

Estructuras y registros     14 a 23

## 33. Arreglos multidimensionales

Un vector es una lista. Una matriz tiene filas y columnas. En 3D se añaden bloques.

> **Idea clave**  Dos bloques de tres filas y dos columnas contienen 12 enteros. El último índice cambia primero.

> **Ojo**  Los índices empiezan en cero. El último elemento se escribe prueba[1][2][1].

```cpp
#include <iostream>
using namespace std;
int main() {
    int prueba[2][3][2] = {
        {{1, 2}, {3, 4}, {5, 6}},
        {{7, 8}, {9, 10}, {11, 12}}
    };
    for (int i = 0; i < 2; ++i) {
        for (int j = 0; j < 3; ++j) {
            for (int k = 0; k < 2; ++k) {
                cout << "prueba[" << i << "][" << j
                     << "][" << k << "] = " << prueba[i][j][k] << endl;
            }
        }
    }
    return 0;
}
```

## Lectura por bloques

Bloque 0      (1, 2)     (3, 4)     (5, 6)       Cada par representa una fila.

Bloque 1      (7, 8)     (9, 10)   (11, 12)

¿Qué imprime prueba[1][1][0]?  Segundo bloque, segunda fila, primera columna.

El resultado es 9. Al pasar a la columna siguiente se obtiene 10.

# 34. Funciones y paso de parámetros

Una función reúne instrucciones para resolver una tarea y permite repetirla.

> **Idea clave**  En sumar(3, 4) los argumentos son 3 y 4. Los parámetros a y b reciben esos valores.

> **Ojo**  return entrega el resultado. Para verlo en pantalla se usa cout en el programa principal.

```cpp
#include <iostream>
using namespace std;
int sumar(int a, int b) {
    return a + b;
}
int main() {
    int resultado = sumar(3, 4);
    cout << resultado << endl;
    return 0;
}
```

## Prueba de escritorio

1. main llama a sumar(3, 4). La ejecución pasa al cuerpo de sumar.

2. Se calcula a + b. Con a = 3 y b = 4, la función devuelve 7.

3. resultado guarda 7 y cout lo imprime. La función termina antes de la impresión.

## ¿Qué cambia si envío una dirección?   Ejercicios 13, 24 y 32

```cpp
void aumentar(int *p) {
    *p = *p + 1;
}
// Dentro de main
int nota = 14;
aumentar(&nota);
cout << nota;
```

> **Idea clave**  &nota obtiene la dirección. El puntero p la recibe y *p permite cambiar el valor a 15.

> **Ojo**  Un puntero debe apuntar a un objeto válido antes de leer o modificar su contenido.

En cambio, si aumentar recibe int n y hace n++, solo cambia su copia local.

Para comprobarlo, imprime nota antes y después de ambas llamadas.

# Recursividad  /  Suma y factorial

Una llamada recursiva resuelve una versión más pequeña del mismo problema.

> **Idea clave**  El caso base da una respuesta directa. Cada llamada debe acercarse a ese caso.

> **Ojo**  En la suma de este ejemplo n debe ser positivo. Para n = 0, restar 1 aleja del caso base.

## Ejercicio 12. Sumar los primeros cuatro naturales

```cpp
int sumar(int n) {
    if (n == 1) return 1;
    return n + sumar(n - 1);
}
```

Llamadas pendientes                              Resultados al regresar

sumar(4) = 4 + sumar(3)                        4 + 6 = 10

sumar(3) = 3 + sumar(2)                        3 + 3 = 6

sumar(2) = 2 + sumar(1)                        2 + 1 = 3

sumar(1) devuelve 1                              Aquí termina el descenso.

## Ejercicio 31. Factorial de un entero no negativo

```cpp
long long fact(int n) {
    if (n == 0) return 1;
    return n * fact(n - 1);
}
```

fact(5) = 5 x 4 x 3 x 2 x 1 x fact(0). Como 0! = 1, el resultado es 120.

Al regresar se obtienen, en orden, 1, 1, 2, 6, 24 y 120.

> **Idea clave**  La suma acumula con +. El factorial acumula con *. Ambos reducen n de uno en uno.

> **Ojo**  Para long long de 64 bits usa valores de 0 a 20. El factorial de 21 supera su capacidad.

## Comparación con el ejercicio 11

Con while el producto se guarda en f. En la versión recursiva cada llamada

espera que la siguiente devuelva un valor para multiplicarlo por n.

Prueba con 3. La suma y el factorial dan 6. Con 4 dan 10 y 24.

# Estructuras y arreglos de registros

Un struct agrupa datos de distintos tipos. Cada variable conserva su propia ficha.

## Ejercicio 16. Campos de un postulante

```cpp
struct postulante {
    string nombres, escuela, dni;
    int edad;
};
postulante datos[2];
```

> **Idea clave**  datos[0] es la primera ficha. datos[1].edad accede a la edad de la segunda persona.

> **Ojo**  Guardar el DNI como string conserva el cero inicial. No se realizan cálculos con ese dato.

## Ejercicios 17 y 18. Leer dos fichas dentro de main

```cpp
for (int i = 0; i < 2; i++) {
    getline(cin >> ws, datos[i].nombres);
    getline(cin >> ws, datos[i].escuela);
    cin >> datos[i].dni >> datos[i].edad;
}
for (int i = 0; i < 2; i++) {
    cout << datos[i].nombres << "  " << datos[i].escuela << endl;
    cout << datos[i].dni << "  " << datos[i].edad << endl;
}
```

Con cin >> se lee una palabra. getline permite ingresar Inteligencia Artificial.

ws consume los espacios y saltos de línea pendientes antes de la lectura.

## Repaso de los ejercicios 19 a 23

19. Almacenar las cinco fichas y recorrer el arreglo para imprimirlas.

20. Con notas 14, 18, 16, 18 y 13, el máximo es 18. Hay dos coincidencias.

21. Comparar el curso de cada ficha con el texto buscado. C++ coincide tres veces.

22. Registrar por departamento los cuatro conteos del ejemplo ficticio.

23. Buscar el máximo de defunciones y listar todos los códigos que lo alcanzan.

¿Por qué recorrer dos veces el arreglo?

Primero se obtiene el máximo definitivo. Luego se muestran todos los empates.


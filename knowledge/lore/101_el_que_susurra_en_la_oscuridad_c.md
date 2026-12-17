# Lore de la aventura: El que susurra en la oscuridad (C++) (id=101)

## ¿Qué es la algoritmia?
- **URL:** https://fun.codelearn.es/theory#course_101_qu_es_la_algoritmia
- **Guardado:** 2026-12-17 12:36:22 UTC

Perdidos en el Espacio > Saltando al Hiperespacio > Teoría C++ 42: Recursividad
            
            
              
                
  
  
  
  
  
    
  Recursividad
La recursividad significa "que se define algo en términos de sí mismo". Por ejemplo podríamos decir "un ser humano es una persona la madre de la cual es un ser humano" o "para entender qué es la recursividad, se debe entender primero qué es la recursividad".
Los lenguajes de programación normalmente soportan la recursividad, lo que significa que, a fin de solucionar un problema, las funciones se pueden llamar a sí mismas para solucionar problemas más pequeños.
Como la recursividad en programación se utiliza mediante la llamada de una función a sí misma, tarde o temprano esta función llegará a una subtarea que podrá resolver sin tener que hacer ninguna otra llamada. De esta subtarea llamamos CASO BASE, el cual impide que la función se quede llamándose a sí mismo sin parar (un bucle infinito).
De las subtareas en que para solucionarlas hay que llamar de nuevo a la función llamamos CASO recursivo. Así pues, cuando trabajamos con recursividad hay que ser consciente de la existencia de los dos casos y es necesario que nos hacemos la pregunta: ¿Cuál es mi Caso Base y cuál es mi Caso Recursivo?
Un ejemplo clásico de problema de recursividad es el FACTORIAL. El factorial de un número natural n es el producto de todos los números naturales menores e iguales a n. Se escribe n! y se llama "n factorial":
n! = n * (n-1) * (n-2) * (n-3) * ...* 3 * 2 * 1
Otra manera de representar esta fórmula podría ser:
Si n es 1 → devolvemos el factorial de 1, que es 1
Si no es 1 → devolvemos el factorial de n, que es n * factorial (n-1)
Si nos fijamos, en esta solución se ve claramente la separación entre el CASO BASE (cuando n sea 1) y el CASO recursivo (en el que, para solucionarlo, hay que saber cuál es el factorial del número anterior, que lo obtendremos mediante una llamada a la propia función factorial). En C ++ esto se escribiría:
int factorial(int n){
    if(n == 1){
        return 1;
     }else{
        return n * factorial(n - 1);
     }
}

---

## Coste y Eficiencia
- **URL:** https://fun.codelearn.es/theory#course_101_coste_y_eficiencia
- **Guardado:** 2026-12-17 12:36:22 UTC

El que susurra en la oscuridad > Huida en la oscuridad > Coste y Eficiencia




En la ficha de teoría anterior hemos introducido el concepto de algoritmo y hemos planteado un problema “algorítmico” en abstracto. Aquí vamos a ser un poco más técnicos: explicaremos qué tipo de problemas se plantean cuando se aprende a trabajar la algorítimia y qué determina la eficiencia de un algoritmo que se ejecuta en un ordenador.




Hay tres tipos de problemas:





Problemas clásicos (también llamados batch problems), en los que se pide escribir un programa que dada una entrada con los datos del problema produzca una salida con la solución del problema.


Problemas interactivos (también llamados communication problems). Se pide un programa que interactúe con el sistema corrector de la Plataforma, normalmente haciendo un número limitado de preguntas o consultas para tratar de obtener información que resuelva el problema. Un ejemplo sería el problema de adivinar el número secreto preguntando si es mayor o menor que un número dado.


Problemas de solo salida (output-only): en estos problemas al alumno se le dan los casos de prueba y él tiene que entregar las soluciones a esos casos, no un programa. Suelen ser problemas en los que hay que “experimentar” con las propiedades que tiene cada caso concreto y normalmente no se resuelven con algoritmos que dan la solución exacta en general, sino con “aproximaciones” que se adaptan a cada caso. Este tipo de problemas es bastante raro y no se discutirá aquí.





En los problemas clásicos e interactivos el programa que envía el alumno se ejecuta en un servidor y los recursos que el programa puede consumir (tiempo y memoria) están limitados.




En los problemas interactivos estos límites no suelen ser un problema y están para que no se pueda saturar la Plataforma, porque la dificultad principal del problema está en hacer el mínimo número de consultas (hay algunos casos en los que calcular las consultas que hay que hacer de forma eficiente es un problema en sí, pero no es común).




Sin embargo, en los problemas clásicos conseguir que el programa se ejecute dentro de esos límites de tiempo es el principal objetivo, y de hecho es el criterio más importante para evaluar el problema.




En el ordenador, todas las operaciones básicas y accesos a memoria requieren un tiempo que depende de la frecuencia de ciclos del procesador. También, el almacenamiento de variables en memoria ocupa un espacio determinado.




Para la mayoría de los casos en los que un programa trata una cantidad pequeña de datos (como por ejemplo, cuando comprobamos si da la solución correcta para casos en los que podemos calcular la solución a mano), el tiempo que se tarda en hacer los cálculos es imperceptible y el uso de memoria es insignificante. Sin embargo, muchos problemas son probados en la Plataforma con casos grandes, en los que el programa puede llegar a tener que procesar millones de números. Para estos casos, es importante diseñar el algoritmo de forma que se minimice el número de operaciones posibles y, en concreto, tenemos que reducir cómo crece el número de operaciones con el tamaño de la entrada.




Nuestro objetivo en esta aventura pues consistirá en aprender cómo desarrollar programas óptimos, es decir, que sean eficientes y de los que seamos conscientes del coste.

---

## Los vectores
- **URL:** https://fun.codelearn.es/theory#course_101_los_vectores
- **Guardado:** 2026-12-17 12:36:22 UTC

El que susurra en la oscuridad > Huida en la oscuridad > Coste y Eficiencia
            
            
              
                
  
  
  
  
  
    
  En la ficha de teoría anterior hemos introducido el concepto de algoritmo y hemos planteado un problema “algorítmico” en abstracto. Aquí vamos a ser un poco más técnicos: explicaremos qué tipo de problemas se plantean cuando se aprende a trabajar la algorítimia y qué determina la eficiencia de un algoritmo que se ejecuta en un ordenador.
Hay tres tipos de problemas:

Problemas clásicos (también llamados batch problems), en los que se pide escribir un programa que dada una entrada con los datos del problema produzca una salida con la solución del problema.
Problemas interactivos (también llamados communication problems). Se pide un programa que interactúe con el sistema corrector de la Plataforma, normalmente haciendo un número limitado de preguntas o consultas para tratar de obtener información que resuelva el problema. Un ejemplo sería el problema de adivinar el número secreto preguntando si es mayor o menor que un número dado.
Problemas de solo salida (output-only): en estos problemas al alumno se le dan los casos de prueba y él tiene que entregar las soluciones a esos casos, no un programa. Suelen ser problemas en los que hay que “experimentar” con las propiedades que tiene cada caso concreto y normalmente no se resuelven con algoritmos que dan la solución exacta en general, sino con “aproximaciones” que se adaptan a cada caso. Este tipo de problemas es bastante raro y no se discutirá aquí.

En los problemas clásicos e interactivos el programa que envía el alumno se ejecuta en un servidor y los recursos que el programa puede consumir (tiempo y memoria) están limitados.
En los problemas interactivos estos límites no suelen ser un problema y están para que no se pueda saturar la Plataforma, porque la dificultad principal del problema está en hacer el mínimo número de consultas (hay algunos casos en los que calcular las consultas que hay que hacer de forma eficiente es un problema en sí, pero no es común).
Sin embargo, en los problemas clásicos conseguir que el programa se ejecute dentro de esos límites de tiempo es el principal objetivo, y de hecho es el criterio más importante para evaluar el problema.
En el ordenador, todas las operaciones básicas y accesos a memoria requieren un tiempo que depende de la frecuencia de ciclos del procesador. También, el almacenamiento de variables en memoria ocupa un espacio determinado.
Para la mayoría de los casos en los que un programa trata una cantidad pequeña de datos (como por ejemplo, cuando comprobamos si da la solución correcta para casos en los que podemos calcular la solución a mano), el tiempo que se tarda en hacer los cálculos es imperceptible y el uso de memoria es insignificante. Sin embargo, muchos problemas son probados en la Plataforma con casos grandes, en los que el programa puede llegar a tener que procesar millones de números. Para estos casos, es importante diseñar el algoritmo de forma que se minimice el número de operaciones posibles y, en concreto, tenemos que reducir cómo crece el número de operaciones con el tamaño de la entrada.
Nuestro objetivo en esta aventura pues consistirá en aprender cómo desarrollar programas óptimos, es decir, que sean eficientes y de los que seamos conscientes del coste.

---

## Parámetros por referencia
- **URL:** https://fun.codelearn.es/theory#course_101_par_metros_por_referencia
- **Guardado:** 2026-12-17 12:36:22 UTC

El que susurra en la oscuridad > Huida en la oscuridad > Los vectores











Los vectores son unos contenedores muy similares a los arrays que hemos usado en otros lenguajes (como Java o C++), pero con tamaño variable y otras funcionalidades adicionales. A continuación encontrarás algunos ejemplos sobre cómo crearlos y manipularlos.




Para utilizar los vectores en nuestro código en C++ tendremos que incluirlos mediante la siguiente sentencia:



#include <vector>



Para crear un nuevo vector disponemos de varios mecanismos. Lo que ponemos entre < y > será el tipo de los valores que el vector almacenará:




vector<int> a; // Crea un vector de enteros vacío llamado a

vector<int> b(10); // Crea un vector de entero llamado b con 10 posiciones

vector<int> c(10,-1); // Crea un vector de entero llamado c con 10 posiciones, llenado con el valor -1

vector<int> d(c); // Crea un vector de enteros llamado d, que es una copia de c

vector<int> e = c; // Lleva a cabo la misma operación que la sentencia anterior, para el vector e



Algunos de los métodos habituales de manipulación de vectores en C++ son:




v.size(); // Devuelve el tamaño del vector v

v.empty() // Devuelve cierto si el vector v está vacío (si su tamaño es 0)

v.front(); // Devuelve el primer elemento del vector v

v.back(); // Devuelve el último elemento del vector v

v[2]; // Devuelve el 3r elemento del vector v

v.clear(); // Borra todos los elementos del vector v, dejándolo a medida 0



Es posible añadir o quitar elementos de un vector de la siguiente manera:




v.push_back(4); // Añade el valor entero 4 al final del vector

v.pop_back(); // Elimina el último valor del vector. Es importante asegurarse de que el vector no esté vacío



Es posible utilizar algunas de las funciones de C++ que sirven para otras estructuras (como los arrays):




swap(v[1], v[3]); // Intercambia el 2º y 4º elemento del vector

sort(v.begin(), v.end()); // Ordena el vector v, es necesario incluir la librería <algorithm>

---

## Pilas
- **URL:** https://fun.codelearn.es/theory#course_101_pilas
- **Guardado:** 2026-12-17 12:36:23 UTC

El que susurra en la oscuridad > Huida en la oscuridad > Parámetros por referencia




Como ya vimos en la aventura de C++, cuando pasamos una variable como argumento de una función no se está pasando la variable misma, sino una copia de su valor.




Hay dos casos habituales en los que NO nos interesa este comportamiento:





Si queremos poder modificar el valor desde dentro de la función. Un caso similar ocurre cuando en una función nos gustaría poder devolver dos valores: uno podríamos devolverlo y el otro podríamos hacerlo modificable.


Si pasamos una variable muy grande. Cuando esta situación se repite varias veces en nuestro programa, hacer una copia cada vez puede tomar más espacio de lo que nuestro ordenador puede ofrecer.





En el último capítulo de C++ vimos cómo tratar con punteros para poder hacer este tipo de cosas pero, como ya pudiste ver, éstas son un poco difíciles de manejar. Por eso en C++ podemos pasar variables por referencia, consiguiendo lo mismo pero más sencillo de programar.




Para pasar un parámetro por referencia sólo es necesario añadir el signo & después de su tipo. Por ejemplo, observa este código:



#include <iostream>

#include <string>





using namespace std;





void fun(string& str) {

    str = "I'm a string, after going through the function";

}





int main() {

    string s = "I'm a string, before going through the function";

    cout << s << endl;

    fun(s);

    cout << s << endl;

    return 0;

}




El parámetro str se ha pasado por referencia a la función fun() y, por tanto, se ha cambiado su valor durante la ejecución de la función.

---


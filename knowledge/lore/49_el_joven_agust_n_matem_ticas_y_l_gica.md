# Lore de la aventura: El Joven Agustín (Matemáticas y lógica) (id=49)

## Operaciones básicas 1
- **URL:** https://fun.codelearn.es/theory#course_49_operaciones_b_sicas_1
- **Guardado:** 2026-12-17 12:36:41 UTC

Preparación International Olympiad in Informatics > Calentamiento 1 > Teoría C++ 44: Paso de arrays como parámetro
            
            
              
                
  
  
  
  
  
    
  Paso de arrays / vectores como parámetros
Como un vector no tiene un tamaño predefinido, pasar su contenido como un parámetro por valor es muy costoso e innecesario (de hecho, C++ no lo permite).
Un vector completo (mediante su referencia) se puede pasar a una función como parámetro.
Es importante recordar que la referencia a un vector o a su dirección inicial, se especifica mediante su nombre, sin llaves ni subíndices.
char characters[80] = "this string is constant";...function(characters); // Call to the function passing the array
El parámetro formal que se debe definir la función escribirá con un par de llaves vacías:
void function( char input_string[])
Alternativamente, también se pueden especificar como un apuntador del tipo del vector:
void function( char *input_string)
Así pues, en C++ los vectores en general se pasan como parámetros por referencia. Si por el motivo que sea, queremos pasar un elemento individual de un vector, lo podemos hacer por valor o por referencia (tal y como se hace con las variables simples).
A continuación se muestra un ejemplo de paso de un vector como parámetro:
// Pass by reference
#include <iostream>

using namespace std;

void test(int *v, int len);

int main(){
    int v[2] = {1, 2};
    test(v, sizeof(v) / sizeof(v[0]));
    return 0;
}

void test(int *v, int len){
    for(int i = 0; i < len; i++){
        cout << v[i] << endl;
    }
}

---

## Sumar
- **URL:** https://fun.codelearn.es/theory#course_49_sumar
- **Guardado:** 2026-12-17 12:36:42 UTC

El Joven Agustín > Operaciones básicas > Operaciones básicas 1




Aprender las operaciones básicas


Las operaciones matemáticas básicas que se enseñan en la escuela son la suma, la resta, la multiplicación y la división.


 


A partir de estas, los alumnos aprenden otras operaciones que serán una combinación de las anteriores.


 


En este capítulo enseñaremos y trabajaremos estas operaciones básicas de una forma fácil para que al alumno le resulte más sencillo su aprendizaje.


 




¿Por qué es importante aprender matemáticas?



Aunque para muchos pueda resultar una materia pesada y agobiante, es indispensable para el funcionamiento de la vida. Todo el mundo está conformado por las matemáticas, la vida cotidiana está rodeada de matemáticas y, es por eso que, aunque sea de forma muy básica, se debe conocer un poco esta materia.




Como el resto de gente, deberás realizar compras, hacer pagos, visitar ciertos lugares que se encuentren a distancias medidas en kilómetros y, sin el uso de las matemáticas, te verías imposibilidad para realizar estas tareas tan sencillas. Como podrías comprar un trozo de carne si no pides la cantidad exacta al vendedor? Como podrías pagar la factura de la luz o del teléfono si no sabes sumar o restar? Deberías depender de terceras personas para vivir. Aunque no te hayas dado cuenta, las matemáticas son tan necesarias como el oxígeno.




 



La importancia de aprender matemáticas en la escuela



Desde muy pequeños, se nos enseña en la escuela las operaciones básicas de suma, resta, multiplicación y división y, con ellas, mucha gente le basta para subsistir. No obstante, cuando se decide tomar algún rumbo específico en una carrera, ya sea científica, medicinal o social, al menos una vez durante los estudios, es muy probable que tengamos que aprender conceptos más avanzados y que nos encallemos en algún conceptos y que tengamos que recurrir a algún profesor de matemáticas para que nos ayude.

Esto se debe, sobre todo, a una carencia de educación en el campo de las matemáticas desde pequeños. Si desde los dos años se empezara a trabajar con los niños la importancia de saber realizar operaciones matemáticas, de grandes ya no lo verían como algo tan terrorífico. Es más, la mayoría de alumnos que suspenden matemáticas en cualquier nivel académico se debe a la poca tolerancia que tienen hacia la resolución de problemas complejos.

Por eso es importante enseñar a los más pequeños a familiarizarse con esta rama de la ciencia que, además, es una de las más importantes de la vida.




 



Algunos beneficios de saber matemáticas



Como todo, saber matemáticas aporta muchos beneficios a lo largo de la vida, sobre todo a nivel profesional, como pueden ser:





Más oferta de trabajo: como no se trata de un campo muy demandado por la población, aquellos profesionales que sean especialistas en la materia podrán contar con una amplia gama de trabajos entre las que decidir.


Mejor gestión e intercambio de bienes: al profesional le será más fácil realizar, por ejemplo, los pagos de las facturas, a no ser estafado en las tiendas, a buscar los precios más razonables y llevar las finanzas de manera más óptima.


Reconocimiento: los campos de investigación de las matemáticas es inmenso y los nuevos descubrimientos aportan un gran reconocimiento y la posibilidad de participar en proyectos que dejen huella en la historia.


Remuneración elevada: como ya se ha mencionado en el primer apartado, no es un campo laboral demasiado demandado actualmente, por ello, el profesional en este ámbito podrá decidir qué trabajo le beneficiaría más.

---

## Suma en vertical
- **URL:** https://fun.codelearn.es/theory#course_49_suma_en_vertical
- **Guardado:** 2026-12-17 12:36:42 UTC

El Joven Agustín > Operaciones básicas > Sumar




Aprender a sumar



Sumar es juntar 2 o más cosas para saber cuántas hay en total. El símbolo que utilizaremos para sumar elementos es +




Por ejemplo: ponemos dos bolas verdes en una caja y ponemos también 3 de color lila, y nos interesa saber cuántas hay en total. Aquí habría que aplicar una suma: 2 + 3 = 5







Otro ejemplo: Pedro tiene 3 pelotas y María tiene 6, ¿cuántas tienen juntos? 3 + 6 = 9

---

## Restar
- **URL:** https://fun.codelearn.es/theory#course_49_restar
- **Guardado:** 2026-12-17 12:36:42 UTC

El Joven Agustín > Operaciones básicas > Suma en vertical




Sumas en vertical



Para entender mejor las sumas en vertical, veremos tres ejemplos:




21 + 34




42 + 6




37 + 8




Comenzaremos por la primera y veremos dos pasos: el primero consiste en colocar los sumandos (cada uno de los valores que pertenecen al cálculo) y el segundo al hacer la suma.



1. Colocamos los sumandos



Para hacer una suma en vertical debemos asegurarnos de que hemos colocado correctamente los sumandos. Para hacerlo, debemos alinear en la misma columna las unidades con las unidades, las decenas con decenas, etc.







Si lo imaginamos usando pilas de material, tendría el siguiente aspecto:






2. Hacemos la suma



Ahora tenemos que hacer la suma, teniendo en cuenta dos cosas muy importantes:




a) Siempre sumaremos los números que hay en una columna.




b) Empezamos por la columna de las unidades y vamos avanzando por columnas hacia la izquierda.




Así primer sumaremos la columna de las unidades:







Y luego la columna de las decenas:







¿Y qué pasa cuando en una columna no hay número? Pues hacemos lo mismo que antes: colocamos los sumandos desde la columna de las unidades hacia la izquierda, y sumamos las columnas, empezando por las unidades. Si en una columna sólo hay un número, pues no le sumamos nada.




Para verlo mejor, vamos a resolver la suma: 42 + 6




Primero sumamos la columna de las unidades:







Y luego la de las decenas. Como el segundo sumando tiene 0 decenas, el número de decenas sigue siendo el mismo:







¿Y qué pasa si cuando sumamos los números de una columna obtenemos un número mayor que 9? ¿Podemos escribir dos cifras en una misma columna? ¡No! Si sucede esto, tendremos que usar el concepto de llevar.




Ahora veremos un ejemplo de suma llevando: 37 + 8




Primero sumamos la columna de las unidades. Pero 7 más 8 nos da un número de dos cifras, 15. Como no podemos escribir dos números en la misma columna, separamos la décima de 15, dejando a las unidades sólo el 5, y pasando la décima en su columna correspondiente.







Ahora podemos sumar la columna de las decenas:

---

## Resta en vertical
- **URL:** https://fun.codelearn.es/theory#course_49_resta_en_vertical
- **Guardado:** 2026-12-17 12:36:42 UTC

El Joven Agustín > Operaciones básicas > Restar




Aprender a restar



Restar es separar 2 o más cosas para saber cuántas hay en total. El símbolo que utilizaremos para restar elementos es -




Por ejemplo: tenemos 2 bolas verdes y 3 de color lila en una caja, y nos interesa saber cuántas hay en total si sacamos las tres bolas lilas. Aquí habría que aplicar una resta: 5 - 3 = 2







Otro ejemplo: Pedro tiene 8 pelotas y María le coge 6, ¿cuántas le quedan a Pedro? 8 - 6 = 2

---

## Multiplicación
- **URL:** https://fun.codelearn.es/theory#course_49_multiplicaci_n
- **Guardado:** 2026-12-17 12:36:42 UTC

El Joven Agustín > Operaciones básicas > Resta en vertical




Resta en vertical



Para entender mejor este tipo de operaciones veremos dos ejemplos:




328 - 124




647 - 15




Comenzaremos con la primera y, para resolverla, llevaremos a cabo dos pasos: el primero consiste en colocar los términos de la resta y el segundo en hacer la operación.



1. Colocamos los términos



Para hacer una resta en vertical debemos asegurarnos de que hemos colocado correctamente sus términos. Para hacerlo, debemos colocar en la línea de arriba el minuendo y justo debajo, el sustraendo (es decir, el mayor arriba y el más pequeño abajo). Cuando los colocamos, debemos alinear en la misma columna las unidades con las unidades, las decenas con las decenas, etc:







Para entender mejor esto, lo veremos utilizando materiales:






2. Hacemos la resta



Ahora tenemos que hacer la resta, teniendo en cuenta dos cosas muy importantes:




a) Siempre restaremos los números que hay en una misma columna.




b) Empezaremos por la columna de las unidades, y vamos avanzando por columnas hacia la izquierda.




Así primero restamos la columna de las unidades:







Y luego la columna de las decenas:







Y por último la columna de las centenas:







¿Y qué pasa cuando en alguna columna no hay número? Pues hacemos lo mismo que antes: colocamos los términos desde la columna de las unidades hacia la izquierda, y restamos por columnas, empezando por las unidades. Para verlo mejor, vamos a resolver la siguiente operación: 647-15.







Y luego la de las decenas:







Por último restamos a la columna de las centenas. Como el sustraendo tiene 0 centenas, el número de las centenas sigue siendo el mismo:







¿Y qué pasa si cuando vamos a restar los números de una columna el número de arriba es más pequeño que el de abajo? Si nos pasa esto, tenemos que hacer la resta llevando. Vamos a verlo con un ejemplo: 21-16.




Primero lo representaremos con materiales:







Lo primero que tenemos que hacer es restar las unidades. Como 1 es menor que 6, no podemos restarlo. Debemos convertir el número 1 en un número mayor que 6, y por eso al minuendo le sacamos una décima y se la sumamos a las unidades:







Ahora tenemos 11-6, que si que se puede restar. Así que resolvemos la resta:

---

## Multiplicación en vertical
- **URL:** https://fun.codelearn.es/theory#course_49_multiplicaci_n_en_vertical
- **Guardado:** 2026-12-17 12:36:42 UTC

El Joven Agustín > Operaciones básicas > Multiplicación
            
            
              
                
  
  
  
  
  
    
  Multiplicación
La multiplicación es una operación matemática, de aritmética elemental, que consiste en sumar varias veces un mismo número. Normalmente se representa por los símbolos x, · o *.
Así, 3 x 4 indica que debemos sumar el número 3, 4 veces, es decir, 3 + 3 + 3 + 3. Por lo tanto la multiplicación se puede considerar como una suma repetida.
Comprobamos que el resultado es el mismo: 3 x 4 = 12 y 3 + 3 + 3 + 3 = 12.
Los términos de la multiplicación se llaman factores y el resultado de la misma se llama producto.
Cuando la multiplicación tiene sólo dos factores, llamamos multiplicando al número que vamos a sumar y multiplicador al número de veces que lo sumaremos.
En nuestro ejemplo el multiplicando es 3, el multiplicador es 4 y el producto es 12.
Con el fin de empezar a poder multiplicar resulta imprescindible que nos aprendamos de memoria las tablas de multiplicar. Estas son tablas matemáticas donde está representado el resultado de aplicar la operación de multiplicación entre un número fijo y los números entre el 1 y el 10.

Tabla del 1
 
Tabla del 2
 
Tabla del 3
 
Tabla del 4
 
Tabla del 5

1 x 1 = 1
1 x 2 = 2
1 x 3 = 3
1 x 4 = 4
1 x 5 = 5
1 x 6 = 6
1 x 7 = 7
1 x 8 = 8
1 x 9 = 9
1 x 10 = 10

 

2 x 1 = 2
2 x 2 = 4
2 x 3 = 6
2 x 4 = 8
2 x 5 = 10
2 x 6 = 12
2 x 7 = 14
2 x 8 = 16
2 x 9 = 18
2 x 10 = 20

 

3 x 1 = 3
3 x 2 = 6
3 x 3 = 9
3 x 4 = 12
3 x 5 = 15
3 x 6 = 18
3 x 7 = 21
3 x 8 = 24
3 x 9 = 27
3 x 10 = 30

 

4 x 1 = 4
4 x 2 = 8
4 x 3 = 12
4 x 4 = 16
4 x 5 = 20
4 x 6 = 24
4 x 7 = 28
4 x 8 = 32
4 x 9 = 36
4 x 10 = 40

 

5 x 1 = 5
5 x 2 = 10
5 x 3 = 15
5 x 4 = 20
5 x 5 = 25
5 x 6 = 30
5 x 7 = 35
5 x 8 = 40
5 x 9 = 45
5 x 10 = 50

Tabla del 6
 
Tabla del 7
 
Tabla del 8
 
Tabla del 9
 
Tabla del 10

6 x 1 = 6
6 x 2 = 12
6 x 3 = 18
6 x 4 = 24
6 x 5 = 30
6 x 6 = 36
6 x 7 = 42
6 x 8 = 48
6 x 9 = 54
6 x 10 = 60

 

7 x 1 = 7
7 x 2 = 14
7 x 3 = 21
7 x 4 = 28
7 x 5 = 35
7 x 6 = 42
7 x 7 = 49
7 x 8 = 56
7 x 9 = 63
7 x 10 = 70

 

8 x 1 = 8
8 x 2 = 16
8 x 3 = 24
8 x 4 = 32
8 x 5 = 40
8 x 6 = 48
8 x 7 = 56
8 x 8 = 64
8 x 9 = 72
8 x 10 = 80

 

9 x 1 = 9
9 x 2 = 18
9 x 3 = 27
9 x 4 = 36
9 x 5 = 45
9 x 6 = 54
9 x 7 = 63
9 x 8 = 72
9 x 9 = 81
9 x 10 = 90

 

10 x 1 = 10
10 x 2 = 20
10 x 3 = 30
10 x 4 = 40
10 x 5 = 50
10 x 6 = 60
10 x 7 = 70
10 x 8 = 80
10 x 9 = 90
10 x 10 = 100

---

## División
- **URL:** https://fun.codelearn.es/theory#course_49_divisi_n
- **Guardado:** 2026-12-17 12:36:42 UTC

El Joven Agustín > Operaciones básicas > Multiplicación en vertical




Multiplicaciones en vertical



Para multiplicar dos números de varias cifras colocamos el multiplicando y, debajo, el multiplicador, dibujando una raya debajo. Empezamos a multiplicar, de derecha a izquierda, la primera cifra del multiplicador por cada una de las cifras del multiplicando y vamos colocando las unidades de cada producto debajo de la raya, también de derecha a izquierda, y las decenas las sumamos al siguiente producto (es decir, nos llevamos, como las sumas. en el ejemplo que veremos abajo el primer producto es 6 x 3 = 18, colocamos el 8 y nos llevamos una que sumaremos al siguiente producto 3 x 5 = 15, 15 + 1 = 16).




Después haremos lo mismo con cada una de las restantes cifras del multiplicador (decenas, centenas, etc.) y las vamos colocando debajo de la fila anterior, desplazadas un lugar hacia la izquierda.




Cuando acabamos de multiplicar la última cifra del multiplicador por todas las del multiplicando, dibujamos otra raya debajo de la última fila (tendremos tantas filas como cifras tenga el mutiplicador) y procederemos a sumar ordenadamente todas las filas. El resultado obtenido será el producto de la multiplicación.







Vamos a explicar paso a paso la resolución de esta multiplicación:




3 x 6 = 18, colocamos el 8 y nos llevamos 1, que sumamos al siguiente producto.




3 x 5 = 15, 15 + 1 (que nos llevábamos) = 16, colocamos el 6 y nos llevamos 1, que sumaremos al siguiente producto.




3 x 2 = 6, 6 + 1 (que nos llevábamos) = 7, colocamos el 7 y no nos llevamos ninguna.




3 x 3 = 9, como que no nos llevábamos ningún colocamos el 9.




Ya hemos acabado de mutliplicar 3 x 3256, ahora seguiremos por 2.




2 x 6 = 12, colocamos el 2 y nos llevamos 1, que sumamos al siguiente producto.




2 x 5 = 10, 10 + 1 (que nos llevábamos) = 11, colocamos el 1 y nos llevamos 1, que sumaremos al siguiente producto.




2 x 2 = 4, 4 + 1 (que nos llevábamos) = 5, colocamos el 5 y no nos llevamos ninguna.




2 x 3 = 6, como que no nos llevábamos ningúna colocamos el 6.




Ya hemos acabado de mutliplicar 2 x 3256, ahora seguiremos por 4.




4 x 6 = 24, colocamos el 4 y nos llevamos 2, que sumamos al siguiente producto.




4 x 5 = 20, 20 + 2 (que nos llevábamos) = 22, colocamos el 2 y nos llevamos 2, que sumaremos al siguiente producto.




4 x 2 = 8, 8 + 2 (que nos llevábamos) = 10, colocamos el 0 y nos llevamos 1, que sumaremos al siguiente producto.




4 x 3 = 12, 12 + 1 (que nos llevábamos) = 13, como no tenemos más cifras escribimos directamente 13.




Ya hemos acabado de mutliplicar 4 x 3256, y el mutiplicador (423) ya no tiene más cifras. Como el multiplicando tiene 4 cifras (3256) y el multiplicador 3 (423), la mutliplicació se hace en 12 pasos (4 x 3 = 12).




Ahora ya sólo nos queda ir sumando cada columna:




- La primera sólo tiene el 8, así que colocamos el 8 abajo.




- La segunda columna 6 + 2 = 8, así que colocamos otro 8 abajo.




- La tercera columna 7 + 1 + 4 = 12, así que colocamos el 2 abajo y nos llevamos un 1 por la siguiente columna.




- La cuarta columna 9 + 5 + 2 = 16, 16 + 1 (que nos llevábamos) = 17, colocamos el 7 abajo y nos llevamos 1 a la siguiente columna.




- La quinta columna 6 + 0 = 6, 6 + 1 (que nos llevábamos) = 7, colocamos el 7 abajo y no nos llevamos ninguna.




- La sexta columna sólo tiene un 3, así que colocamos el 3 abajo.




- La séptima columna sólo tiene un 1, así que colocamos el 1 abajo, y ya hemos terminado.




El resultado final sería: 3256 x 423 = 1.377.288.

---

## Prioridad de las Operaciones
- **URL:** https://fun.codelearn.es/theory#course_49_prioridad_de_las_operaciones
- **Guardado:** 2026-12-17 12:36:42 UTC

El Joven Agustín > Operaciones básicas > División




División



La división es una operación matemática, de aritmética elemental, inversa de la multiplicación y puede considerarse también como una resta repetida. A menudo se representa usando los símbolos : o /.




Dividir consiste en averiguar cuántas veces un número contiene otro número. Podemos ver un ejemplo usando 36 y 9. La representación de la división entre estos dos números sería 36 : 9 = 4. El primer número (36) se denomina dividendo, el segundo (9) divisor y, el resultado obtenido, se llama cociente (4).




Para comprobar que la división esté bien hecha, multiplicamos el cociente por el divisor y debemos obtener el dividendo (4 x 9 = 36).




Si la división no es exacta, es decir, el dividendo no contiene un número exacto de veces al divisor, la operación tendrá un resto y, entonces, se deberá cumplir que cociente x divisor + resto = dividendo.




Para llevar a cabo el proceso de dividir dos números colocamos a la izquierda el dividendo y, en la misma línea, dejando un espacio, el divisor dentro de lo que llamaremos "caja de la división".




Después iremos haciendo sucesivas divisiones parciales que colocaremos escalonadamente debajo del dividendo. El resultado que queda debajo del divisor será el cociente, y lo que queda abajo del todo del dividendo será el resto.







Veamos ahora algunos ejemplos simples de división:







Ahora vamos a ver un ejemplo de división para un divisor de dos cifras:




 




La primera división parcial a realizar es 256 : 34 (hemos cogido 256 porque 25 es menor que 34). ahora dividimos




25 : 3 = 8




pero como en multiplicar 8 por 34 obtenemos 272, que es mayor que 256, sacamos una unidad a 8 y nos queda 7, que es la primera cifra del cociente.




Multiplicamos 7 x 34 = 238 y lo colocamos debajo del dividendo parcial para restarle el, 256 - 238 = 18 y este es el primer resto parcial.




A la derecha de este resto "bajamos" la siguiente cifra (7) y hacemos la segunda división parcial 187 : 34.




Dividimos 18 : 3 = 6, pero como el multiplicador 6 por 34 da 204, que es mayor que 187, sacamos una unidad 6 y nos queda 5, que es la siguiente cifra del cociente. Multiplicamos 5 x 34 = 170 y lo colocamos debajo del dividendo parcial para restarle el, 187 - 170 = 17 y este es el segundo resto parcial.




A la derecha de este resto "bajamos" la siguiente cifra (2) y hacemos la tercera división parcial 172 : 34.




Dividimos 17 : 3 = 5, como que al multiplicar 5 por 34 obtenemos 170, que es menor que 172 entonces 5 es la tercera cifra del cociente. Multiplicamos 5 x 34 = 170 y lo colocamos debajo del dividendo parcial para restarle el, 172 - 170 = 2 y este es el tercer resto parcial.

A la derecha de este resto "bajamos" la cifra siguiente (9), pero como 29 no podemos dividirlo entre 34 (porque es más pequeño) entonces ponemos un cero al cociente (el 0 de la cuarta cifra del cociente) y "bajamos" la cifra siguiente (8), ahora si podemos hacer la siguiente división parcial 298: 34.

Dividimos 29 : 3 = 9, pero como en multiplicar 9 por 34 nos da 306, que es mayor que 298, por lo tanto sacamos una unidad a 9 y nos queda 8, que es la quinta cifra del cociente. Multiplicamos 8 x 34 = 272 y lo colocamos debajo del dividendo parcial para restarle el, 298 - 272 = 26 y, como ya no quedan más cifras del dividendo, hemos terminado la división, siendo el 26 el resto de esta, que siempre debe ser más pequeño que el divisor.




Tan sólo nos queda hacer la prueba para asegurarnos de que la división está bien hecha:




Cociente x Divisor + Resto = Dividendo




75508 x 34 + 26 = 2567298

---

## Conversión de Unidades
- **URL:** https://fun.codelearn.es/theory#course_49_conversi_n_de_unidades
- **Guardado:** 2026-12-17 12:36:42 UTC

El Joven Agustín > Operaciones básicas > Prioridad de las Operaciones




Prioridad de las Operaciones



Al realizar cálculos matemáticos a veces tenemos que llevar a cabo diversas operaciones matemáticas diferentes. Se debe tener cuidado al efectuar estas operaciones, ya que se debe seguir un orden en particular para obtener el resultado.




Por ejemplo, si queremos calcular el resultado de 2 + 6 x 3 - 2, si no contamos con algunas normas que seguir los resultados podrían ser varios: 22, 18 o 8.





El orden (o prioridad) de las operaciones consiste en las normas que nos dicen qué es lo que hay que hacer primero en realizar un cálculo:





Resolver los paréntesis, u otros símbolos. () [] {}


Resolver los exponentes (potencias) o raíces.


Resolver las multiplicaciones y las divisiones, siempre de izquierda a derecha.


Resolver las sumas y las restas, siempre de izquierda a derecha.





Ejemplo:




2 + 7 x 8




2 + 56 [hemos resuelto primero la multiplicación]




58 [hemos resuelto la suma]




Como ya hemos dicho, cuando hay paréntesis u otros símbolos, se debe resolver primero lo que hay dentro de los paréntesis:




(9 - 7) + 4 x 3 + (3 + 3 + 2 - 1)




2 + 4 x 3 + 7 [hemos resuelto primero los paréntesis]




2 + 12 + 7 [hemos resuelto la multiplicación]




21 [hemos resuelto la suma]

---

## Potencia
- **URL:** https://fun.codelearn.es/theory#course_49_potencia
- **Guardado:** 2026-12-17 12:36:42 UTC

El Joven Agustín > Operaciones básicas > Conversión de Unidades




Conversión de Unidades


Unidades de Masa



La unidad principal que se utiliza para medir la masa de cualquier objeto es el gramo. Pero esta no es la única medida. La masa tiene múltiplos y submúltiplos. Los múltiplos sirven para expresar unidades más grandes que el gramo, y los submúltiplos son para expresar medidas más pequeñas que el gramo.




Los prefijos de los múltiplos y los sumbúltiplos son los siguientes:





Los múltiplos: kilo, hecto, deca.


Los submúltiplos: deci, centi, mili.





 




 




Hay muchas más medidas de masa pero las más usadas son:





Kilogramo (kg)


Hectogramo (hg)


Decagramo (dag)


Gramo (g)


Decigramo (dg)


Centigramo (cg)


Miligramo (mg)




Unidades de Volumen



La capacidad mide la cantidad de líquido que hay dentro de un objeto. Por ejemplo, la capacidad de una botella es la Cantidad de líquido con el que la podemos llenar. Otra forma de llamar a la capacidad es volumen. Diremos que la capacidad es el volumen que ocupa un cuerpo en el espacio.




La unidad principal para medir la capacidad de un objeto es el litro. Pero no es la única que tenemos. Hay también los múltiplos, que son las unidades para expresar capacidades mayores que el litro y sus submúltiplos, que son las unidades para expresar capacidades más pequeñas.




Podemos ver las unidades de capacidad en la siguiente imagen:




 




Hay muchas más medidas de capacidad pero estas son las más usadas:





Kilolitro (kl)


Hectolitro (hl)


Decalitro (dal)


Litro (l)


Decilitro (dl)


Centilitro (cl)


Mililtro (ml)




Relación entre Masa y Capacidad



¿Alguna vez te has preguntado si existe una relación entre las medidas de capacidad y las medidas de masa? Es decir, son los kilogramos y los litros equivalentes?




Sabemos que un 1 litro de agua destilada tiene una masa de 1 kilogramo. ¿Pero esto significa que 1 litro de cualquier otro líquido pesa 1 kilogramo? Pues no, porque son magnitudes diferentes. El kilogramo es una medida de masa: podemos relacionar esta magnitud con el peso. El litro no mide masa ni peso, sino volumen, es decir, lo que ocupa un objeto.




La relación entre masa y volumen se denomina densidad, y mide la cantidad de masa que cabe en un volumen determinado.




El agua tiene una densidad de 1 kg / l, es decir, 1 litro de agua tiene una masa justa de 1 kilogramo.




Alguna vez has intentado mezclar agua y aceite? Habrás observado que el aceite se queda flotando encima y el agua queda debajo. Esto es porque el aceite tiene menos densidad que el agua: unos 0,91kg / l. Es decir, 1 litro de agua y 1 litro de aceite tienen el mismo volumen, pero el litro de agua pesa más que el litro de aceite. Por ello, el agua queda en el fondo del recipiente y el aceite, como pesa menos, queda flotando encima.



Unidades de Distancia



La longitud determina la distancia que hay entre dos puntos, o dicho de otro modo, la longitud es la cantidad de espacio que hay entre dos puntos. Por ejemplo, la distancia que hay entre nuestra casa y el centro Codelearn, o la distancia desde un extremo a otro de una mesa.




La unidad principal para medir la longitud es el metro. Pero para medir distancias más grandes o más pequeñas disponemos de los múltiplos y submúltiplos. En la siguiente imagen se encuentran las medidas de longitud más habituales:




  




Hay muchas más medidas de longitud pero estas son las más usadas:





Kilómetro (km)


Hectómetro (hm)


Decámetro (dam)


Metro (m)


Decímetro (dm)


Centímetro (cm)


Milímetro (mm)

---

## Raíces Cuadradas Exactas
- **URL:** https://fun.codelearn.es/theory#course_49_ra_ces_cuadradas_exactas
- **Guardado:** 2026-12-17 12:36:42 UTC

El Joven Agustín > Operaciones básicas > Potencia




Potencia



La potencia es una operación matemática que sirve para expresar, de manera abreviada, una multiplicación formada por varios números iguales.




Las potencias están formadas por la base y por el exponente. La base es el número que se está multiplicando varias veces, y el exponente es el número de veces que queremos multiplicar la base. Es decir,




¿CUAL ES EL NÚMERO QUE SE ESTÁ MULTIPLICANDO? -> LA BASE




¿CUÁNTAS VECES LO QUEREMOS MULTIPLICAR -> EL EXPONENTE




Su representación es algo especial: el número de la base se escribe de forma normal y, el exponente se escribe más pequeño que la base en la parte superior derecha.




Vamos a verlo con el siguiente ejemplo:




5 x 5 x 5 x 5 x 5 x 5 x 5




La base en este ejemplo sería 5 y el exponente 7 (pues el 5 aparece 7 veces). Así pues la potencia quedaría escrita así:







Y diríamos al verla que "5 está elevado a 7". A menudo también se expresa utilizando el símbolo ^ entre la base y el exponente. Por lo tanto podríamos escribir 5^7.




Vamos a ver otro ejemplo: 3 x 3 x 3 x 3. En este caso la base sería 3 y el exponente 4. Así pues quedará escrito como potencia:




3 x 3 x 3 x 3 = 34 = 3^4 = 81




Y lo leeríamos como "3 elevado a 4".




Hay una serie de detalles y propiedades sobre las potencias que resulta interesante conocer:





Exponente igual a 1: cualquier número elevado a 1 siempre será el mismo número.




41 = 4


5401 = 540






Exponente igual a 0: cualquier número elevado a 0 siempre será 1.




70 = 1


4320 = 1






Base igual a 10: el exponente indica el número de ceros que tiene el resultado.



102 = 100


105 = 100000






Producto de potencias con la misma base: En este caso vamos a ver qué pasa cuando multiplicamos dos potencias que tienen la misma base (que llamaremos a) y, por el contrario, tienen exponentes diferentes (que llamaremos n y m). Esta expresión se puede simplificar como una potencia con la misma base y sumando ambos exponentes (n + m).




an x am = an+m


22 x 23 = 22+3 = 25






Producto de división con la misma base: En este caso, vamos a ver qué es lo que pasa cuando dividimos dos potencias que tienen la misma base (que llamaremos a) y, por el contrario, tienen exponentes diferentes (que llamaremos n y m). Esta expresión se puede simplificar con una potencia con la misma base y restando el exponente del dividendo al del divisor (n - m).




an : am = an-m


24 : 22 = 24-2 = 22

---

## Cálculo Raíces Cuadradas
- **URL:** https://fun.codelearn.es/theory#course_49_c_lculo_ra_ces_cuadradas
- **Guardado:** 2026-12-17 12:36:42 UTC

El Joven Agustín > Operaciones básicas > Raíces Cuadradas Exactas




Raíces Cuadradas



En matemáticas, una raíz cuadrada de un número x es cualquier número que, multiplicado por sí mismo da x. Por ejemplo, la raíz cuadrada de 16 es 4.




Si conocemos las potencias de grado 2, se trata de encontrar un número que elevado a 2 (también se puede decir "elevar al cuadrado") nos dé el número para el que se está calculando la raíz cuadrada.




Para representar una raíz cuadrada se acostumbra a utilizar el símbolo:




 






Raíces Cuadradas Exactas



A continuación veremos algunos ejemplo de cómo calcular raíces cuadradas exactas, que son aquellas que nos dan un número exacto (es decir, sin coma decimal). Para poder realizar este cálculo debemos entender perfectamente cómo aplicar las potencias de 2!




El cuadrado de un número consiste en elevar este número a 2. Es decir, si imaginamos que este número fuera n, el cuadrado de n sería n2 y se calcula multiplicando el número por sí mismo n x n. Vemos pues que calcular el cuadrado de un número es el mismo que elevarlo a 2. Entonces por qué le decimos cuadrado de un número? Vamos a verlo con un ejemplo usando el número 3:







Para calcular el área de este cuadrado multiplicaríem la base por el lado, es decir, 3 x 3 = 32 = 9.




Es decir, cuando calculamos el cuadrado de cualquier número estamos encontrando el área que tendría un cuadrado de lado n, n x n = n2:







Así pues, para calcular, por ejemplo, la raíz cuadrada de 9, tenemos que encontrar un número que multiplicado por sí mismo nos dé 9. Si pensamos un poco veremos que este número es 3. Por tanto la raíz cuadrada de 9 es 3. Esto se escribiría como:

---


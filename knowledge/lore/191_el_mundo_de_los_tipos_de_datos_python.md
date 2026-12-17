# Lore de la aventura: El Mundo de los Tipos de Datos (Python) (id=191)

## VALORES Y TIPO DE VALORES
- **URL:** https://fun.codelearn.es/theory#course_191_valores_y_tipo_de_valores
- **Guardado:** 2026-12-17 12:36:16 UTC

Extraños jeroglíficos > RegEx a Python > RegEx 42: Clases de caracteres
            
            
              
                
  
  
  
  
  
    
  Clases de caracteres
Cuando nos interese crear un patrón con distintos carácteres, podemos definir clases entre llaves cuadradas.
Ejemplo:
import re

def search(patterns, text):
    for pattern in patterns:
        print( re.findall(pattern, text) )

text = "hala hela hila hola hula"
patterns = ['h[ou]la', 'h[aio]la', 'h[aeiou]la']
search(patterns, text)
Resultado:
['hola', 'hula']['hala', 'hila', 'hola']['hala', 'hela', 'hila', 'hola', 'hula']
Evidentemente los podemos utilizar con repeticiones.
Ejemplo:
import re

def search(patterns, text):
    for pattern in patterns:
        print( re.findall(pattern, text) )

text = "haala heeela hiiiila hoooooola"
patterns = ['h[ae]la', 'h[ae]*la', 'h[io]{3,9}la']
search(patterns, text)
Resultado:
[]['haala', 'heeela']['hiiiila', 'hoooooola']
Cuando utilizamos grupos también podemos utilizar el operador de exclusión ^ para indicar una búsqueda contraria.
Ejemplo:
import re

def search(patterns, text):
    for pattern in patterns:
        print( re.findall(pattern, text) )

text = "hala hela hila hola hula"
patterns = ['h[o]la', 'h[^o]la'] 
search(patterns, text)
Resultado:
['hola']['hala', 'hela', 'hila', 'hula']
Como ya sabemos, otra característica que hace ultra potentes las clases de carácteres, es la capacidad de definir rangos.
Ejemplos de rangos:

[A-Z]: Cualquier carácter alfabético en mayúscula (no especial ni número).
[a-z]: Cualquier carácter alfabético en minúscula (no especial ni número).
[A-Za-z]: Cualquier carácter alfabético en minúscula o mayúscula (no especial ni número).
[A-z]: Cualquier carácter alfabético en minúscula o mayúscula (no especial ni número).
[0-9]: Cualquier carácter numérico (no especial ni alfabético).
[a-zA-Z0-9]: Cualquier carácter alfanumérico (no especial).

Hay que tener en cuenta que cualquier rango puede ser excluido para conseguir el patrón contrario.
Ejemplo:
import re

def search(patterns, text):
    for pattern in patterns:
        print( re.findall(pattern, text) )

text = "hola h0la Hola mola m0la M0la"
patterns = ['h[a-z]la', 'h[0-9]la', '[A-z]{4}', '[A-Z][A-z0-9]{3}'] 
search(patterns, text)
Resultado:
['hola']['h0la']['hola', 'Hola', 'mola']['Hola', 'M0la']

---

## VARIABLES Y ASIGNACIONES
- **URL:** https://fun.codelearn.es/theory#course_191_variables_y_asignaciones
- **Guardado:** 2026-12-17 12:36:16 UTC

El Mundo de los Tipos de Datos > La Tierra de las Variables y las Expresiones > VALORES Y TIPO DE VALORES







Cuando programamos, trabajamos con diferentes tipos de datos (números, letras ...) y los tratamos mediante operaciones para que el programa realice una tarea. Estos datos básicos que utilizamos se denominan "valores". ¿Qué tipos de valores hay? Podemos dividir los valores en dos grandes familias: los valores numéricos y los valores textuales.




Hay dos tipos diferentes de valores numéricos: los enteros y los reales. Es muy fácil diferenciarlos, ya que los reales pueden tener decimales y los enteros no. Por ejemplo, una persona puede medir 1.73 metros de altura: este número es un real. En cambio, Juan tiene 4 sillas: este cuatro es un número entero.




Cómo se llaman los números enteros o reales en Python? Como muchos lenguajes de programación, Python está basado en el inglés. Entero en inglés se llama "integer" pero nosotros lo abreviaremos con las iniciales "int". Un número real en inglés (y también en Python) se llama "float". En resumen, un valor de tipo "int" no podrá tener nunca decimales y un "float" sí.

---

## PRINT
- **URL:** https://fun.codelearn.es/theory#course_191_print
- **Guardado:** 2026-12-17 12:36:16 UTC

El Mundo de los Tipos de Datos > La Tierra de las Variables y las Expresiones > VARIABLES Y ASIGNACIONES




Para trabajar con valores de cualquier tipo necesitamos guardarlos, memorizarlos y, si es necesario, modificarlos. Esto lo haremos mediante las variables. Una variable está formada por un nombre y por un valor o expresión.




El nombre de la variable sirve para identificarla y poderla utilizar en un programa. Como ya ocurría en los parámetros y funciones que hemos visto en los cursos de Logo y Karel, el nombre de una variable debe ser claro y explicativo. Por ejemplo, un buen nombre de variable sería "temperatura", no conviene poner nombres como "valor1" o "prueba".




Cuando utilizamos una variable en un programa trabajaremos con su valor. Por ejemplo, la variable de nombre "temperatura" hace referencia a un valor concreto de tipo "float" que vale 15.4. Cuando queramos hacer operaciones con este valor deberemos llamar la variable "temperatura". Es decir, el valor y el nombre de la variable quedarán enlazados.




Como podemos indicar al programa que la variable de nombre "temperatura" tiene un valor de 15.4? Es muy sencillo, utilizaremos una operación llamada asignación. Para asignar un valor a una variable utilizaremos la siguiente estructura:




nombreVariable = valor o expresión




Por ejemplo:




temperatura = 15.4




Otro ejemplo:




ciudad = "Londres"




Cuando queremos guardar una cadena (texto) en una variable lo haremos poniendo el texto entre comillas simples ' o dobles ".

---

## ENTORNO DE PYTHON
- **URL:** https://fun.codelearn.es/theory#course_191_entorno_de_python
- **Guardado:** 2026-12-17 12:36:17 UTC

El Mundo de los Tipos de Datos > La Tierra de las Variables y las Expresiones > PRINT




Con Python es muy sencillo mostrar valores o expresiones por pantalla. Para ello utilizaremos la instrucción "print()" que en inglés significa imprimir. Por ejemplo, si tenemos la variable "temperatura" que vale 15.4:



>>> print(temperatura)

15.4



La instrucción print no sólo muestra el valor de variables sino que también puede trabajar con valores o expresiones directamente. Por ejemplo:



>>> print(3)

3



La instrucción print también nos permite mostrar por pantalla más de un valor en una sola línea. Para separar los valores utilizaremos la coma ",". Por ejemplo:



>>> temperatura = 15.4

>>> humedad = 82.5

>>> precipitacion = 105.8

>>> print(temperatura, humedad, precipitacion)

15.4 82.5 105.8



Esto también es válido para encadenar textos y variables, por ejemplo:



>>> age = 200

>>> print("¡Ostras, Babar! Ya tienes", age, "años")



Por defecto, el print escribe un salto de línia al final de todo. Esto puede modificarse con el parámetro end="". Por ejemplo, este código



print("hello", end=" ")

print("bye")



Sustituye el salto de línea del primer print por un espacio. La salida de ese programa sería hello bye.

---

## OPERACIONES MATEMÁTICAS 1
- **URL:** https://fun.codelearn.es/theory#course_191_operaciones_matem_ticas_1
- **Guardado:** 2026-12-17 12:36:17 UTC

El Mundo de los Tipos de Datos > La Tierra de las Variables y las Expresiones > ENTORNO DE PYTHON




Éste es el entorno que utilizaremos para programar con Python. A la derecha tendremos el editor que ya conocemos y a la izquierda tendremos la salida de nuestro programa.

---

## OPERACIONES MATEMÁTICAS 2
- **URL:** https://fun.codelearn.es/theory#course_191_operaciones_matem_ticas_2
- **Guardado:** 2026-12-17 12:36:17 UTC

El Mundo de los Tipos de Datos > La Tierra de las Variables y las Expresiones > OPERACIONES MATEMÁTICAS 1




Operaciones matemáticas en Python



Suma +




Resta -




Multiplicación *




División decimal /




División entera //




Poténcia **




 




Ejemplos:



>>> print(3 * 5)

15

>>> print(5 ** 2)

25



 




Si tenemos valores numéricos (de tipo int o float) podemos realizar distintas operaciones matemáticas con ellos. Algunas de las operaciones que se pueden realizar son:

Suma + Por ejemplo:



>>> print(3+4)

7



Resta - Por ejemplo:



>>> print(8-2)

6



Multiplicación * Por ejemplo:



>>> print(5*3)

15



División decimal / . Siempre nos dará un número decimal. Por ejemplo:



>>> print(5/2)

2.5

>>> print(6/2)

3.0



División entera //. Siempre eliminará la parte decimal del resultado. Por ejemplo:



>>> print(5//2)

2

>>> print(6//2)

3



Poténcia ** Por ejemplo:



>>> print(5**2)

25



¿Cuál es el orden en el que se resuelven diferentes operaciones matemáticas dentro de una misma expresión? El orden con el que Python ejecuta las operaciones anteriores es exactamente el mismo que se utiliza en matemáticas. Estas son las operaciones ordenadas de mayor prioridad a menos:
paréntesis () → elevar ** → multiplicación y división * / y // → suma y resta + i -

Si las operaciones tienen la misma prioridad (como la suma y la resta o la división y la multiplicación) siempre se resolverán las operaciones de izquierda a derecha. Python nos permite utilizar los paréntesis () para modificar el orden habitual de las operaciones. Por ejemplo:



>>> print(3*(5-1)//2)

6



En la operación anterior, primero se resuelve el resto de dentro de los paréntesis ya que éstos siempre tienen la máxima prioridad: 5-1 = 4. Luego hacemos la multiplicación ya que está a la izquierda de la división: 3*4 = 12 .Por último, calculamos la división entera: 12//2 = 6.

¿Qué pasaría si en esta expresión no estuvieran los paréntesis?



>>> print(3*5-1//2)

15



En este caso, las operaciones con mayor prioridad son la multiplicación y la división, que resolveremos de izquierda a derecha: 3*5 = 15 y 1//2 = 0. Recuerda que la división entera entre dos números enteros no da decimales en el resultado! (Si fuera división decimal sería 0.5). Por último, deberemos resolver el resto: 15 - 0 = 15

Además de realizar operaciones con valores de tipo numérico, también se pueden utilizar variables de tipo numérico. Por ejemplo:



operand1 = 4

operand2 = 5





>>> print(operand1 + operand2)

9

---

## OPERACIONES MATEMÁTICAS 3
- **URL:** https://fun.codelearn.es/theory#course_191_operaciones_matem_ticas_3
- **Guardado:** 2026-12-17 12:36:17 UTC

El Mundo de los Tipos de Datos > La Tierra de las Variables y las Expresiones > OPERACIONES MATEMÁTICAS 2




En Python, cuando dividimos con dos barras (//) decimos que estamos realizando una DIVISIÓN ENTERA, es decir, que el resultado de la división no tendrá decimales.



>>> 5 // 2

2



Por el contrario, la divisón real será siempre un número decimal y se expresa con una sola barra (/):



>>> 5 / 2

2.5

>>> 4 / 2

2.0

---

## EXPRESIONES
- **URL:** https://fun.codelearn.es/theory#course_191_expresiones
- **Guardado:** 2026-12-17 12:36:17 UTC

El Mundo de los Tipos de Datos > La Tierra de las Variables y las Expresiones > OPERACIONES MATEMÁTICAS 3
            
            
              
                
  
  
  
  
  
    
  Para poder resolver las expresiones matemáticas necesitamos aprender el orden de los operadores, pues las operaciones combinadas no se pueden resolver de manera aleatoria, se debe seguir un orden:
Paso 1, realizamos las operaciones que estén dentro de un paréntesis.
Por ejemplo, si tenemos 3 * (2 + 4):
Primero resolvemos la operación dentro del paréntesis: 2 + 4 = 6, y luego completamos el cálculo, 3 * 6 = 18.
Paso 2: Resolvemos las potencias.
Por ejemplo, si tenemos 2 * 4 ** 2:
Primero resolvemos la potencia , 4 ** 2 = 16, y luego completamos el cálculo, 2 * 16 = 32.
Paso 3: Hacemos las multiplicaciones y divisiones, siempre de izquierda a derecha.
Por ejemplo, si tenemos 24/6 * 2:
Primero realizamos la diviso (porque está más a la izquierda que la multiplicación), 24/6 = 4.0, y seguidamente la multiplicación: 4.0 * 2 = 8.0.
Paso 4: Por último , hacemos las sumas y las restas.
Por ejemplo, si tenemos 2 + 3 * 5:
Primero hacemos la multiplicación, 3 * 5 = 15, y luego la suma, 2 +15 = 17.

---

## OPERACIONES MATEMÁTICAS AVANZADAS
- **URL:** https://fun.codelearn.es/theory#course_191_operaciones_matem_ticas_avanzadas
- **Guardado:** 2026-12-17 12:36:17 UTC

El Mundo de los Tipos de Datos > La Tierra de las Variables y las Expresiones > EXPRESIONES







Una expresión es una combinación de valores, variables y operaciones que se pueden resolver obteniendo un valor como resultado. Por ejemplo, si tenemos una variable precio que vale 20, podemos definir las siguientes expresiones:



5 + 6

precio / 2

3 * precio

precio + precio



Todos los casos anteriores tienen en común que se pueden resolver y el resultado es un valor. De arriba abajo, los resultados son 11, 10.0, 60 y 40.




A una variable le podemos asignar un valor (como hemos visto hasta ahora) pero también le podemos asignar una expresión. Por ejemplo: precio = 45 + 2. Cuando tenemos un caso como este, el intérprete de Python calcula cuánto vale la expresión a la derecha del signo igual y asigna el valor a la variable. Por ejemplo



>>> precio = 45 + 2

>>> print(precio)

47



También podemos crear expresiones donde haya más de una variable. Observa este caso:



>>> precio = 25

>>> descuento = 4

>>> preciofinal = precio - descuento

>>> print(preciofinal)

21



Pasos que realiza el intérprete de Python:
1. precio = 25
2. descuento = 4
3. 25 - 4 = 21
4. preciofinal = 21 (asignación)




También podemos llamar la misma variable más de una vez en una expresión. Observa estos casos:



>>> precio = 12

>>> preciofinal = precio + precio

>>> print(preciofinal)

24

>>> precio = 12

>>> precio = precio + 2

>>> print(precio)

14



Pasos que realiza el intérprete de Python:
1. precio = 12
2. 12 + 2
3. precio = 14 (asignación)




Recuerda que siempre se calcula primero la expresión de la derecha y, al final, se realiza la asignación.




Como es muy habitual tener que incrementar (por ejemplo, sumar 1) o disminuir (por ejemplo, restar 1) el valor de una variable, Python nos ofrece una manera abreviada de escribirlo. Observa estas dos expresiones, aunque se escriban diferente, representan exactamente lo mismo:



precio = precio + 1

precio + = 1



En ambos casos incrementaremos el valor del precio sumándole 1. Si queremos restar 1 al precio lo podemos hacer de estas dos maneras:



precio = precio - 1:

precio - = 1



Los nombres de variables en Python deben cumplir las siguientes condiciones:





Pueden tener números y letras.


Deben empezar por una letra.


Deben estar en minúsculas.


Deben tener sentido.





Por ejemplo, algunos nombres correctos: precio, precio2.
Por ejemplo, algunos nombres incorrectos: 2precio, Precio, PRECIO, %precio




Para que la expresión sea correcta, las operaciones matemáticas que hemos visto hasta ahora necesitan dos operandos para funcionar. Es decir, para sumar necesitamos dos valores o expresiones, si sólo hay ponemos una nos saldrá un error. Por ejemplo:




precio = 4




Expresiones correctas: 2+3, 2-precio, precio*precio
Expresiones incorrectas: 2+, / 4, 6 *

---

## LOS ERRORES MÁS HABITUALES EN PYTHON
- **URL:** https://fun.codelearn.es/theory#course_191_los_errores_m_s_habituales_en_python
- **Guardado:** 2026-12-17 12:36:17 UTC

El Mundo de los Tipos de Datos > La Tierra de los Booleanos > OPERACIONES MATEMÁTICAS AVANZADAS




Operaciones matemáticas avanzadas



A parte de las operaciones que hemos visto en el capítulo anterior también hay otros operadores o comandos.



Operador/Comando

Definición

Ejemplo

El símbolo %

No sirve para calcular un tanto por ciento, sino que calcula el residuo que nos queda después de dividir dos números.

Calculamos el residuo de 6 entre 2:




>>> print(6%2)




0

La instrucción "abs"

Sirve para obtener el valor absoluto de un número (es el mismo número pero sacándole el signo ya sea positivo o negativo).

Calculamos el valor absoluto de -2 y 2:




>>> print(abs(-2), abs(2))




2 2

Raíz cuadrada

Se pueden calcular raíces cuadradas de otra manera pero no utilizaremos ninguna instrucción nueva para hacerlo. Si sabemos que una raíz cuadrada es exactamente lo mismo que hacer una potencia elevada a 0.5 lo tenemos muy fácil.

Calculamos la raíz cuadrada de 9:




>>> print(9**0.5)




3

---

## EXPRESIONES BOOLEANAS
- **URL:** https://fun.codelearn.es/theory#course_191_expresiones_booleanas
- **Guardado:** 2026-12-17 12:36:17 UTC

El Mundo de los Tipos de Datos > La Tierra de los Booleanos > LOS ERRORES MÁS HABITUALES EN PYTHON




Cuando nuestro programa Python contiene algún error, nos aparece un mensaje que nos da indicaciones de cuál puede ser el tipo de error que hemos cometido.




Hay que mirar siempre con atención este mensaje, pues nos puede ser de mucha ayuda para arreglar nuestro programa.




 




Error: Name X is not defined




Este mensaje indica que se está usando una función X que no está definida. ¡Revisa que las funciones tengan el nombre correctamente escrito!




 




Error: X() takes no arguments (Y given)




Este mensaje indica que cuando hemos definido la función X, no le hemos indicado que necesite ningún parámetro. En cambio, cuando se ha llamado a la función, se le han pasado Y parámetros.




 




Error: X() takes exactly Y arguments (Z given)




Este mensaje indica que cuando hemos definido la función X, le hemos indicado que necesita Y parámetros. En cambio, cuando se ha llamado a la función, se le han pasado Z parámetros.




 




Error: global name 'X' is not defined




Este mensaje indica que estamos usando una variable (o un parámetro) X que no se ha definido anteriormente.




 




Error: IndentationError: expected an indented block




Este mensaje indica que Python esperaba encontrar una instrucción indentada más adentro. ¡Revisa que después de todos los dos puntos, la siguiente instrucción esté escrita más adentro!




 




Error: IndentationError: unindent does not match any outer indentation level




Este mensaje indica que Python ha encontrado una instrucción que está mal alineada respecto a todas las demás. ¡Revisa que todas las líneas estén donde les toca!




 




Error: SyntaxError: invalid syntax




Este mensaje indica que hay alguna instrucción Python mal escrita. ¡Revisa que las tengas bien escritas y que todos los paréntesis y llaves estén bien cerrados!

---

## LOS OPERADORES LÓGICOS
- **URL:** https://fun.codelearn.es/theory#course_191_los_operadores_l_gicos
- **Guardado:** 2026-12-17 12:36:17 UTC

El Mundo de los Tipos de Datos > La Tierra de los Booleanos > EXPRESIONES BOOLEANAS




Expresiones booleanas



Una expresión booleana es una expresión que devuelve un valor booleano, es decir, True o False.




Por ejemplo, el operador de igualdad (==) compara dos valores y devuelve True si son iguales, y False si no lo son.




 



¿Qué es un booleano?



Los booleanos sirven para almacenar datos que sólo pueden ser True o False, verdad o mentira, 1 o 0.

---

## OPERADORES DE COMPARACIÓN
- **URL:** https://fun.codelearn.es/theory#course_191_operadores_de_comparaci_n
- **Guardado:** 2026-12-17 12:36:17 UTC

El Mundo de los Tipos de Datos > La Tierra de los Booleanos > LOS OPERADORES LÓGICOS
            
            
              
                
  
  
  
  
  
    
  Los operadores lógicos and, or and not

and → Para que la expresión A and B se evalúe como verdadero (True), tanto A como B deben tener el valor verdadero (True).
or → Para que la expresión A or B se evalúe como verdadero (True), o A, o B, o ambos a la vez, deben tener el valor verdadero.
not → Para que la expresión not A se evalúe como verdadero (True), A debe tener el valor falso (False).

---

## CONVERSIÓN DE TIPO
- **URL:** https://fun.codelearn.es/theory#course_191_conversi_n_de_tipo
- **Guardado:** 2026-12-17 12:36:17 UTC

El Mundo de los Tipos de Datos > La Tierra de los Booleanos > OPERADORES DE COMPARACIÓN




Operadores de Comparación



Tenemos otro tipo de operadores que se llaman operadores de comparación.




Estos operadores se utilizan mucho con las operaciones booleanas. Son:




mayor que: >




menor que: <




mayor o igual que: >=




menor o igual que: <=




igual que: ==




diferente que: !=










Ejemplos



El resultado de una operación de comparación es “True” o “False”, verdadero o falso.




Por ejemplo:




>>> 8 > 3        → Comparamos si 8 es mayor que 3.




True




El resultado es True, es decir, es cierto.




>>> 5 == 4        → Comparamos si 5 es igual que 4.




False




El resultado es False, es decir, es falso.




 




>>> 2 <= 2        → Comparamos si 2 es menor o igual que 2.




True




El resultado es True, es decir, es cierto.




 




>>> 6 != 4        → Comparamos si 6 es diferente a 4.




True




El resultado es True, es decir, es cierto.

---

## ESTRUCTURAS CONDICIONALES: RECORDAMOS
- **URL:** https://fun.codelearn.es/theory#course_191_estructuras_condicionales_recordamos
- **Guardado:** 2026-12-17 12:36:17 UTC

El Mundo de los Tipos de Datos > La Tierra de los Booleanos > CONVERSIÓN DE TIPO




Conversión de tipo



Cada tipo de valor de Python tiene asociada una función predeterminada que permite convertir valores de otro tipo en valores de éste. Estas funciones son:




int() → convierte un valor a entero.




str() → convierte un valor a string/cadena de texto.




bool() → convierte un valor en booleano.




float() → convierte un valor a real.




Si no es posible la conversión, se mostrará un error por pantalla.

---

## ESTRUCTURAS CONDICIONALES CON PYTHON I
- **URL:** https://fun.codelearn.es/theory#course_191_estructuras_condicionales_con_python_i
- **Guardado:** 2026-12-17 12:36:17 UTC

El Mundo de los Tipos de Datos > La Tierra de la Sintaxis Python > ESTRUCTURAS CONDICIONALES: RECORDAMOS




Estructuras condicionales



Recordemos lo que aprendimos en Karel sobre los condicionales:





Un IF sirve para comprobar si determinados valores cumplen una serie de condiciones y, en caso afirmativo, decidir qué acciones queremos llevar a cabo.


Solo se puede usar un ELSE y debe ser la última opción, ejecutándose sólo si el IF ha resultado ser False.

---

## ESTRUCTURAS CONDICIONALES CON PYTHON II
- **URL:** https://fun.codelearn.es/theory#course_191_estructuras_condicionales_con_python_ii
- **Guardado:** 2026-12-17 12:36:17 UTC

El Mundo de los Tipos de Datos > La Tierra de la Sintaxis Python > ESTRUCTURAS CONDICIONALES CON PYTHON I
            
            
              
                
  
  
  
  
  
    
  Estructuras condicionales en Python
Partiendo de la diapositiva anterior en la que se nos recordaba qué era un IF y un ELSE, ahora veremos qué estructura tienen en Python:
if condicion:
    instrucciones
if condicion:
    instrucciones
else:
    instrucciones
 
 
Ejemplos:
edat = int(input("¿Cuántos años tienes?"))

if edat < 18:
    print("Eres menor de edad")
else:
    print("Eres mayor de edad")
Unos ejemplos de salida de este programa serían:
¿Cuántos años tienes? 16
Eres menor de edad
¿Cuántos años tienes? 19
Eres mayor de edad
 
Una de las características más distintivas de Python es el uso de indentaciones para marcar los bloques de código. Seguramente te habrás dado cuenta de que, en los ejemplos anteriores, las sentencias que forman parte de cada rama del condicional se encuentran alineadas hacia el interior. Esto es OBLIGATORIO, pues es el mecanismo que utiliza Python para saber cuándo hay que ejecutar cada instrucción. Así, si se cumple la condición del if, se ejecutarán todas las instrucciones indentadas hacia dentro.
Por lo general es una buena práctica no mezclar tabuladores y espacios al programar en Python, pues esto puede probar un IndenationError y hacer que nuestro programa no funcione.

---

## ESTRUCTURAS CONDICIONALES ANIDADAS
- **URL:** https://fun.codelearn.es/theory#course_191_estructuras_condicionales_anidadas
- **Guardado:** 2026-12-17 12:36:17 UTC

El Mundo de los Tipos de Datos > La Tierra de la Sintaxis Python > ESTRUCTURAS CONDICIONALES CON PYTHON II




Estructuras condicionales en Python



Un elif es como un if pero siempre se ejecutará después de un if y, si éste ha devuelto como respuesta False, entonces se comprobarán sucesivamente todos los elif hasta encontrar uno por el que se cumpla la condición o, si no, se ejecutará como última instrucción el else.



if condicion: # Si resulta False se ejecutará el elif

    instrucciones





elif condicion: # Si resulta False se ejecutará el else *

    instrucciones





else:

    instrucciones




* Podemos poner tantos elif como queramos



Ejemplos:


edad = int(input("¿Cuántos años tienes?"))

if edad < 0:

    print("No puedes tener una edad negativa")

elif edad >= 120:

    print("¿Seguro que tienes", edad, "años?")

elif edad >=18:

    print("Eres mayor de edad")

else:

    print("Eres menor de edad")


¿Cuántos años tienes? -1

No puedes tener una edad negativa


¿Cuántos años tienes? 120

¿Seguro que tienes 120 años?


¿Cuántos años tienes? 18

Eres mayor de edad


¿Cuántos años tienes? 2

Eres menor de edad

---

## FUNCIONES CON PYTHON: ESTRUCTURA
- **URL:** https://fun.codelearn.es/theory#course_191_funciones_con_python_estructura
- **Guardado:** 2026-12-17 12:36:17 UTC

El Mundo de los Tipos de Datos > La Tierra de la Sintaxis Python > ESTRUCTURAS CONDICIONALES ANIDADAS




Estructuras condicionales anidadas



Los condicionales pueden ir anidados unos dentro de otros. Los condicionales anidados dentro de otro sólo se ejecutarán si el condicional al que están anidados devuelve como respuesta True.



if condicion1:





    instrucciones





    if condicion2:





        instrucciones





        if condicion3:





            instrucciones




 




Si condición1 devuelve como respuesta False, saldremos del condicional y no se ejecutarán ni condición2 ni condición3. Si devuelve como respuesta True, se ejecutará la condición2.




Si condición2 devuelve como respuesta False, saldremos del condicional y no se ejecutará condición3. Si devuelve como respuesta True, se ejecutará la condición3.




Ejemplos:


hijo_unico = input("¿Eres hijo único (responde S o N)?")





if hijo_unico == "N":

    hermanos = int(input("¿Cuántos hermanos tienes?"))

    if hermanos >=3:

        print("Eres familia numerosa")

    else:

        print("No eres familia numerosa")

else:

    print("¡Cuida de tus padres!")






 




La salida por pantalla en una ejecución de prueba del programa sería:



¿Eres hijo único (respondre S o N)? N

¿Cuántos hermanos tienes? 3

Eres familia numerosa



 



¿Eres hijo único (respondre S o N)? N

¿Cuántos hermanos tienes? 1

No eres familia numerosa



 



¿Eres hijo único (respondre S o N)? S

¡Cuida de tus padres!

---

## COMO LLAMAR LAS FUNCIONES CON PYTHON
- **URL:** https://fun.codelearn.es/theory#course_191_como_llamar_las_funciones_con_python
- **Guardado:** 2026-12-17 12:36:17 UTC

El Mundo de los Tipos de Datos > La Tierra de la Sintaxis Python > FUNCIONES CON PYTHON: ESTRUCTURA




Ejemplos de funciones en Python


Sin parámetros:


def hola():

    print("Hola")





hola() # Llamada a la función




Nos mostrará por pantalla:



Hola



 



Con parámetros:


def numero(x):

    print(x)





numero(20) # Llamada a la función pasando el 20 como parámetro




Nos mostrará por pantalla:



20









Funciones en Python: estructura


def nombre_funcion():

    secuencia de instrucciones



Todas comparten:





Una cabecera que comienza con def y termina con dos puntos :


Un cuerpo consistente de una o más sentencias Python, correctamente tabuladas.





 



¿Qué es una función?



Una función es una secuencia de instrucciones que realizan una tarea concreta y que identificamos con un nombre. Ejemplo:

def nombre_de_la_funcion(parámetros que recibe la funcion para hacer su tarea):

Dentro de la función puede haber cualquier número de sentencias, pero deben estar indentadas a partir de la línea def.

Una función puede llamarse repetidamente, y también se puede llamar una función dentro de otra función.

Las funciones resultan muy útiles, ya que permiten agrupar una secuencia de órdenes bajo un nombre y así simplificar la construcción de un programa dividiendo el programa a realizar en otros más pequeños y simples de utilizar.

---

## LA SENTENCIA RETURN
- **URL:** https://fun.codelearn.es/theory#course_191_la_sentencia_return
- **Guardado:** 2026-12-17 12:36:17 UTC

El Mundo de los Tipos de Datos > La Tierra de la Sintaxis Python > COMO LLAMAR LAS FUNCIONES CON PYTHON




Cómo llamar a las funciones en python




Podemos llamar una función tantas veces como queramos.


Podemos llamar una función dentro de otra función.





Tanto si llamamos a una función desde dentro de otra función o no, lo haremos de la siguiente manera:




Si no tiene parámetros → funcion()




Si tiene parámetros → funcion(parametros)




 



Ejemplos de llamada de funciones en python



Ejemplo de llamada a una función



def porPantalla(n):

    print n





porPantalla("python")




El resultado que se mostrará por pantalla:



python




Ejemplo de llamada a una función dentro de otra función



def porPantallaPor2(n):

    print(2 * n)





def porPantalla(n):

    print(n)

    porPantallaPor2("hola")





porPantalla("python")




El resultado que se mostrará por pantalla



python
holahola

---

## RECORDAMOS LAS ESTRUCTURAS ITERATIVAS
- **URL:** https://fun.codelearn.es/theory#course_191_recordamos_las_estructuras_iterativas
- **Guardado:** 2026-12-17 12:36:17 UTC

El Mundo de los Tipos de Datos > La Tierra de la Sintaxis Python > RECORDAMOS LAS ESTRUCTURAS ITERATIVAS




Estructuras iterativas



A veces puede ser necesario repetir varias veces el mismo bloque de código: a esto se llama iterar.

---

## ESTRUCTURAS ITERATIVAS CON PYTHON
- **URL:** https://fun.codelearn.es/theory#course_191_estructuras_iterativas_con_python
- **Guardado:** 2026-12-17 12:36:17 UTC

El Mundo de los Tipos de Datos > La Tierra de la Sintaxis Python > RECORDAMOS LAS ESTRUCTURAS ITERATIVAS
            
            
              
                
  
  
  
  
  
    
  Estructuras iterativas
A veces puede ser necesario repetir varias veces el mismo bloque de código: a esto se llama iterar.

---

## ENTRADAS DE TECLADO: INPUT()
- **URL:** https://fun.codelearn.es/theory#course_191_entradas_de_teclado_input
- **Guardado:** 2026-12-17 12:36:17 UTC

El Mundo de los Tipos de Datos > La Tierra de la Sintaxis Python > ESTRUCTURAS ITERATIVAS CON PYTHON




Estructuras iterativas en python: while



Una de las estructuras iterativas de Python es el while, que tiene la siguiente estructura:




while condicion:




    instrucciones




 Ejemplo:



i = 1

while i <= 3: *

    print(i)

    i += 1

print("Final")





* Mientras el valor de i sea menor o igual a 3 se irá incrementando su valor en 1.




 La salida por pantalla sería:



1
2
3
Final



Ejemplo:



i = 1

while i <= 50: *

    print(i)

    i = 3 * i + 1

print("Final")



 * Mientras el valor de i sea menor o igual a 50 se irá multiplicando su valor por 3 y se le sumará 1.




Y la salida por pantalla sería:



1
4
13
40
Final

---

## EJEMPLOS DE ENTRADAS DE TECLADO
- **URL:** https://fun.codelearn.es/theory#course_191_ejemplos_de_entradas_de_teclado
- **Guardado:** 2026-12-17 12:36:18 UTC

El Mundo de los Tipos de Datos > La Tierra de la Sintaxis Python > ENTRADAS DE TECLADO: INPUT()




INPUT



 




Hay veces en las que necesitamos conseguir información del usuario. Por ejemplo, pedir el nombre o la edad. Python nos proporciona la instrucción input().



respuesta = input("¿Cómo te llamas? ")

print("Hola", respuesta)



La instrucción pedirá al usuario el texto "¿Cómo te llamas?" y guardará la respuesta a la variable respuesta. Ésta se podrá utilizar más adelante.

El texto que se pasa a la función input() se llama prompt y es muy importante que dé instrucciones al usuario sobre qué datos debe introducir.

---

## INTERESANTE ... FUNCIONES
- **URL:** https://fun.codelearn.es/theory#course_191_interesante_funciones
- **Guardado:** 2026-12-17 12:36:18 UTC

El Mundo de los Tipos de Datos > La Tierra de la Sintaxis Python > EJEMPLOS DE ENTRADAS DE TECLADO




RAW_INPUT


valor = raw_input("¿Cuántos años tienes?")

print "¡Tienes " + valor + " años!"



>>> ¿Cuántos años tienes? 20




>>> ¡Tienes 20 años!










nombre = raw_input("¿Cómo te llamas?")

print "¡Hola, " + nombre + "!"



>>> ¿Cómo te llamas? Arturo




>>> ¡Hola, Arturo!




 




Fíjate: en este caso no necesitamos especificar el tipo, como hemos dicho, lo interpreta como un String.




 



INPUT


valor = input("¿Cuántos años tienes?")

print "¡Tienes", valor, "años!"



>>> ¿Cuántos años tienes? 10 + 5 * 2




>>> ¡Tienes 20 años!





nombre = input("¿Cómo te llamas?")

print "¡Hola,", nombre, "!"



>>> ¿Cómo te llamas? “Arturo”




>>> ¡Hola, Arturo!




 




Fíjate: Hay que tener en cuenta que input interpreta lo que escribimos como cógido Python, y si es un String se lo tendremos que especificar con “”, si no nos dará error (en este caso sería mejor usar raw_input).

---

## TIPO DE DATOS COMPUESTOS
- **URL:** https://fun.codelearn.es/theory#course_191_tipo_de_datos_compuestos
- **Guardado:** 2026-12-17 12:36:18 UTC

El Mundo de los Tipos de Datos > La Tierra de la Sintaxis Python > EJEMPLOS DE ENTRADAS DE TECLADO




INPUT Y CAMBIO DE TIPO



El resultado de input() será siempre una cadena. Si deseamos realizar una operación matemática a partir de una respuesta del usuario, deberemos utilizar input() junto con int() o float().



edad = int(input("Introduce tu edad: "))


Ejemplo:


number_string = input("Enter a number: ")

number_int = int(number_string)





print("number_string * 4 =", number_string*4)

print("number_int * 4 =", number_int*4)




Obtendremos el siguiente resultado:



Enter a number: 8

number_string * 4 = 8888

number_int * 4 = 32

---

## FUNCIÓN LEN()
- **URL:** https://fun.codelearn.es/theory#course_191_funci_n_len
- **Guardado:** 2026-12-17 12:36:18 UTC

El Mundo de los Tipos de Datos > La Tierra de las Cadenas > TIPO DE DATOS COMPUESTOS




Tipos de datos compuestos



Hasta ahora hemos visto distintos tipos de datos: INT, FLOAT y BOOL.




El tipo de datos cadena de caracteres es cualitativamente distinto de los otros, este está formado por piezas más pequeñas: los caracteres.




Los tipos de datos que se componen de piezas más pequeñas se conocen como tipos de datos compuestos.




Podemos seleccionar un carácter concreto de una cadena de caracteres con la siguiente operación:



text = "cadena"

letter = text[num_letra]



 



Ejemplos


text = "Hola" 

letter = text[1]

print(letter)



El resultado por pantalla de ejecutar el código anterior será ‘o’.




Esto es así puesto que las posiciones de los caracteres en una cadena siempre empiezan a contar desde 0, así que si quisiéramos obtener la H deberíamos escribir text[0].

---

## Operaciones con cadenas
- **URL:** https://fun.codelearn.es/theory#course_191_operaciones_con_cadenas
- **Guardado:** 2026-12-17 12:36:18 UTC

El Mundo de los Tipos de Datos > La Tierra de las Cadenas > FUNCIÓN LEN()




Función len()



Devuelve el número total de caracteres que componen una cadena.




Podemos hacerlo de dos maneras:




1. Guardamos la cadena en una variable



cadena = "de texto"

len(cadena)



2. Le pasamos la cadena directamente



len("cadena de texto")



Si se opta por esta segunda opción hay que tener en cuenta que se deben poner siempre las comillas para delimitar el texto, o Python nos devolverá un error.



len(cadena de texto) # Incorrecto 



 



Ejemplos


fruta = "banana"

len(fruta) # Por pantalla veríamos 6

len("banana") # Por pantalla veríamos 6

---

## SEGMENTOS DE CADENAS
- **URL:** https://fun.codelearn.es/theory#course_191_segmentos_de_cadenas
- **Guardado:** 2026-12-17 12:36:18 UTC

El Mundo de los Tipos de Datos > La Tierra de las Cadenas > Operaciones con cadenas




Existen también dos operaciones matemáticas para las cadenas (los textos),¡pero que son un poco especiales!




Concatenación (+)




Por ejemplo:




>>> "hola" + "adios"




Resulta en:



 "holaadios"



Así, aunque el símbolo es el mismo que el de la suma (y lo que hace la operación se parece mucho a una suma), el nombre de la operación cambia y llamaremos concatenación de cadenas.




Repetición (*)




Por ejemplo:




>>> "hola" * 3




Resulta en:



 "holaholahola"



Así pues, lo que hace esta operación es repetir una cadena un número de veces. Por lo tanto, podríamos decir que se parece a la multiplicación, pero la llamamos repetición.

---

## FUNCIONES PARA MANIPULAR CADENAS
- **URL:** https://fun.codelearn.es/theory#course_191_funciones_para_manipular_cadenas
- **Guardado:** 2026-12-17 12:36:18 UTC

El Mundo de los Tipos de Datos > La Tierra de las Cadenas > SEGMENTOS DE CADENAS




Segmentos de cadenas



Una subcadena de una cadena se llama un segmento. Seleccionar un segmento es similar a seleccionar un carácter.



cadena = "de texto"

subcadena = cadena[posicion1:posicion2]



 



Ejemplos


s = "Pedro, Pablo y María"

print(s[0:5])



El resultado por pantalla sería:



Pedro



Como vemos, este último código nos muestra los caracteres entre la posición 0 y la 5, la 0 incluida y la 5 no.




Como nota interesante, si omitimos el primer operador de segmentación éste valdrá 0.



s = "Pedro, Pablo y María"

print(s[:5])

---

## EL BUCLE FOR
- **URL:** https://fun.codelearn.es/theory#course_191_el_bucle_for
- **Guardado:** 2026-12-17 12:36:18 UTC

El Mundo de los Tipos de Datos > La Tierra de las Cadenas > FUNCIONES PARA MANIPULAR CADENAS




Python cuenta con diversas funciones que nos ayudarán a manipular cadenas. Algunas de estas son:




- cadena.count("a") → devuelve un entero que es la cantidad de "a" que hay en la cadena.
- cadena.capitalize() → devuelve la misma cadena con la primera letra en mayúscula.
- cadena.endswith("a") → devuelve True / False dependiendo si la cadena termina con la subcadena indicada.
- cadena.startswith("a") → devuelve True / False dependiendo si la cadena comienza con la subcadena indicada.
- cadena.replace("a", "b") → devuelve la cadena reemplazando las "a" por "b".
- cadena.islower() → devuelve True si la cadena es toda en minúsculas.
- cadena.isupper() → devuelve True si la cadena es toda en mayúsculas.




Ejemplos:



>>> "babar".count('a')

2

>>> "babar".capitalize()

"Babar"

>>> "babar".replace("a", "e")

"beber"

>>> "babar".islower()

True

---

## COMPARACIÓN DE CADENAS
- **URL:** https://fun.codelearn.es/theory#course_191_comparaci_n_de_cadenas
- **Guardado:** 2026-12-17 12:36:18 UTC

El Mundo de los Tipos de Datos > La Tierra de las Cadenas > EL BUCLE FOR




Si queremos recorrer una cadena de caracteres de principio a fin, podemos utilizar un bucle como los que hemos visto hasta ahora con el "while". La condición que solemos utilizar para controlar el fin del bucle es la función "len" que hemos visto en las diapositivas anteriores. Por ejemplo, tenemos un bucle que coge cada letra de una cadena y la muestra por pantalla:



index = 0

while index < len(cadena):

    letra = cadena [index]

    print(letra)

    index += 1



En este bucle, inciciamos el índice a 0 y lo vamos incrementando cada vez. Las sentencias que hay dentro del bucle se ejecutarán siempre y cuando no nos pasamos de la longitud de la cadena. El último carácter que mostraremos será el que corresponde a len(cadena) - 1 (recordemos que las posiciones de la cadena empiezan a contar por el número 0).




Esta operación de recorrer una cadena entera es muy habitual, por ello, el lenguaje Python nos proporciona una forma abreviada de hacer el bucle while. Este bucle nuevo es el bucle "for" y funciona de la siguiente manera:



for letra in cadena:

    print(letra)



El bucle "for" siempre recorre todas las posiciones de la cadena, de la 0 a la len - 1 sin que le tengamos que indicar nada. Además, a cada vuelta del bucle for, la variable "letra" toma el valor de los diferentes caracteres que forman la cadena.




Así pues, un bucle for y un bucle while que hacen lo mismo: muestran por pantalla los caracteres de una cadena letra a letra. Veamos un ejemplo:





Bucle for



s = "Python"

for letra in s:

    print(letra)



La variable letra a cada vuelta del bucle for toma el valor de un carácter distinto de la cadena s.




Resultado de la consola:



P
y
t
h
o
n



 




Bucle while



s = "Python"

indice = 0

while indice < len(s):

    letra = s[indice]

    print(letra)

    indice += 1



La variable indice aumenta de valor a cada vuelta del bucle while y cada vez nos indica un carácter distinto de la cadena s. Finalmente, el bucle termina cuando el valor de indice es igual a su longitud.




Resultado de la consola:



P
y
t
h
o
n

---

## LOS OPERADORES 'IN' Y 'NOT IN'
- **URL:** https://fun.codelearn.es/theory#course_191_los_operadores_in_y_not_in
- **Guardado:** 2026-12-17 12:36:18 UTC

El Mundo de los Tipos de Datos > La Tierra de las Cadenas > EL BUCLE FOR
            
            
              
                
  
  
  
  
  
    
  Si queremos recorrer una cadena de caracteres de principio a fin, podemos utilizar un bucle como los que hemos visto hasta ahora con el "while". La condición que solemos utilizar para controlar el fin del bucle es la función "len" que hemos visto en las diapositivas anteriores. Por ejemplo, tenemos un bucle que coge cada letra de una cadena y la muestra por pantalla:
index = 0
while index < len(cadena):
    letra = cadena [index]
    print(letra)
    index += 1
En este bucle, inciciamos el índice a 0 y lo vamos incrementando cada vez. Las sentencias que hay dentro del bucle se ejecutarán siempre y cuando no nos pasamos de la longitud de la cadena. El último carácter que mostraremos será el que corresponde a len(cadena) - 1 (recordemos que las posiciones de la cadena empiezan a contar por el número 0).
Esta operación de recorrer una cadena entera es muy habitual, por ello, el lenguaje Python nos proporciona una forma abreviada de hacer el bucle while. Este bucle nuevo es el bucle "for" y funciona de la siguiente manera:
for letra in cadena:
    print(letra)
El bucle "for" siempre recorre todas las posiciones de la cadena, de la 0 a la len - 1 sin que le tengamos que indicar nada. Además, a cada vuelta del bucle for, la variable "letra" toma el valor de los diferentes caracteres que forman la cadena.
Así pues, un bucle for y un bucle while que hacen lo mismo: muestran por pantalla los caracteres de una cadena letra a letra. Veamos un ejemplo:
Bucle for
s = "Python"
for letra in s:
    print(letra)
La variable letra a cada vuelta del bucle for toma el valor de un carácter distinto de la cadena s.
Resultado de la consola:
Python
 
Bucle while
s = "Python"
indice = 0
while indice < len(s):
    letra = s[indice]
    print(letra)
    indice += 1
La variable indice aumenta de valor a cada vuelta del bucle while y cada vez nos indica un carácter distinto de la cadena s. Finalmente, el bucle termina cuando el valor de indice es igual a su longitud.
Resultado de la consola:
Python

---

## MÓDULO STRING: NÚMEROS, MAYÚSCULAS Y MINÚSCULAS
- **URL:** https://fun.codelearn.es/theory#course_191_m_dulo_string_n_meros_may_sculas_y_min_sculas
- **Guardado:** 2026-12-17 12:36:18 UTC

El Mundo de los Tipos de Datos > La Tierra de las Cadenas > LOS OPERADORES 'IN' Y 'NOT IN'




Los operadores in y not in



El operador IN comprueba si una cadena es una subcadena de otra:




‘subcadena’ in ‘cadena’




El operador NOT IN comprueba si una cadena no es una subcadena de otra:




‘subcadena’ not in ‘cadena’




 



Ejemplos



IN




‘py’ in ‘python’ → Devolverá True




‘pi’ in ‘python’ → Devolverá False




 




NOT IN




‘py’ not in ‘python’ → Devolverá False




‘pi’ not in ‘python’ → Devolverá True

---

## FORMATEAR CADENAS
- **URL:** https://fun.codelearn.es/theory#course_191_formatear_cadenas
- **Guardado:** 2026-12-17 12:36:18 UTC

El Mundo de los Tipos de Datos > La Tierra de las Cadenas > MÓDULO STRING: NÚMEROS, MAYÚSCULAS Y MINÚSCULAS




Todas las letras, números y caracteres que podemos escribir con el teclado de nuestro ordenador están representados con un código estándar llamado ASCII. Este código da un valor numérico a cada uno de estos caracteres. Por ejemplo, la "A" es el código 65 y la "a" es el código 97. En las tablas ASCII, los números van desde el código 48 hasta el 57 (del 0 al 9). Las letras mayúsculas comienzan con el código 65 y llegan hasta el 90 (A-Z) y las letras minúsculas van desde el 97 hasta el 122 (a - z).




Hay una función en Python que nos dice el código ASCII de cada letra: es la función "ord". Por ejemplo:



>>> ord("a")

97

>>> ord("A")

65



A veces es útil disponer de una cadena con todos los dígitos o todas las letras mayúsculas o minúsculas. Estas variables fijas (no las manipulamos) se denominan constantes. Python nos proporciona el módulo string que incluye las siguientes constantes:




- string.digits → conjunto de caracteres que representan los números del 0 al 9.
- string.ascii_lowercase → conjunto de caracteres en minúscula (de la a a la z).
- string.ascii_uppercase → conjunto de caracteres en mayúscula (de la A a la Z).




Para utilizar estas constantes primero debemos importar el módulo string, se hace con la siguiente sentencia: "import string".
Por ejemplo, mostramos todos los caracteres que Python considera números:



>>> import string

>>> print(string.digits)

0123456789



¿Por qué nos sirve tener una lista de todos los números o letras? Pues permite hacer comparaciones para saber si una cadena incluye números, mayúsculas ..




Así como cada carácter les corresponde a un número que podemos descubrir con la función ord, también podemos saber cuál es el carácter asociado a un número mediante la función chr:



>>> print(chr(97))

a

---


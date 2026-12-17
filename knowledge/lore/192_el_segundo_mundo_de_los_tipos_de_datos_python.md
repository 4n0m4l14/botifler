# Lore de la aventura: El Segundo Mundo de los Tipos de Datos (Python) (id=192)

## LISTAS
- **URL:** https://fun.codelearn.es/theory#course_192_listas
- **Guardado:** 2026-12-17 12:36:18 UTC

El Mundo de los Tipos de Datos > La Tierra de las Cadenas > FORMATEAR CADENAS
            
            
              
                
  
  
  
  
  
    
  Existe un método para dar formato a las cadenas, este es el "format". La manera de usarlo es la siguiente: tenemos que definir una cadena con partes fijas y partes variables. Las partes variables se representan así: {0}, {1}, {2} ... Por ejemplo:
cadena = "Me llamo {0}"
Mediante el método format podemos completar la cadena con el valor que queramos. Las partes variables que pondremos en el método "format" se corresponden con los índices que hemos definido entre { }. Es decir, el primer argumento corresponderá a la casilla {0}, el segundo argumento en la casilla {1} y así sucesivamente. Por ejemplo:
>>> cadena = "Me llamo {0}!".format("Babar")
>>> print(cadena)
"Me llamo Babar"
En los argumentos del "format" se pueden poner cadenas, números, variables, operaciones ...
Después del índice, podemos indicar opciones de formato utilizando el carácter: Por ejemplo,si el valor es un número real podemos especificar la cantidad de decimales que se mostrarán por pantalla (con el código .2f indicamos que queremos 2 decimales). Si es un entero, podemos elegir que se muestre el valor en hexadecimal (con el código x). Observa los ejemplos:
>>> cadena = "El número pi es {0:.3f}".format(3.1415926)
>>> print(cadena)
"El número pi es 3.141"

>>> cadena = "El número {0} en hexadecimal es {0:x}". format(123456)
>>> print(cadena)
"El número 123456 en hexadecimal es 1e240"

---

## COMO CREAR LISTAS CON PYTHON
- **URL:** https://fun.codelearn.es/theory#course_192_como_crear_listas_con_python
- **Guardado:** 2026-12-17 12:36:19 UTC

El Segundo Mundo de los Tipos de Datos > La Tierra de las Listas > COMO CREAR LISTAS CON PYTHON




Cómo crear listas en Python



Hay distintas maneras de crear una lista. La más sencilla es incluir los elementos entre corchetes.




[elemento1, elemento2, elemento3]




Los elementos que componen una lista pueden ser de cualquier tipo, pero SIEMPRE deben ir separados por comas.





Ejemplos



Lista de 4 enteros




[10, 20, 30, 40]




Lista de 3 cadenas




["Hola", "Python", "!"]




NOTA -> Cuando usamos una cadena recordemos siempre que tenemos que escribirlas entre comillas.




¡Cuidado! ¡Las listas pueden contener elementos de diferentes tipos!




["Python", True, 2, -3,3]




En este ejemplo tenemos una lista de 4 elementos de tipo distinto: una cadena, un booleano, un entero y un real.

---

## COMO ACCEDER A LOS ELEMENTOS DE UNA LISTA CON PYTHON
- **URL:** https://fun.codelearn.es/theory#course_192_como_acceder_a_los_elementos_de_una_lista_con_python
- **Guardado:** 2026-12-17 12:36:19 UTC

El Segundo Mundo de los Tipos de Datos > La Tierra de las Listas > COMO CREAR LISTAS CON PYTHON
            
            
              
                
  
  
  
  
  
    
  Cómo crear listas en Python
Hay distintas maneras de crear una lista. La más sencilla es incluir los elementos entre corchetes.
[elemento1, elemento2, elemento3]
Los elementos que componen una lista pueden ser de cualquier tipo, pero SIEMPRE deben ir separados por comas.
Ejemplos
Lista de 4 enteros
[10, 20, 30, 40]
Lista de 3 cadenas
["Hola", "Python", "!"] 
NOTA -> Cuando usamos una cadena recordemos siempre que tenemos que escribirlas entre comillas.
¡Cuidado! ¡Las listas pueden contener elementos de diferentes tipos!
["Python", True, 2, -3,3]
En este ejemplo tenemos una lista de 4 elementos de tipo distinto: una cadena, un booleano, un entero y un real.

---

## FUNCIÓN LEN() II
- **URL:** https://fun.codelearn.es/theory#course_192_funci_n_len_ii
- **Guardado:** 2026-12-17 12:36:19 UTC

El Segundo Mundo de los Tipos de Datos > La Tierra de las Listas > COMO ACCEDER A LOS ELEMENTOS DE UNA LISTA CON PYTHON




Cómo acceder a los elementos de una lista en Python



La sintaxis para a los elementos de una lista es la misma que para acceder a los caracteres de una cadena. La expresión dentro de los corchetes especifica el índice. Si un índice tiene valor negativo indica que se está contando hacia atrás desde el final.




lista = [“a”, “b”, “c”]




elemento = lista[índice]





Como en el caso de los caracteres, tened en cuenta que la primera posición del índice no será 1, sino 0.




 



Ejemplos


lista = ["Hola", "Python", "!"]

elemento = lista[0] # El primer elemento de la lista -> "Hola"

print(elemento)



Por pantalla veríamos:



Hola



 




 



lista = ["Hola", "Python", "!"]

elemento = lista[1] # El segundo elemento de la lista -> "Python"

print(elemento)



Por pantalla veríamos:



Python



 




 



lista = ["Hola", "Python", "!"]

elemento = lista[2] # El tercer elemento de la lista -> "!"

print(elemento)



Por pantalla veríamos:



!

---

## OPERACIONES CON LISTAS
- **URL:** https://fun.codelearn.es/theory#course_192_operaciones_con_listas
- **Guardado:** 2026-12-17 12:36:19 UTC

El Segundo Mundo de los Tipos de Datos > La Tierra de las Listas > FUNCIÓN LEN() II




Función len()



La función len(), como ya hemos visto con las cadenas anteriormente, devuelve la longitud de una lista, es decir, el número de elementos que contiene.




lista = [elemento, elemento2, elemento3]




elementos = len(lista)




Devolverá como resultado 3, ya que en la lista hay tres elementos

---

## CAMBIAR ELEMENTOS DE UNA LISTA CON PYTHON
- **URL:** https://fun.codelearn.es/theory#course_192_cambiar_elementos_de_una_lista_con_python
- **Guardado:** 2026-12-17 12:36:19 UTC

El Segundo Mundo de los Tipos de Datos > La Tierra de las Listas > OPERACIONES CON LISTAS




Operaciones con listas


El operador concatenación (+)



Este operador concatena las listas. Sigue el siguiente formato:





lista1 + lista2




Un ejemplo de uso sería:



a = [1, 2, 3]

b = [4, 5, 6]

concatenadas = a + b

print(concatenadas)



El resultado por pantalla sería:



[1, 2, 3, 4, 5, 6]



 



El operador repetición (*)



Este operador repite un determinado número de veces una lista. Sigue el siguiente formato:





[elemento, elemento2] * n_veces




Un ejemplo de uso sería:



l = [1, 2, 3] * 3 # equivale a [1, 2, 3] + [1, 2, 3] + [1, 2, 3]

print(l)



El resultado por pantalla sería:



[1, 2, 3, 1, 2, 3, 1, 2, 3]









El operador de segmentación (:)



Devuelve el fragmento de la lista que va desde la posición n (incluida) hasta la posición m (no incluida). Sigue el siguiente formato:





lista[n:m]




Un ejemplo de uso sería:



lista = ["a", "b", "c", "c", "d", "e"]

print(lista[1:3])



El resultado por pantalla sería:



[‘b’, ’c’]

---

## LIST(RANGE())
- **URL:** https://fun.codelearn.es/theory#course_192_list_range
- **Guardado:** 2026-12-17 12:36:19 UTC

El Segundo Mundo de los Tipos de Datos > La Tierra de las Listas > CAMBIAR ELEMENTOS DE UNA LISTA CON PYTHON




Cambiar elementos de una lista en Python



Al contrario que las cadenas, las lista son mutables, lo que significa que podemos modificar sus elementos.




Para ello utilizaremos el operador corchete ‘[ ]’ a la izquierda de la asignación ‘=’:




lista = [elemento1, elemento2, elemento3]




lista[índice] = nuevo_elemento




 



Ejemplos


lista = ["Hola","Python","!"] # Recuerda que las cadenas deben ir entre comillas

lista[0] = "Adios" 

print(lista)



Mostraría por pantalla:




["Adios", "Python", "!"]



 



lista = [1, 2, 3]

lista[0] = 0

lista[-1] = 4

print(lista)



Mostraría por pantalla:



 [0, 2, 4]

---

## SENTENCIA DEL
- **URL:** https://fun.codelearn.es/theory#course_192_sentencia_del
- **Guardado:** 2026-12-17 12:36:19 UTC

El Segundo Mundo de los Tipos de Datos > La Tierra de las Listas > LIST(RANGE())




list(range())



Las listas que contienen enteros consecutivos son muy habituales. Python contempla una forma simplificada de crearlas: range.





La función range puede ir acompañada de 1, 2 o 3 parámetros. Sin embargo también tiene que ir envuelta de la función list() para convertir el resultado en una lista.




list(range(n)) -> devuelve la lista de números enteros desde 0 hasta n-1.




Por ejemplo:



list(range(5))



La lista resultante contendrá [0, 1, 2, 3, 4]




 




list(range(n, m)) -> devuelve la lista de todos los números desde el primer argumento (n) que le pasamos hasta el último (m), el primero incluido y el segundo no.




Por ejemplo:



list(range(2, 5))



La lista resultante contendrá [2, 3, 4]




 




list(range(n, m, s)) -> genera la lista que va desde el primer parámetro (n) incluido hasta el segundo (m) no incluido creciendo según el tercer parámetro (s).




list(range(1,15,2))



La lista resultante contendrá [1, 3, 5, 7, 9, 11, 13]

---

## CLONAR UNA LISTA CON PYTHON
- **URL:** https://fun.codelearn.es/theory#course_192_clonar_una_lista_con_python
- **Guardado:** 2026-12-17 12:36:19 UTC

El Segundo Mundo de los Tipos de Datos > La Tierra de las Listas > SENTENCIA DEL




Sentencia del



Emplear el operador de segmento para borrar elementos de una lista puede ser rebuscado y, por tanto, propenso a errores.




Python prevé una alternativa más sencilla: la sentencia del.




lista = [elemento1,  elemento2,  elemento3]




del lista[índice]




Se eliminará el elemento correspondiente al índice que le pasemos como argumento.




 



Ejemplos


lista = [1, 2, 3]

del lista[0]

print(lista)



Mostraria por pantalla:



[2, 3]



 



lista = ["Hola","Python","!"]

del lista[1]

print(lista)



Mostraria por pantalla:



 ["Hola","!"]

---

## ITERADOR CON LISTAS
- **URL:** https://fun.codelearn.es/theory#course_192_iterador_con_listas
- **Guardado:** 2026-12-17 12:36:19 UTC

El Segundo Mundo de los Tipos de Datos > La Tierra de las Listas > CLONAR UNA LISTA CON PYTHON
            
            
              
                
  
  
  
  
  
    
  Clonar una lista en Python
Si queremos modificar una lista y, al mismo tiempo, conservar una copia de la lista original, debemos poder duplicar el objeto lista, no sólo copiar una referencia. Este proceso se llama clonado para evitar la ambigüedad de la palabra “copiar”. La forma más sencilla de clonar una lista es con el operador de segmentación:
lista = [elemento1,  elemento2,  elemento3] 
duplicado = lista[:]
Si hiciéramos un print del duplicado veríamos que éste tendría los mismos elementos que la variable lista.
 
Ejemplos
lista = [5, 2, 3]
duplicado = lista [:]
lista[1] = 4 # Cambiamos el número 2 por el 4.
print(lista)
print(duplicado)
El resultado por pantalla seria:
[5, 4, 3][5, 2, 3]

---

## LISTAS ANIDADAS CON PYTHON
- **URL:** https://fun.codelearn.es/theory#course_192_listas_anidadas_con_python
- **Guardado:** 2026-12-17 12:36:19 UTC

El Segundo Mundo de los Tipos de Datos > La Tierra de las Listas > ITERADOR CON LISTAS




Iteradores con listas



Los iteradores for y while también pueden usarse con listas. La sintaxis para estas construcciones es la siguiente (las dos son equivalentes):




Bucle for



for v in lista:




    instrucciones




La variable v, a cada vuelta del for, tomará el valor de un elemento de la lista.




Bucle while



i = 0




while i < len(lista):




    v = lista[i]




    instrucciones




    i += 1




A cada vuelta del bucle while, la variable v, tomará el valor de un elemento de la lista. El valor de la variable i se irá incrementando en cada vuelta y nos indicará la posición (o índice) del elemento. El bucle finalizará cuando la variable i sea igual a la longitud de la lista.

---

## TABLAS DENTRO DE TABLAS (MATRIZ)
- **URL:** https://fun.codelearn.es/theory#course_192_tablas_dentro_de_tablas_matriz
- **Guardado:** 2026-12-17 12:36:19 UTC

El Segundo Mundo de los Tipos de Datos > La Tierra de las Listas > LISTAS ANIDADAS CON PYTHON




Listas anidadas



Una lista anidada es una lista que, a la vez, es un elemento de otra lista. Es decir, en el siguiente ejemplo observamos que uno de los elementos de la listaAnidada es, a su vez, una lista.





listaAnidada = [elemento1, elemento2, [elemento3, elemento4]]




Otro ejemplo lo veríamos en la siguiente lista, en la cual el elemento de índice 3 es una lista anidada:



listaAnidada = ["Python", 20, 5, [10, 20]]



Por tanto, si escribimos



print(listaAnidada[3])



Obtendremos por pantalla



 [10,20]



Si queremos extraer un elemento de una lista anidada lo podemos hacer mediante el uso de índices consecutivos:



listaAnidada[3][1]



Esto devolvería



20



[3] → De la lista madre nos fijamos en el índice 3, es decir, en la lista anidada.




[1] → De la lista anidada cogeremos el índice 1.

---

## MÉTODOS PARA MANIPULAR LISTAS
- **URL:** https://fun.codelearn.es/theory#course_192_m_todos_para_manipular_listas
- **Guardado:** 2026-12-17 12:36:19 UTC

El Segundo Mundo de los Tipos de Datos > La Tierra de las Listas > TABLAS DENTRO DE TABLAS (MATRIZ)




Tablas dentro de tablas (matrices)



Una matriz es una lista de elementos en que cada elemento es una fila de la matriz. Las listas anidadas se usan muy a menudo para representar matrizes.




Por ejemplo, a continuación podemos ver una matriz de 3 x 3 dimensiones representada en Python como:




matriz = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]



Para acceder a un elemento de la matriz (es decir, una fila entera) usaríamos un índice de la manera que ya hemos visto para las listas:



matriz[1]



Lo cual devolvería:



 [4,5,6]



También podemos acceder a un determinado elemento de la matriz usando la indexación doble. Por ejemplo:




matriz[1][1]



Devolvería:



5

---

## DICCIONARIOS
- **URL:** https://fun.codelearn.es/theory#course_192_diccionarios
- **Guardado:** 2026-12-17 12:36:19 UTC

El Segundo Mundo de los Tipos de Datos > La Tierra de las Listas > MÉTODOS PARA MANIPULAR LISTAS




Métodos para manipular listas



 

Método

Definición

Ejemplo

append()

Añade un elemento al final de la lista

lista = [1]




lista.append(2)




-> [1,2]

join()

Toma como argumento una lista de cadenas y se aplica a una cadena separadora. El separador será añadido entre cada elemento de la lista al formar la cadena resultante

palabras = [“Hola”,”Python”]




‘ ‘.join(palabras)




-> “Hola Python”

list()

Dado un parámetro de tipo secuencia, crea una lista con sus elementos

lista(“cadena”)




-> [“c”,”a”,”d”,”e”,”n”,”a”]

str()

Dado un parámetro devuelve una representación de éste en forma de string

str(5) -> devuelve “5”

 




 




split()








 

Parte una cadena en una lista de palabras. La opción predeterminada es considerar cualquier número de espacios en blanco como el separador de las palabras.






El parámetro delimiter es opcional del método permite especificar qué caracteres hay que usar como separador de palabras

cadena = “Hola, Python”




cadena.split()




-> [“Hola,”,”Python”]






cadena.split(“, “)




-> [“Hola”,”Python”]

---

## COMO CREAR DICCIONARIOS
- **URL:** https://fun.codelearn.es/theory#course_192_como_crear_diccionarios
- **Guardado:** 2026-12-17 12:36:19 UTC

El Segundo Mundo de los Tipos de Datos > La Tierra de los Diccionarios > DICCIONARIOS




Diccionarios



Todos los tipos de datos compuestos que hemos estudiado en detalle hasta ahora se agrupan bajo el paraguas de lo que llamamos secuencias.




Los diccionarios son un tipo de datos compuestos diferente. Asocian claves, que pueden ser de cualquier tipo inmutable (booleanos, enteros, cadenas), con valores, que pueden ser de cualquier tipo (enteros, cadenas, booleanos, tuplas, diccionarios, etc…).

---

## CONTENIDO DE LOS DICCIONARIOS
- **URL:** https://fun.codelearn.es/theory#course_192_contenido_de_los_diccionarios
- **Guardado:** 2026-12-17 12:36:19 UTC

El Segundo Mundo de los Tipos de Datos > La Tierra de los Diccionarios > COMO CREAR DICCIONARIOS




Cómo crear un diccionario



Una forma de crear un diccionario es empezar con el diccionario vacío y añadirle pares clave-valor. Los pares clave-valor del diccionario se separan por comas. Cada par contiene una clave y un valor, separados por dos puntos. El diccionario vacío se denota con {}:



diccionario = {}

diccionario["one"] = "one"

diccionario["two"] = "dos"



La primera asignación crea un diccionario llamado diccionario. El resto de asignaciones añaden pares clave-valor al diccionario.




Si cuando creamos un diccionario ya sabemos las parejas clave-valor que pondremos, podemos crear el diccionario ya lleno. Separaremos la clave del valor con dos puntos “:” y las parejas con coma “,”




Por ejemplo:



>>> eng2cast = {"one" : "uno", "two" : "dos"}

---

## MODIFICAR DICCIONARIOS
- **URL:** https://fun.codelearn.es/theory#course_192_modificar_diccionarios
- **Guardado:** 2026-12-17 12:36:19 UTC

El Segundo Mundo de los Tipos de Datos > La Tierra de los Diccionarios > CONTENIDO DE LOS DICCIONARIOS
            
            
              
                
  
  
  
  
  
    
  Ver el contenido de un diccionario
Podemos ver el contenido actual del diccionario de la forma habitual: con la instrucción print. Si hacemos un print de un diccionario veremos lo siguiente:
>>> eng2cast = {"one": "uno", "two": "dos"}
>>> print(eng2cast)
{"one": "uno", "two": "dos"}
En un diccionario los pares clave-valor no se guarda en ningún orden específico. Es decir, primero nos puede aparecer el par “two” : “dos”, o el par “one” : “uno”.
Acceder a una posición del diccionario
Para acceder a una posición concreta de un diccionario utilizaremos su clave. No podemos utilizar ningún índice para acceder a los valores ya que los diccionarios no están ordenados. En este ejemplo accedemos al valor que corresponde a la clave “one” y lo mostramos por pantalla:
>>> dic = {"one": 1, "two": 2}
>>> print(dic["one"])
1

---

## BORRAR UN PAR CLAVE-VALOR
- **URL:** https://fun.codelearn.es/theory#course_192_borrar_un_par_clave_valor
- **Guardado:** 2026-12-17 12:36:19 UTC

El Segundo Mundo de los Tipos de Datos > La Tierra de los Diccionarios > MODIFICAR DICCIONARIOS




Cambiar el contenido de un diccionario



Los diccionarios son mutables, es decir, podemos modificar su contenido. Accederemos a la posición que queramos modificar tal y como acabamos de aprender recientemente para hacer una nueva asignación al valor correspondiente.



>>> dic = {"two": 2, "one": 1}

>>> print(dic)

{"two": 2, "one": 1}

>>> dic["one"] = "uno"

>>> dic["two"] = "dos"

>>> print(dic)

{"two": "dos", "one": "uno"}



En este caso vemos como hemos creado un nuevo diccionario y hemos modificado los valores asociados a las dos claves.

---

## MÉTODOS DE LOS DICCIONARIOS
- **URL:** https://fun.codelearn.es/theory#course_192_m_todos_de_los_diccionarios
- **Guardado:** 2026-12-17 12:36:19 UTC

El Segundo Mundo de los Tipos de Datos > La Tierra de los Diccionarios > BORRAR UN PAR CLAVE-VALOR




Borrar un par clave-valor



Si queremos eliminar un par clave-valor de un diccionario, podemos utilizar la sentencia “del” con la clave correspondiente.




Por ejemplo:



>>> dic = {"two": 2, "one": 1}

>>> del dic["one"]

{"two": 2}

---

## MÉTODO GET ()
- **URL:** https://fun.codelearn.es/theory#course_192_m_todo_get
- **Guardado:** 2026-12-17 12:36:20 UTC

El Segundo Mundo de los Tipos de Datos > La Tierra de los Diccionarios > MÉTODOS DE LOS DICCIONARIOS




Otros métodos y funciones de los diccionarios



len() → Cantidad de pares clave-valor del diccionario.





list(keys()) → Lista con todas las claves del diccionario.





list(values()) → Lista con todos los valores del diccionario.





 




Ejemplos:



dic = {"one": 1, "two": 2}

>>> len(dic) 

2

>>> list(dic.keys())

["one", "two"]

>>> list(dic.values())

[1, 2]




list(items()) → Lista de tuplas con los pares del diccionario.




KEY in DICT → Devuelve True si la clave existe en el diccionario o False si no existe.





Ejemplos:



dic = {"one": 1, "two": 2}

>>> list(dic.items())

[("two", 2), ("one", 1)]

>>> "one" in dic

True

>>> "five" in dic

False

---


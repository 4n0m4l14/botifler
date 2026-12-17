# Lore de la aventura: El Reto Final (Algoritmia) (id=22)

## Gestión de Archivos en Python
- **URL:** https://fun.codelearn.es/theory#course_22_gesti_n_de_archivos_en_python
- **Guardado:** 2026-12-17 12:36:39 UTC

Un aterrizaje de emergencia > Separándose de la nave principal > Estructura del Programa
            
            
              
                
  
  
  
  
  
    
  En el capítulo anterior ya hemos visto algunos ejemplos simples de programas en C#. Ahora profundizaremos un poco más en cómo se organiza el código dentro de un archivo C# y qué partes lo forman.
Un programa básico de C# suele seguir una estructura similar a esta:
using System;

namespace MyFirstProgram {
    class Program {
        static void Main(string[] args) {
            Console.WriteLine("Hello!");
        }
    }
}

Partes principales del programa

using System; Esta línea indica que queremos utilizar el espacio de nombres System. Gracias a ello podemos escribir Console.WriteLine en lugar de System.Console.WriteLine. Más adelante veremos otros espacios de nombres (como System.Collections, System.IO, etc.).
namespace MyFirstProgram { ... } Un namespace (espacio de nombres) sirve para agrupar código relacionado. En programas pequeños podemos ignorar muchos detalles, pero es importante saber que:

Un namespace contiene una o más clases.
En proyectos grandes (y también en Unity) es habitual organizar el código en namespaces.


class Program { ... } Todas las instrucciones que escribimos deben estar dentro de una clase. En una aplicación de consola simple solemos tener una clase llamada Program, pero el nombre podría ser otro (por ejemplo, Game, Calculator, etc.).  Dentro de la clase definiremos:

métodos (acciones que el programa puede realizar),
variables (valores que el programa almacena).


static void Main(string[] args) Este es el punto de entrada del programa. Cuando ejecutamos nuestro programa en C#, el primer código que se ejecuta es el que hay dentro del método Main.

static: indica que este método puede ejecutarse sin crear un objeto de la clase.
void: significa que el método no devuelve ningún valor.
string[] args: es un parámetro que permite recibir argumentos desde la línea de comandos. En nuestros ejercicios normalmente no lo utilizaremos, pero forma parte de la firma estándar de Main.


Console.WriteLine("Hello!"); Es una llamada a un método llamado WriteLine de la clase Console (que se encuentra dentro del namespace System). Sirve para mostrar texto por pantalla.

Añadiendo más código al programa
A medida que el programa crece, podemos añadir más variables y métodos dentro de la clase Program. Por ejemplo, podemos separar partes del código en métodos más pequeños para organizar mejor el programa:
using System;

namespace MyFirstProgram {
    class Program {

        static void Main(string[] args) {
            GreetUser();
        }

        static void GreetUser() {
            Console.WriteLine("¿Cómo te llamas?");
            string name = Console.ReadLine();

            Console.WriteLine("¡Hola, " + name + "!");
        }
    }
}

En este ejemplo:

Main ya no contiene todo el código, sino que llama a otro método: GreetUser().
GreetUser es un método static que:

pide el nombre al usuario,
lee lo que escribe con Console.ReadLine(),
muestra un mensaje personalizado.



Resumen

Un programa de consola en C# siempre empieza en el método Main.
El código se organiza dentro de clases, y las clases pueden agruparse en namespaces.
Podemos definir más de un método dentro de una clase y llamarlos desde Main o desde otros métodos.
Esta forma de organizar el código (namespaces, clases, métodos) es la misma que encontraremos al programar en C# en otros entornos, como Unity.

---

## Módulo Random en Python
- **URL:** https://fun.codelearn.es/theory#course_22_m_dulo_random_en_python
- **Guardado:** 2026-12-17 12:36:39 UTC

El Reto Final > Hacia las profundidades... > Gestión de Archivos en Python




<!-- CASTELLANO -->


Archivos



Python permite guardar y recuperar información usando archivos. En esta ficha nos centraremos en archivos de texto (como .txt), que son los más habituales cuando empezamos.




La función principal es open(), que abre un archivo y devuelve un objeto “archivo” con métodos como write(), writelines(), read(), readline() y readlines().




Idea clave: cuando escribes en un archivo de texto, lo que guardas debe ser texto (strings). Si tienes números u otros tipos de datos, debes convertirlos a texto (por ejemplo, con str(...)).




Lo más recomendable es abrir archivos con with, porque así el archivo se cierra automáticamente incluso si ocurre algún error.




 



Abrir un archivo con with open(...)



La sintaxis general es:



# English documentation:

# with open(filename, mode, encoding) as f:

#     ... use f ...





with open("notes.txt", "w", encoding="utf-8") as f:

    f.write("Hola!\n")

    f.write("Esta es una línea nueva.\n")




Nota: la opción encoding="utf-8" es muy recomendable para escribir y leer acentos y caracteres especiales correctamente.




 



Recordatorio importante: en un archivo de texto, escribes strings



Si quieres escribir un número, primero debes convertirlo a texto:



n = 42





with open("numbers.txt", "w", encoding="utf-8") as f:

    f.write(str(n) + "\n")         # Convertimos el número a texto

    f.write("El doble es " + str(n*2) + "\n")




 



Escribir datos: write() y writelines()




write(text): escribe una cadena (string). No añade salto de línea automáticamente: si quieres líneas separadas, debes añadir \n.


writelines(list_of_strings): escribe una lista de cadenas. Igualmente, cada cadena debería incluir \n si quieres saltos de línea.




lines = ["Primera línea\n", "Segunda línea\n", "Tercera línea\n"]





with open("lista.txt", "w", encoding="utf-8") as f:

    f.write("Inicio\n")

    f.writelines(lines)




 



Leer datos: read(), readline() y readlines()



Cuando lees un archivo de texto, el resultado también es texto (strings):





read(): lee todo el contenido (o un número de caracteres si le pasas un número).


readline(): lee solo una línea (hasta el \n).


readlines(): lee todas las líneas y devuelve una lista de strings (una por línea).





Ejemplo con las tres:



# Preparamos un archivo de prueba

with open("demo.txt", "w", encoding="utf-8") as f:

    f.write("Línea 1\n")

    f.write("Línea 2\n")

    f.write("Línea 3\n")





# 1) read(): todo el archivo en un solo string

with open("demo.txt", "r", encoding="utf-8") as f:

    whole = f.read()

print("READ():")

print(whole)





# 2) readline(): una línea

with open("demo.txt", "r", encoding="utf-8") as f:

    first = f.readline()

print("READLINE():")

print(first)





# 3) readlines(): lista de líneas

with open("demo.txt", "r", encoding="utf-8") as f:

    all_lines = f.readlines()

print("READLINES():")

print(all_lines)




 



Leer línea a línea (muy recomendado)



Para archivos grandes, lo más eficiente es iterar directamente sobre el archivo:



with open("demo.txt", "r", encoding="utf-8") as f:

    for line in f:

        print("LINE:", line.strip())  # strip() elimina el \n final y espacios



 



Modos más habituales




"r": leer (el archivo debe existir)


"w": escribir (sobrescribe; si no existe, lo crea)


"a": añadir al final (si no existe, lo crea)





 



Errores típicos (opcional, pero útil)



Si el archivo no existe y lo abres en modo "r", Python lanza un error como FileNotFoundError. Es habitual gestionarlo con try/except (lo verás en la ficha de errores).

---

## Métodos útiles de cadenas
- **URL:** https://fun.codelearn.es/theory#course_22_m_todos_tiles_de_cadenas
- **Guardado:** 2026-12-17 12:36:39 UTC

El Reto Final > Hacia las profundidades... > Módulo Random en Python
            
            
              
                
  
  
  
  
  
    
  Módulo Random (Números Pseudoaleatorios)
El módulo random permite generar números pseudoaleatorios (es decir, números que “parecen” aleatorios). También permite elegir elementos al azar de una lista, mezclar listas y realizar muestras.
 
Importar el módulo
# Import the module
import random
 
Funciones más habituales

random.random(): devuelve un número decimal entre 0.0 y 1.0
random.randint(a, b): devuelve un entero entre a y b (incluyéndolos)
random.choice(seq): devuelve un elemento aleatorio de una secuencia (lista, tuple, string...)
random.shuffle(list): mezcla una lista “in place” (la modifica)
random.sample(population, k): devuelve una lista de k elementos sin repetir
random.seed(x): fija una “semilla” para que los resultados sean repetibles

 
Ejemplos
import random

# Roll a die (1..6)
dado = random.randint(1, 6)
print("Dado:", dado)

# Choose a random student
students = ["Aina", "Pol", "Nora", "Hugo"]
print("Elegido:", random.choice(studentes))

# Shuffle a list
cardos = ["A", "K", "Q", "J"]
random.shuffle(cards)
print("Mezcladas:", cards)
 
Repetibilidad con seed()
Si usas la misma semilla, obtendrás la misma secuencia de resultados (muy útil para realizar pruebas y ejercicios).
import random

random.seed(42)
print(random.randint(1, 10))
print(random.randint(1, 10))

random.seed(42)
print(random.randint(1, 10))
print(random.randint(1, 10))

---

## Lectura de datos de teclado en Python
- **URL:** https://fun.codelearn.es/theory#course_22_lectura_de_datos_de_teclado_en_python
- **Guardado:** 2026-12-17 12:36:39 UTC

El Reto Final > Hacia las profundidades... > Métodos útiles de cadenas




Métodos útiles de cadenas para validar y normalizar



En Python, los textos son strings (str). Los strings son inmutables: esto significa que los métodos como upper() o strip() no cambian el string original, sino que devuelven una copia modificada.




 



Normalizar texto (limpiar y unificar formato)




strip(): quita espacios (u otros caracteres) del principio y del final


lower() / upper(): pone el texto en minúsculas / mayúsculas




raw = " Hola mundo "

clean = raw.strip()

print(clean) # "Hola mundo"

print(clean.upper()) # "HOLA MUNDO"

print(clean.lower()) # "hola mundo"



 



Validar texto (comprobar si “tiene el formato”)




isalpha(): True si todos los caracteres son letras (y no está vacío)


isdigito(): True si todos los caracteres son dígitos (y no está vacío)




print("Hola".isalpha()) # True

print("Hola123".isalpha())# False





print("123".isdigit()) # True

print("-123".isdigit()) # False (¡nota importante!)

print("12.3".isdigit()) # False




 



Separar información con split()



split() convierte un texto en una lista de partes, separando por el delimitador que indiques (por ejemplo, coma o espacio).



line = "manzana,pera,plátano"

partes = line.split(",")

print(parts) # ['manzana', 'pera', 'plátano']



 



Contar apariciones con count() (opcional)


texto = "spam, spam, spam"

print(text.count("spam")) # 3

---

## Gestión de errores en Python
- **URL:** https://fun.codelearn.es/theory#course_22_gesti_n_de_errores_en_python
- **Guardado:** 2026-12-17 12:36:39 UTC

El Reto Final > Hacia las profundidades... > Lectura de datos de teclado en Python




Captura de datos de teclado



La función input() lee lo que escribe el usuario en el teclado y lo devuelve como string (texto). Si queremos realizar cálculos, normalmente deberemos convertir este texto a otros formatos (por ejemplo, a número entero utilizando el conversor de tipo int(...)).




 



Ejemplo básico


# input() always returns a string

age_text = input("Edad: ")

age = int(age_text) # Convert to int

print("Dentro de 1 año tendrás:", age + 1)



 



Alternativa “sin try/except”: validar antes con isdigito()



Si todavía no conoce la gestión de erores con  try/except, una opción es comprobar antes si el texto es un número.



texto = input("Introduce un entero (0 o más): ").strip()





if text.isdigit():

    n = int(texto)

    print("¡Correcto! n =", n)

else:

    print("Error: esto no es un entero positivo.")




Nota importante: isdigito() NO acepta signos (-) ni decimales. Si quieres permitir enteros negativos, una solución simple es:



texto = input("Introduce un entero (puede ser negativo): ").strip()





is_negative_int = (text.startswith("-") and text[1:].isdigit()) or text.isdigit()





if is_negative_int:

    n = int(texto)

    print("¡Correcto! n =", n)

else:

    print("Error: no es un entero válido.")

---

## Importar funciones en Python
- **URL:** https://fun.codelearn.es/theory#course_22_importar_funciones_en_python
- **Guardado:** 2026-12-17 12:36:39 UTC

El Reto Final > Hacia las profundidades... > Gestión de errores en Python




Gestión de errores en Python



Cuando un programa recibe datos del usuario (o lee archivos), pueden aparecer errores. Si no los gestionas, el programa puede “petar” (es decir, fallar durante su ejecución). La gestión de errores con try/except permite controlar estas situaciones.




 



Estructura básica


try:

    # Code that might fail

    pass

except ExceptionType:

    # What to do if it fails

    pass



 



Ejemplo: el usuario escribe “hola” en lugar de un número


while True:

    texto = input("Introduce un entero: ").strip()

    try:

        n = int(texto)

        print("Perfecto! n =", n)

        break

    except ValueError:

        print("Error: tienes que escribir un entero (por ejemplo: 12 o -3).")



 



Ejemplo: archivo que no existe


filename = input("Nombre del archivo: ").strip()





try:

    with open(filename, "r", encoding="utf-8") as f:

        print(f.read())

except FileNotFoundError:

    print("Error: este archivo no existe.")

---

## Más sobre importaciones
- **URL:** https://fun.codelearn.es/theory#course_22_m_s_sobre_importaciones
- **Guardado:** 2026-12-17 12:36:39 UTC

El Reto Final > Hacia las profundidades... > Importar funciones en Python




Importar funciones de otro archivo del mismo directorio



Un módulo en Python es un archivo .py. Si tienes dos archivos en el mismo directorio, puedes importar uno desde el otro para reutilizar funciones y mantener el proyecto ordenado.




 



Ejemplo con dos archivos



Archivo 1: utils.py



def double(x):

    """Returns x multiplied by 2.





    >>> double(3)

    6

    """

    return x * 2




Archivo 2: main.py



import utils





print(utils.double(5))




 



Nota



El nombre del módulo es el nombre del archivo (sin .py). Por eso escribimos import utils si el archivo se llama utils.py.

---

## Programa principal en Python
- **URL:** https://fun.codelearn.es/theory#course_22_programa_principal_en_python
- **Guardado:** 2026-12-17 12:36:39 UTC

El Reto Final > Hacia las profundidades... > Más sobre importaciones




Más sobre importaciones



Hay dos formas muy habituales de importar:





import module: importas el módulo y lo usas con module.nombre


from module import nombre: importas un elemento concreto y lo usas directamente como nombre





 



Ejemplo


# Option A: import the module

import random

print(random.randint(1, 6))





# Option B: import only what you need

from random import randint

print(randint(1, 6))





# Option C: import with alias

from random import randint as tirada

print(tirada(1, 6))




 



¿Cuál es “mejor”?




import module es más claro porque sabes de dónde sale cada cosa (ej.: random.randint).


from module import ... es más corto, pero puedes crear confusiones si importas nombres que coinciden con tus variables.

---

## TDD y pruebas automáticas
- **URL:** https://fun.codelearn.es/theory#course_22_tdd_y_pruebas_autom_ticas
- **Guardado:** 2026-12-17 12:36:39 UTC

El Reto Final > Hacia las profundidades... > Programa principal en Python
            
            
              
                
  
  
  
  
  
    
  Programa principal en Python
Dentro de cualquier módulo, Python define la variable especial __name__. Normalmente:

Si ejecutas el archivo directamente, __name__ vale "__main__".
Si lo importas desde otro archivo, __name__ vale el nombre del módulo.

Esto sirve para poner código “de prueba” o “de demostración” que sólo se ejecute cuando el archivo se ejecuta directamente.
 
Ejemplo
Archivo: greetings.py
def greet(name):
    """Return a greeting.

    >>> greet("Jordi")
    'Hello, Jordi!'
    """
    return "Hello, " + name + "!"

# This block runs only when executing this file directly.
if __name__ == "__main__":
    user = input("Name: ").strip()
    print(greet(user))
Uso:

Si ejecutas python greetings.py, te pide el nombre y muestra el mensaje.
Si haces import greetings desde otro archivo, no se ejecuta la parte de input().

---

## El tres en raya
- **URL:** https://fun.codelearn.es/theory#course_22_el_tres_en_raya
- **Guardado:** 2026-12-17 12:36:39 UTC

El Reto Final > Hacia las profundidades... > TDD y pruebas automáticas




<!-- ESPAÑOL -->


Test Driven Development (TDD) y pruebas automáticas



Cuando programamos, no basta con “que funcione una vez”: queremos estar seguros de que el código hace lo que debe siempre, también cuando cambiamos cosas, cuando aparecen casos extraños o cuando otra persona reutiliza nuestras funciones.




Por eso existen los tests (también llamados pruebas automáticas): pequeños programas que ejecutan nuestro código con entradas controladas y comprueban si el resultado es el esperado.




 



¿Qué es un test y para qué sirve?




Un test es una comprobación automática del comportamiento de nuestro programa.


Normalmente sigue el patrón Arrange → Act → Assert:



Arrange: se preparan los datos de entrada.


Act: se ejecuta la función o el fragmento de código.


Assert: se verifica que el resultado coincide con lo esperado.






Los tests ayudan a:



Detectar errores pronto (antes de que lleguen al usuario).


Evitar regresiones: que un cambio rompa una funcionalidad que antes funcionaba.


Documentar el comportamiento del código (qué se espera que haga).


Dar confianza para refactorizar (mejorar el código sin miedo).









 



¿Qué es TDD?



TDD (Test Driven Development) es una forma de programar “guiada por tests”. La idea es construir el código a partir de las pruebas:





Escribimos primero un test que describa qué debería hacer el código (al principio, el test falla porque aún no hay código).


Escribimos el mínimo código para que el test pase.


Refactorizamos: limpiamos y mejoramos el código sin cambiar el comportamiento (y los tests nos protegen).





A veces se resume como: Red → Green → Refactor (rojo: falla, verde: pasa, refactor: mejoro).




 



¿Qué es un “framework” de tests?



Un framework es un conjunto de herramientas y reglas que nos facilitan realizar una tarea de manera estándar. En el caso de los tests, un framework nos ayuda a:





Ejecutar muchos tests de una sola vez.


Mostrar informes claros (qué falla, dónde y por qué).


Agrupar tests por funcionalidades.


Preparar datos antes de cada test y limpiar después (setup/teardown).





En Python, los dos enfoques más típicos dentro de la librería estándar son doctest y unittest. Y como alternativa “mínima”, también se pueden hacer pruebas con assert.




 



Opción 1: doctest (ideal si ya usamos ejemplos con >>>)



doctest nos permite escribir ejemplos dentro del docstring de una función y hacer que Python los ejecute como si fueran una sesión interactiva.



def add(a, b):

    """Return the sum of a and b.





    >>> add(2, 3)

    5

    >>> add(-1, 1)

    0

    """

    return a + b





if __name__ == "__main__":

    import doctest

    doctest.testmod()




¿Cuándo conviene?





Cuando queremos que los ejemplos sirvan también como documentación.


Cuando los casos son simples y pequeños.





Limitación típica: no es tan flexible para crear muchos tests estructurados o configuraciones complejas.




 



Opción 2: unittest (framework estándar)



unittest es un framework formal: defines clases de tests y métodos que comprueban resultados con asserts como assertEqual.



import unittest





def add(a, b):

    return a + b





class TestAdd(unittest.TestCase):

    def test_positive(self):

        self.assertEqual(add(2, 3), 5)





    def test_negative(self):

        self.assertEqual(add(-1, 1), 0)





if __name__ == "__main__":

    unittest.main()




¿Cuándo conviene?





Cuando el proyecto crece y queremos una estructura clara.


Cuando necesitamos muchos casos y agrupaciones.


Cuando queremos informes más completos y una forma “profesional” de organizar pruebas.





 



Opción 3: “sin framework” con assert (muy ligero)



Podemos hacer un archivo de pruebas manual con asserts. Es una opción muy útil para empezar porque es simple e inmediata.



from add_module import add  # Example: your function in another file/module





def run_tests():

    assert add(2, 3) == 5

    assert add(-1, 1) == 0





if __name__ == "__main__":

    run_tests()

    print("All tests passed!")




Ventajas:





Es muy fácil de entender e implementar.


No requiere aprender la estructura de un framework.





Inconvenientes:





Cuando tenemos muchos tests, gestionarlos “a mano” se vuelve incómodo.


No tenemos informes tan detallados ni organización automática.





 



Buenas prácticas




Probar casos normales y también casos límite (0, negativos, valores grandes, strings vacíos...).


Hacer tests pequeños y claros: si un test falla, debemos saber rápidamente qué ha fallado.


Si arreglamos un bug, primero escribimos un test que lo reproduzca y después lo arreglamos.


Evitar que un test dependa de otro (cada test debe ser independiente).

---

## El módulo Random
- **URL:** https://fun.codelearn.es/theory#course_22_el_m_dulo_random
- **Guardado:** 2026-12-17 12:36:39 UTC

El Reto Final > El Tres en Raya > El tres en raya
            
            
              
                
  
  
  
  
  
    
  El objeto del presente proyecto es diseñar e implementar una versión del tres en raya que podamos usar en nuestros ordenadores.
Concretamente, nuestro programa debe permitir lo siguiente:
- Mostrar un menú de opciones con la posibilidad de jugar una nueva partida de tres en raya.
- Mostrar un menú de opciones con la posibilidad de consultar el histórico de resultados de la presente sesión de juegos (número de partidas ganadas, partidas empatadas, partidas perdidas).
Así, una ejecución de prueba de nuestro programa podría ser:
 
$ python ticktacktoe.py 

Welcome to the game of Tick Tack Toe

Menu 

1. Play game 
2. History of games
3. Exit

Choose option: 1

Choose between X or O? X
The first player is: Computer

Turn number 1
============
   |   |  
   |   |  
   |   |   
-----------
   |   |   
   |   |   
   |   |   
-----------
   |   |   
   |   |   
   |   |   
============
Computer occupies position 0 
Turn number 2 
============
   |   |
   |   |   
   |   |   
-----------
   |   |   
   |   |   
   |   |   
-----------
   |   |   
 O |   |   
   |   |   
============
Choose position to play (0-8): 1
Player occupies position 1
Turn number 3
============
   |   |   
   |   |    
   |   |   
-----------
   |   |   
   |   |   
   |   |   
-----------
   |   |   
 O | X |   
   |   |   
============
Computer occupies position 3
Turn number 4
============
   |   |   
   |   |   
   |   |   
-----------
   |   |   
 O |   |   
   |   |   
-----------
   |   |   
 O | X |   
   |   |   
============
Choose position to play (0-8): 4
Player occupies position 4
Turn number 5
============
   |   |   
   |   |   
   |   |   
-----------
   |   |   
 O | X |   
   |   |   
-----------
   |   |   
 O | X |   
   |   |   
============
Computer occupies position 8
Turn number 6
============
   |   |   
   |   | O
   |   |   
-----------
   |   |   
 O | X |   
   |   |   
-----------
   |   |   
 O | X |   
   |   |   
============
Choose position to play (0-8):: 7
Player occupies position 7
Turn number 6
============
   |   |   
   | X | O
   |   |   
-----------
   |   |   
 O | X |   
   |   |   
-----------
   |   |   
 O | X |   
   |   |   
============
Congratulations! Player has won the game

Menu
1. Play game
2. History of games 
3. Exit

Choose option: 2

Statistics

- Number of games played: 1
- Number of games won: 1
- Number of games lost: 0
- Number of tied games: 0

Menu
1. Play game 
2. History of games 
3. Exit

Choose option: 3

Thank you for playing.

---

## Tareas del Proyecto
- **URL:** https://fun.codelearn.es/theory#course_22_tareas_del_proyecto
- **Guardado:** 2026-12-17 12:36:39 UTC

El Reto Final > El Tres en Raya > El módulo Random




Para llevar a cabo el proyecto necesitaremos conocer el módulo random (https://docs.python.org/3/library/random.html) de Python, el cual nos permite, entre otras cosas, generar números pseudoaleatorios.




El módulo random proporciona diversas funciones que permiten generar valores aleatorios, muy útiles para crear juegos, contraseñas, simulaciones o ejercicios dinámicos.




Una de las funciones más básicas es random.random(), que devuelve un número en coma flotante dentro del rango [0, 1), es decir, incluye el 0.0 pero nunca llega a 1.0.



>> import random

>>> random.random()

0.3748291





Otras funciones muy utilizadas del módulo random son:





random.randrange(a, b): devuelve un número entero aleatorio dentro del rango [a, b), es decir, incluye a pero no incluye b.


random.randint(a, b): devuelve un número entero aleatorio dentro del rango [a, b], incluyendo tanto a como b.





Ejemplos:



>> random.randrange(1, 10)

7

>>> random.randint(1, 10)

10





Además, el módulo random incluye otras funciones muy prácticas:





random.choice(seq): devuelve un elemento aleatorio de una secuencia (lista, cadena, etc.).


random.shuffle(lista): mezcla aleatoriamente los elementos de una lista.


random.sample(seq, k): devuelve una lista con k elementos aleatorios diferentes extraídos de la secuencia.





Ejemplos de uso:



>> random.choice("ABCDE")

'C'

>>> random.choice(["Hello", "Bye"])

'Hello'

>>> l = [1, 2, 3, 4, 5]

>>> random.shuffle(l)

>>> l

[3, 1, 5, 2, 4]

>>> random.sample(range(1, 50), 5)

[12, 7, 34, 2, 19]





Por último, es importante saber que el comportamiento del módulo random puede controlarse mediante la función random.seed(x). Esta función establece una semilla inicial y permite que la secuencia de números aleatorios sea repetible, lo cual resulta muy útil para pruebas y depuración de programas.



>> random.seed(1)

>>> random.randint(1, 10)

3

>>> random.randint(1, 10)

10





Si volvéis a ejecutar el programa con la misma semilla, obtendréis exactamente los mismos valores.




Para terminar, podéis consultar toda la información detallada del módulo random utilizando la ayuda integrada de Python:



>> import random

>>> help(random)

---

## Las Reglas del Juego
- **URL:** https://fun.codelearn.es/theory#course_22_las_reglas_del_juego
- **Guardado:** 2026-12-17 12:36:39 UTC

El Reto Final > El Tres en Raya > Tareas del Proyecto
            
            
              
                
  
  
  
  
  
    
  Para facilitar las tareas de desarrollo, dividiremos nuestro proyecto en dos archivos separados:
• functions.py: este archivo contiene todas las funciones necesarias para poder llevar a cabo el proyecto planteado, con su documentación complementaria.
• ticktacktoe.py: este archivo contiene el programa principal que, usando las funciones del archivo funciones.py, resuelve el problema planteado por el enunciado del proyecto.
A medida que va a resolver los ejercicios, vaya confeccionando el archivo funcions.py y el archivo tresenratlla.py. Es decir, vaya almacenando en su ordenador personal (o espacio en la nube) una copia de todas las tareas que irá confeccionando pues, quizás se encuentre que en algún ejercicio, debe hacer uso de alguna tarea anterior ;)
A continuación se detallan las tareas que permitirán implementar las funciones necesarias para dar solución a los requerimientos detallados en el apartado de objetivos del proyecto.
Para simular el juego del tres en raya, necesitamos representar el mostrador en nuestro programa mediante alguno de los tipos de datos (o combinación de ellos) que conocemos. Concretamente, usaremos una lista de 9 posiciones en las que en cada posición habrá una cadena.
Esta cadena podrá ser un espacio en blanco (si la casilla no está ocupada) o el carácter que identifica al jugador que ha ocupado la casilla ('X' o 'O').

---

## Funcionamiento del juego
- **URL:** https://fun.codelearn.es/theory#course_22_funcionamiento_del_juego
- **Guardado:** 2026-12-17 12:36:39 UTC

El Reto Final > La Ruleta > Funcionamiento del juego




El jugador A introduce el panel oculto, este estará bien formateado siguiendo las normas anteriores. El jugador B y C, en este orden, disponen de una cantidad máxima de oportunidades para resolver el panel, concretamente tantas oportunidades como consonantes tiene el abecedario. En cada turno, el jugador puede resolver el panel o bien elegir una consonante del abecedario. Si la letra elegida para un jugador no existe en el panel o ya había sido seleccionada previamente, el turno pasará al otro jugador. Los jugadores sólo podrán seleccionar consonantes y no existe la posibilidad de elegir vocales o caracteres que no pertenecen al abecedario. Si el jugador selecciona la opción de resolver el panel y falla en el intento, pierde el turno.




El juego se acabará cuando el panel haya sido averiguado o bien después de que todas las consonantes se hayan seleccionado y el panel no resuelto.




Antes de cada turno, al azar, se elegirá un número del 0 al 5 (ambos inclusive). Este valor será el que se dará por cada repetición de la letra seleccionada que se encuentre dentro del panel actual. Si el número que sale es un cero, el jugador pierde el turno y todos los puntos acumulados del panel actual.




Por ejemplo, en un turno donde la jugada vale 4, si el jugador A elige la letra "B" y ésta se encuentra en 5 posiciones diferentes, entonces la suma total de la jugada será 20




Cuando ha terminado la ejecución del programa, se mostrará por pantalla el resumen de puntos de cada jugador y quién es el ganador del concurso. Puede darse el caso de que el concursante que resuelve el panel no sea el ganador final ya que dispone de menos puntuación.

---

## Ejemplo de ejecución
- **URL:** https://fun.codelearn.es/theory#course_22_ejemplo_de_ejecuci_n
- **Guardado:** 2026-12-17 12:36:39 UTC

El Reto Final > La Ruleta > Funcionamiento del juego
            
            
              
                
  
  
  
  
  
    
  El jugador A introduce el panel oculto, este estará bien formateado siguiendo las normas anteriores. El jugador B y C, en este orden, disponen de una cantidad máxima de oportunidades para resolver el panel, concretamente tantas oportunidades como consonantes tiene el abecedario. En cada turno, el jugador puede resolver el panel o bien elegir una consonante del abecedario. Si la letra elegida para un jugador no existe en el panel o ya había sido seleccionada previamente, el turno pasará al otro jugador. Los jugadores sólo podrán seleccionar consonantes y no existe la posibilidad de elegir vocales o caracteres que no pertenecen al abecedario. Si el jugador selecciona la opción de resolver el panel y falla en el intento, pierde el turno.
El juego se acabará cuando el panel haya sido averiguado o bien después de que todas las consonantes se hayan seleccionado y el panel no resuelto.
Antes de cada turno, al azar, se elegirá un número del 0 al 5 (ambos inclusive). Este valor será el que se dará por cada repetición de la letra seleccionada que se encuentre dentro del panel actual. Si el número que sale es un cero, el jugador pierde el turno y todos los puntos acumulados del panel actual.
Por ejemplo, en un turno donde la jugada vale 4, si el jugador A elige la letra "B" y ésta se encuentra en 5 posiciones diferentes, entonces la suma total de la jugada será 20
Cuando ha terminado la ejecución del programa, se mostrará por pantalla el resumen de puntos de cada jugador y quién es el ganador del concurso. Puede darse el caso de que el concursante que resuelve el panel no sea el ganador final ya que dispone de menos puntuación.

---

## El módulo string y el módulo random
- **URL:** https://fun.codelearn.es/theory#course_22_el_m_dulo_string_y_el_m_dulo_random
- **Guardado:** 2026-12-17 12:36:40 UTC

El Reto Final > La Ruleta > Ejemplo de ejecución




Se incluye un ejemplo completo de ejecución para seguir cuál debe ser el funcionamiento esperado del programa a diseñar e implementar:



$ python wheelOfFortune.py





Welcome to the game of the Wheel of Fortune





Player A, insert the topic of the secret panel: animation series





Player A, insert the secret panel: dragon ball





Let's play!

The secret panel topic is: animated series





# Then the cleaning of the screen will proceed and the turn of player B begins





Turn of player B

The play is worth 3 points

The secret panel to reveal is: ______ ____ 

Want to solve the panel? (Y/N): N

Insert letter: b

______ B___

Turn of player B

The play is worth 4 points

The secret panel to reveal is: ______ B___ 

Want to solve the panel? (Y/N): N

Insert letter: z

The given letter is not in the panel

Turn of player C

The play is worth 2 points

The secret panel to reveal is: ______ B___ 

Want to solve the panel? (Y/N): N

Insert letter: @

The given letter is not valid

Turn of player B

The play is worth 3 points

The secret panel to reveal is: ______ B___ 

Want to solve the panel? (Y/N): N

Insert letter: l

______ B_LL

Turn of player B

The play is worth 1 points

Want to solve the panel? (Y/N): N

Insert letter: d

D_____ B_LL

Turn of player B

The play is worth 0 points

Turn of player C

The play is worth 3 points

The secret panel to reveal is: D_____ B_LL 

Want to solve the panel? (Y/N): Y

What is the solution?: drakon ball 

Wrong solution

Turn of player B

The play is worth 2 points

The secret panel to reveal is: D_____ B_LL 

Want to solve the panel? (Y/N): Y

What is the solution?: dragon ball





Congratulations!

The secret panel is DRAGON BALL

TIE - Player B: 0 points / Player C: 0 points

---

## Las Normas del Juego
- **URL:** https://fun.codelearn.es/theory#course_22_las_normas_del_juego
- **Guardado:** 2026-12-17 12:36:40 UTC

El Reto Final > La Ruleta > El módulo string y el módulo random




Para resolver este proyecto es necesario conocer un nuevo concepto teórico muy importante: el módulo string.




A menudo es útil examinar un carácter y comprobar si es una mayúscula o una minúscula, o descubrir si es un número o una letra. El módulo string proporciona diversas constantes que son especialmente útiles para este propósito.




Una de estas constantes es string.digits. Como string.digits es una cadena de texto, podemos imprimirla para ver qué valor contiene. De la misma manera, también puede ser útil utilizar diferentes funciones que permiten trabajar con cadenas, como por ejemplo count("x"), que devuelve el número de apariciones del carácter x.




Observad que, como siempre, previamente tendremos que importar el módulo correspondiente:



>> import string

>>> print(string.digits)

0123456789

>>> string.count("HOLAAA", "A")

3





La constante string.digits contiene una cadena formada por todos los caracteres que representan dígitos. Además:





string.ascii_lowercase contiene todas las letras minúsculas.


string.ascii_uppercase contiene todas las letras mayúsculas.


string.ascii_letters contiene todas las letras (mayúsculas y minúsculas).





Esto nos permite, por ejemplo, comprobar fácilmente si un carácter es una letra, si es un número o si es una mayúscula o una minúscula.




Probad el siguiente código y observad el resultado:



print(string.ascii_lowercase)

print(string.ascii_uppercase)

print(string.ascii_letters)





Otro concepto fundamental para este proyecto es la generación de números aleatorios mediante el módulo random.




El módulo random proporciona diversas funciones que permiten generar valores aleatorios, muy útiles para crear juegos, contraseñas, simulaciones o ejercicios dinámicos.




Una de las funciones más básicas es random.random(), que devuelve un número en coma flotante dentro del rango [0, 1), es decir, incluye el 0.0 pero nunca llega a 1.0.



>> import random

>>> random.random()

0.3748291





Otras funciones muy utilizadas del módulo random son:





random.randrange(a, b): devuelve un número entero aleatorio dentro del rango [a, b), es decir, incluye a pero no incluye b.


random.randint(a, b): devuelve un número entero aleatorio dentro del rango [a, b], incluyendo tanto a como b.





Ejemplos:



>> random.randrange(1, 10)

7

>>> random.randint(1, 10)

10





Además, el módulo random incluye otras funciones muy prácticas:





random.choice(seq): devuelve un elemento aleatorio de una secuencia (lista, cadena, etc.).


random.shuffle(lista): mezcla aleatoriamente los elementos de una lista.


random.sample(seq, k): devuelve una lista con k elementos aleatorios distintos extraídos de la secuencia.





Ejemplos de uso:



>> random.choice("ABCDE")

'C'

>>> random.choice(["Hello", "Bye"])

'Hello'

>>> l = [1, 2, 3, 4, 5]

>>> random.shuffle(l)

>>> l

[3, 1, 5, 2, 4]

>>> random.sample(range(1, 50), 5)

[12, 7, 34, 2, 19]





Por último, es importante saber que el comportamiento del módulo random puede controlarse mediante la función random.seed(x). Esta función establece una semilla inicial y permite que la secuencia de números aleatorios sea repetible, lo cual resulta muy útil para pruebas y depuración de programas.



>> random.seed(1)

>>> random.randint(1, 10)

3

>>> random.randint(1, 10)

10





Si volvéis a ejecutar el programa con la misma semilla, obtendréis exactamente los mismos valores.




Para terminar, podéis consultar toda la información detallada del módulo random utilizando la ayuda integrada de Python:



>> import random

>>> help(random)

---

## Herramientas Necesarias
- **URL:** https://fun.codelearn.es/theory#course_22_herramientas_necesarias
- **Guardado:** 2026-12-17 12:36:40 UTC

El Reto Final > El Juego de los Barcos > Ejemplo de Ejecución




Para que comprendáis mejor lo que se está pidiendo que implementéis en este ejercicio, se incluye un ejemplo completo de ejecución:



$ python battleship.py

Welcome to Battleship game





Place your ships playerA

You have 3 boats of 3 positions

Reading the 3 positions ship number 1

Initial box [row:column from 0 to 4]: 0:0

Would you like to place the boat vertically or horizontally? (v / h) v

Reading the 3 positions ship number 2

Initial box [row:column from 0 to 4]: 0:1

Would you like to place the boat vertically or horizontally? (v / h) v

Reading the 3 positions ship number 3

Initial box [row:column from 0 to 4]: 0:2

Would you like to place the boat vertically or horizontally? (v / h) v





Place your ships playerB

You have 3 boats of 3 positions

Reading the 3 positions ship number 1 

Initial box [row:column from 0 to 4]: 0:0

Would you like to place the boat vertically or horizontally? (v / h) h

Reading the 3 positions ship number 2 

Initial box [row:column from 0 to 4]: 1:0

Would you like to place the boat vertically or horizontally? (v / h) h

Reading the 3 positions ship number 3

Initial box [row:column from 0 to 4]: 2:0

Would you like to place the boat vertically or horizontally? (v / h) v





SSSWW

SSSWW

SSSWW

WWWWW

WWWWW





SSSWW

SSSWW

SWWWW

SWWWW

SWWWW





Select the box to shoot to playerA (row:column from 0 to 4): 0:0

IMPACT!





OSSWW

SSSWW

SWWWW

SWWWW

SWWWW





Select the box to shoot to playerB (row:column from 0 to 4): 0:0

IMPACT!





OSSWW

SSSWW

SSSWW

WWWWW

WWWWW





Select the box to shoot to playerA (row:column from 0 to 4): 0:1

IMPACT!





OOSWW

SSSWW

SWWWW

SWWWW

SWWWW





Select the box to shoot to playerB (row:column from 0 to 4): 0:1

IMPACT!





OOSWW

SSSWW

SSSWW

WWWWW

WWWWW





Select the box to shoot to playerA (row:column from 0 to 4): 0:2

IMPACT!





OOOWW

SSSWW

SWWWW

SWWWW

SWWWW





Select the box to shoot to playerB (row:column from 0 to 4): 0:2

IMPACT!





OOOWW

SSSWW

SSSWW

WWWWW

WWWWW





Select the box to shoot to playerA (row:column from 0 to 4): 3:0

IMPACT!





OOOWW

SSSWW

SWWWW

OWWWW

SWWWW





Select the box to shoot to playerB (row:column from 0 to 4): 3:1

WATER!





OOOWW

SSSWW

SSSWW

WXWWW

WWWWW





Select the box to shoot to playerA (row:column from 0 to 4): 1:0

IMPACT!





OOOWW

OSSWW

SWWWW

OWWWW

SWWWW





Select the box to shoot to playerB (row:column from 0 to 4): 3:2

WATER!





OOOWW

SSSWW

SSSWW

WXXWW

WWWWW





Select the box to shoot to playerA (row:column from 0 to 4): 1:1

IMPACT!





OOOWW

OOSWW

SWWWW

OWWWW

SWWWW





Select the box to shoot to playerB (row:column from 0 to 4): 3:3

WATER!





OOOWW

SSSWW

SSSWW

WXXXW

WWWWW





Select the box to shoot to playerA (row:column from 0 to 4): 1:3

WATER!





OOOWW

OOSXW

SWWWW

OWWWW

SWWWW





Select the box to shoot to playerB (row:column from 0 to 4): 1:0

IMPACT!





OOOWW

OSSWW

SSSWW

WXXXW

WWWWW





Select the box to shoot to playerA (row:column from 0 to 4): 2:0

IMPACT!





OOOWW

OOSXW

OWWWW

OWWWW

SWWWW





Select the box to shoot to playerB (row:column from 0 to 4): 2:0

IMPACT!





OOOWW

OSSWW

OSSWW

WXXXW

WWWWW





Select the box to shoot to playerA (row:column from 0 to 4): 4:0

IMPACT!





OOOWW

OOSXW

OWWWW

OWWWW

OWWWW





Select the box to shoot to playerB (row:column from 0 to 4): 3:0

WATER!





OOOWW 

OSSWW

OSSWW

XXXXW 

WWWWW





Select the box to shoot to playerA (row:column from 0 to 4): 1:2

IMPACT!





OOOWW

OOOXW 

OWWWW 

OWWWW 

OWWWW





Congratulation, you won playerA

---

## Requerimientos
- **URL:** https://fun.codelearn.es/theory#course_22_requerimientos
- **Guardado:** 2026-12-17 12:36:40 UTC

El Reto Final > El Juego de los Barcos > Herramientas Necesarias




Para llevar a cabo el proyecto es necesario conocer un nuevo concepto teórico: el módulo string.




A menudo es útil examinar un carácter y comprobar si es una mayúscula o una minúscula, o descubrir si es un número o letra. El módulo string proporciona varias constantes que son útiles para este fin. string.digits es una. Como string.digits es una cadena, podemos escribirla para ver qué valor tiene. Nótese que previamente tendremos que importar el módulo como es preceptivo:



>>> import string

>>> print(string.digits)

0123456789



string.digits contiene una cadena formada por todos los caracteres que representan dígitos. Además, la cadena string.ascii_lowercase contiene todas las letras que el sistema considera minúsculas. De forma similar, string.ascii_uppercase contiene todas las letras mayúsculas y string.ascii_letters todas las letras que el sistema considera abecederías. Pruebe lo siguiente y mire qué es lo que obtiene:



print(string.ascii_lowercase)

print(string.ascii_uppercase)

print(string.ascii_letters)



De la misma manera, el módulo de los strings dispone de diversas funciones que nos permiten manipular o transformar las cadenas. Aquí tiene algunos ejemplos que pueden resultarles útiles:



>>> import string

>>> s = "hello*how*are*you"

>>> s.upper()

'HELLO*HOW*ARE*YOU'

>>> s.split('*')

['hello', 'how', 'are', 'you']

>>> s1 = "␣␣␣␣␣␣hello␣how␣are␣you␣␣␣␣"

>>> s1.strip()

'hello␣how␣are␣you'

---

## Los Mecanismos de Encriptación
- **URL:** https://fun.codelearn.es/theory#course_22_los_mecanismos_de_encriptaci_n
- **Guardado:** 2026-12-17 12:36:40 UTC

El Reto Final > La Red Social > Requerimientos




El proyecto a desarrollar se trata de un simulador de un administrador de red social.




Una red social es un sitio web que pone en contacto a las personas a partir de relaciones de amistad o de intereses comunes. El administrador de la red social es el encargado del almacenamiento y gestión de los usuarios de la red. Tiene acceso a todos los datos de sus usuarios y es el encargado de gestionar las búsquedas, dar de alta a los usuarios, modificar y bloquear usuarios y gestionar las amistades entre usuarios, así como funcionalidades relacionadas con el control de la seguridad y privacidad de usuarios, intercambios de mensajes, gestión muro de noticias y otros. En el administrador de nuestra red social simplificaremos las funcionalidades que la aplicación debe permitir.




Los administradores de la red serán los únicos usuario permitidos en el aplicativo. Serán los encargados de interactuar con el Administrator de la Red Social que estamos diseñando, proporcionando los datos por teclado. Por su parte, la aplicación gestionará las órdenes del administrador.




A continuación describiremos paso a paso, los casos de uso que conforman la aplicación a desarrollar. Un caso de uso es una descripción del comportamiento del sistema en función a una petición que se origina desde fuera del sistema. Los casos de uso describen la interacción entre el adminstrador y el sistema, representado por un conjunto de pasos. A continuación se muestran los casos que se pretende que estén disponibles en el sistema, agrupados por niveles.




Pero, primeramente, hay que hacer una tarea previa: ¿cómo almacenaremos la información de los usuarios? Piensa qué estructura de datos (cadena, lista, diccionario, etc) podría ser la más adecuada.

---

## Los Sistemas de Cifrado: Cifrado César
- **URL:** https://fun.codelearn.es/theory#course_22_los_sistemas_de_cifrado_cifrado_c_sar
- **Guardado:** 2026-12-17 12:36:40 UTC

El Reto Final > El Criptoenigma > Los Mecanismos de Encriptación
            
            
              
                
  
  
  
  
  
    
  Transposición:
El significado del texto se esconde cambiando simplemente el orden de las letras. Por ejemplo, podemos tomar todos los caracteres (las letras, espacios en blanco, signos de puntuación, etc.) que ocupan posiciones pares y, después, escribir los de las posiciones impares. De este modo, la frase:
this is a test message
convertiría (suponiendo que la primera letra ocupa la posición 1),
hsi etmsaeti sados ​​esg
sustitución:
La base de este sistema se encuentra en sustituir los elementos del texto plano (el mensaje original) por otros que formen el texto encriptado. Si lo que se sustituye son las letras se llama cifrado, mientras que si lo que se sustituye son palabras o expresiones enteras, se denomina código.
El presente proyecto el centraremos en los siguientes tres sistemas de cifrado:
1- Cifrado César2- Sustitución monoalfabético3- Sustitución polialfabético

---

## Los Sistemas de Cifrado: Sustitución monoalfabético
- **URL:** https://fun.codelearn.es/theory#course_22_los_sistemas_de_cifrado_sustituci_n_monoalfab_tico
- **Guardado:** 2026-12-17 12:36:40 UTC

El Reto Final > El Criptoenigma > Los Sistemas de Cifrado: Cifrado César




Este sistema de cifrado se basa en sustituir cada letra del mensaje por la que se encuentra n posiciones más adelante o atrás en el alfabeto. Si n = 3 y el salto es hacia delante, a se sustituiría por la D, la b por la E, la c por la F y así sucesivamente.




De este modo, utilizando un alfabeto inglés, la palabra epsilon se transforma en HSVLORQ.




Si x es la posición de la letra que queremos cifrar, la posición de la nueva letra vendrá dada por la fórmula:




f (x) = (x + n) mod p




donde,




p = longitud del alfabeto (26 para el caso del alfabeto inglés que hemos contemplado antes).




x = número asociado a la letra (1 para la a, 2 para la b, etc.).




n = número clave, dependiendo de la que, cambiará el mensaje una vez cifrado.




Por ejemplo, si codificamos la palabra clave tomando a como la posición 0 y haciendo n = 5 con salto hacia delante, se obtiene:




k → f(10) = (10 + 5) mod 26 = 15 → p
e → f(4) = (4 + 5) mod 26 = 9 → j 
y → f(24) = (24 + 5) mod 26 = 3 → d




En cambio, si codificamos la misma palabra clave tomando a como la posición 0 y haciendo n = 3 con salto hacia delante, se obtiene:




k → f(10) = (10 + 3) mod 26 = 13 → p
e → f(4) = (4 + 3) mod 26 = 7 → j 
y → f(24) = (24 + 3) mod 26 = 1 → b




Deberá se evidente que, el proceso de descifrar, que consiste únicamente en utilizar la fórmula inversa de aquella que hemos utilizado para cifrar, es decir f (x) = (x-n) mod p, se convierte en una tarea muy difícil si no conocemos el valor del número clave n.

---

## Los Sistemas de Cifrado: Sustitución polialfabético
- **URL:** https://fun.codelearn.es/theory#course_22_los_sistemas_de_cifrado_sustituci_n_polialfab_tico
- **Guardado:** 2026-12-17 12:36:40 UTC

El Reto Final > El Criptoenigma > Los Sistemas de Cifrado: Sustitución monoalfabético
  



En estos sitema, cada letra del alfabeto se le asigna un símbolo diferente, que puede ser otra letra, pero también cualquier otra índole. Por ejemplo, según la Tabla 1, la palabra "key" se convertiría en "$?B".




Está claro que la mejor solución para este tipo de cifrado es que la mesa sea completamente aleatoria, pero esto obliga a, para poder descifrar un texto, conocer la tabla. Una alternativa es la utilización de una palabra clave para formar las equivalencias. Por ejemplo, si la palabra clave es EPSILON, esriuriem el alfabeto de traducción partiendo de la palabra y, a continuación, el resto de las letras del alfabeto en su orden habitual pero sin repetir las ya usadas, y volviendo a iniciar alfabeto en su caso. En este caso, obtendríamos la Tabla 2. Así, haciendo uso de esta tabla, la palabra "key" quedaría cifrada como "ULK".

---

## La herramienta de encriptación
- **URL:** https://fun.codelearn.es/theory#course_22_la_herramienta_de_encriptaci_n
- **Guardado:** 2026-12-17 12:36:40 UTC

El Reto Final > El Criptoenigma > Los Sistemas de Cifrado: Sustitución polialfabético
 



El último de los sistemas que veremos consiste en usar más de un alfabeto para cifrar cada mensaje. El procedimiento se basa en escribir el alfabeto entero una vez por cada letra, comenzando precisamente por esta letra. La tabla resultante quedaría como la de la imagen de la Tabla 3.




Una vez obtenida la tabla, el cifrado se haría de la siguiente manera: supongamos que la clave es la palabra CAP y que el texto a cifrar es key. Para cifrar la primera letra, como que la primera letra de la palabra clave es C, usaremos la cuarta fila de la Tabla 3 para cifrar, precisamente la que empieza por C. Como la segunda letra de la palabra clave es la A, utilizamos para cifrar la segunda fila de la tabla, que deja a como A. Si hemos agotado todas las letras de la palabra clave, volvemos a empezar por la primera y así sucesivamente. Completando el proceso tenemos que "key" deviene "MEN". Obsérvese que, en este sistema, la misma letra puede cifrarse en letras diferentes.

---


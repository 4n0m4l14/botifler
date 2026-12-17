# Lore de la aventura: ¡Los secretos del Shell! (Sistemas) (id=248)

## Shell scripts avanzados I: Parámetros y estructuras condicionales
- **URL:** https://fun.codelearn.es/theory#course_248_shell_scripts_avanzados_i_par_metros_y_estructuras_condicion
- **Guardado:** 2026-12-17 12:36:31 UTC

La desaparición de nuestro mundo > La armadura de la cáscara: el poder de los shell scripts > Shell scripts IV: Más pedidos útiles
            
            
              
                
  
  
  
  
  
    
  Filtros - básicos (II)
sort
Este comando nos permite obtener una salida ordenada. si escribimos
codelearn@codelearn:~$ ls | sort
Obtendremos la salida de ls en un orden alfabético. Ahora, si probamos
codelearn@codelearn:~$ ls -i | sort
Ordena de nuevo la salida de ls alfabéticamente, esto quiere decir que los números no estarán ordenados de menor a mayor sino en orden alfabético. Para ordenar numéricamente existe la opción -n
codelearn@codelearn:~$ ls -i | sort -n
Producirá una salida ordenada de menor a mayor. Si quisiéramos, en cambio, que ordene la salida de mayor a menor (en orden inverso), tendremos que usar la opción -r
codelearn@codelearn:~$ ls -i | sort -nr
También podemos ordenar por una determinada columna. Para entender esto de una manera más clara, veamos la salida de ls -l: estas líneas pueden ordenarse por tamaño, por nombre, por fecha, etc. Para hacerlo, debemos indicar qué columna queremos ordenar y con qué criterio lo queremos hacer. Hay que tener en cuenta que las columnas empiezan a contar a partir de la 0.
Ejemplos:
codelearn@codelearn:~$ ls -l | sort +4nr
ordena la salida de ls por el tamaño (columna 5), de mayor a menor. En este caso, la n que indica ordenamiento numérico, es opcional, pues sort ya decide automáticamente el ordenamiento.
codelearn@codelearn:~$ ls -l | sort +4nr +8
ordena la salida de ls por el tamaño (columna 5) primero y por el nombre del archivo después (columna 9). En este caso, al haber más de una columna, hay que poner la n que indica el ordenamiento numérico
Eliminar repeticiones:
También existe una opción -u que nos permite eliminar las líneas iguales consecutivas de la salida del sort. Es decir, si nuestra salida produce dos líneas iguales, una bajo la otra, veríamos solamente una línea.
 
 
tr
Este comando permite transliterar caracteres, es decir, cambiar un determinado carácter por otro. si escribimos
codelearn@codelearn:~$ tr ‘a-z’ ‘A-Z’ < file
Veremos que tr transforma todas las minúsculas en mayúsculas.
Los parámetros del ejemplo anterior son rangos (de la 'a' a la 'z' y de la 'A' a la 'Z'), pero no es necesario que lo sean. Lo que si nos exige tr es que los parámetros tengan la misma cantidad de caracteres, o bien que el segundo sea sólo un carácter. En este último caso, reemplazará todos los caracteres del primer parámetro con el del segundo parámetro.
La opción -c indica que deben transliterar a todos los caracteres que no estén incluidos en el primer parámetro.
Vamos a ver un ejemplo difícil:
codelearn@codelearn:~$ cat file | tr -c 'a-Z' '\n' | tr 'A-Z' 'a-z' | sort -u
El primer tr convierte todo lo que no sean letras en \n (retorno de carro), el segundo tr convierte todas las mayúsculas en minúsculas y, el sort del final, ordena alfabéticamente eliminando las líneas iguales, con lo que sólo tendremos una palabra por línea.
 
comm
Este comando nos sirve para comparar el contenido de dos ficheros, línea por línea. Para poder probar este comando, tenemos que crear dos archivos similares, que tengan unas cuantas líneas en común y unas cuantas diferentes. Seguidamente tendremos que hacer:
codelearn@codelearn:~$ comm file1 file2
La salida está separada en tres columnas: en la primera columna estarán las líneas que están en el primer archivo y no en el segundo; en la segunda columna veremos las líneas del segundo archivo que no estén al primero: por último, en la tercera columna las que se encuentran los dos archivos.
Además, podemos indicar cuál de estas columnas no queremos que se muestre. Por ejemplo, si escribimos
codelearn@codelearn:~$ comm -12 file1 file2
sólo mostrará la tercera columna, es decir, las líneas que tienen en común los ficheros.
El problema que tiene este comando es que espera que las líneas estén ordenadas alfabéticamente o en la misma posición dentro del archivo. Esto puede provocar que ficheros muy similares sean procesados por comm como dos archivos diferentes. Para comprobaciones más avanzadas tendremos pues que utilizar algun otro comando.

---

## Shell scripts avanzados II: Bucles
- **URL:** https://fun.codelearn.es/theory#course_248_shell_scripts_avanzados_ii_bucles
- **Guardado:** 2026-12-17 12:36:31 UTC

¡Los secretos del Shell! > El espíritu en el Shell > Shell scripts avanzados I: Parámetros y estructuras condicionales




Más shell scripts




Además de las herramientas para la gestión de variables que ya hemos visto, el shell nos permite usar herramientas para escribir estructuras condicionales y estructuras repetitivas, así como funciones, etc.




 



Parámetros



Como ya hemos visto, los shell scripts pueden recibir y manipular parámetros.




Estos parámetros se representan dentro de los scripts como $1, $2, etc. El conjunto de todos los parámetros está representado por $*, mientras que la cantidad de parámetros está representada por $#.




Existe, además, un comando llamado shift que permite eliminar el primer parámetro de la lista y “mover” el resto de parámetros, de tal manera que el segundo parámetro pasa a ser $1, y así sucesivamente.




Veamos un ejemplo sencillo. Supongamos el siguiente script llamado script.sh:




#!/bin/bash





echo "Number of parameters: $#"





echo "First parameter: $1"





shift





echo "Second parameter: $1"





shift





echo "The rest of parameters $*"




Al ejecutarlo veríamos la siguiente salida:



codelearn@codelearn:~$ ./script.sh Pirus Tuk Hang Marrameow Fairy Babar
Number of parameters: 6
First parameter: Pirus
Second parameter: Tuk
The rest of parameters: Hang Marrameow Fairy Babar



 



If



El condicional if es la estructura que permite ejecutar comandos solo si se cumple una determinada condición. La sintaxis más usual es la siguiente:




Condicional Simple



if [[ condition ]]; then




    sentences





fi




 



Condicional Alternativo




if [[ condition ]]; then




    sentences




else




    sentences





fi




 



Condicional Encadenado



if [[ condition1 ]]; then




    sentences




if [[ condition2 ]]; then




    sentences




else




    sentences





fi




 




Las condiciones serán de este estilo:




[[ ! condition ]]




(not) si la condición es falsa




[[ condition1 && condition2 ]]




(and) ambas condiciones son verdaderas




[[ condition1 || condition2 ]]




(or) al menos una de las condiciones es verdadera




[[ -z text_string ]]




La cadena está vacía




[[ text_string1 == text_string2 ]]




Las dos cadenas son iguales




[[ text_string1 != text_string2 ]]




Las dos cadenas son diferentes




[[ int_value1 -eq int_value2 ]]




Los enteros son iguales




[[ int_value1 -gt int_value2 ]]




El primer entero es mayor que el segundo entero




Además, podemos colocar algo que no sea el comando test (como otros programas), que devuelvan al condicional if un 0 o un 1, interpretado como false o true respectivamente. También podemos usar directamente las palabras false y true.

---

## Shell scripts avanzados III: Funciones y estructura case
- **URL:** https://fun.codelearn.es/theory#course_248_shell_scripts_avanzados_iii_funciones_y_estructura_case
- **Guardado:** 2026-12-17 12:36:31 UTC

¡Los secretos del Shell! > El espíritu en el Shell > Shell scripts avanzados II: Bucles
            
            
              
                
  
  
  
  
  
    
  Más shell scripts (III)
for
La estructura for permite realizar una iteración (repetición) durante un número determinado de veces. 
La sintaxis es:
for variable in list; do
    sentences
done
La variable, cuando se coloca al lado del for, no lleva el signo $ delante. Sin embargo, si se utiliza en las instrucciones del cuerpo del for, sí que llevará el signo del dólar ($).
La list puede ser:

Una lista de números. Ej: 1 2 3 4
Una lista de archivos. Ej: *.java
Una lista de argumentos. Ej: $*

Por ejemplo, podríamos escribir un script de nombre for_test.sh que recibe por parámetro todos los usuarios que queremos saludar y les envía un saludo a cada uno de ellos:
#!/bin/bash

for i in $*; do

    echo "Hello $i!"

done
Y al probar el script obtendríamos el siguiente resultado:
codelearn@codelearn:~$ ./for_test.sh Marrameow BabarHello Marrameow!Hello Babar!
Esta vez hemos usado la estructura for para procesar los argumentos de nuestro comando. Por cada uno de los parámetros recibidos, usamos el comando echo para enviar un saludo a cada uno.
 
while
La estructura while permite iterar (repetir) mientras se cumpla una determinada condición. 
La sintaxis es:
while [ condition ]; do
    sentences
done
La condición se escribe exactamente de la misma manera que se escriben las condiciones en la estructura if y, por tanto, todas las condiciones que se pueden usar en estos también sirven para el bucle while.
Una situación frecuente en la que se usa el bucle while es para procesar los parámetros recibidos por el script. Veámoslo con un ejemplo:
#!/bin/bash

while [ “$*” ]; do

    echo $1

    shift

done
Este script muestra por pantalla en cada línea cada uno de los parámetros recibidos. Fijémonos en que si omitimos las “ el comando de comprobación nos devuelve un error, pues espera un solo parámetro.
Otra manera de hacer lo mismo pero cambiando un poco la condición podría ser:
#!/bin/bash

while [ ! -z $1 ]; do

    echo $1

    shift

done

---


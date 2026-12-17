# Lore de la aventura: La desaparición de nuestro mundo (Linux) (id=20)

## Los ordenadores por dentro I: Elementos básicos
- **URL:** https://fun.codelearn.es/theory#course_20_los_ordenadores_por_dentro_i_elementos_b_sicos
- **Guardado:** 2026-12-17 12:36:29 UTC

Una guerra en las galaxias > ¡Hacia las estrellas! > Índices (III)
            
            
              
                
  
  
  
  
  
    
  Seguimos con el ejemplo anterior de la tabla de etiquetas. Hasta ahora sólo hemos hablado de claves primarias. ¿Qué pasaría si no supiéramos el valor de ROWID de la etiqueta que queremos, pero si supiéramos que su título es "Kotler"?
SELECT * FROM tags
WHERE title = "Kotlin";
Tal y como se encuentra definido nuestro esquema, SQLite no tendría más remedio que visitar uno por uno todos los registros de la tabla hasta encontrar el registro con title = "Kotler" y, tal y como ya hemos dicho antes, el coste de esta operación es O(n).
Existeix un comando que nos puede dar información sobre cómo "tiene planeado" atacar una consulta SQLite para saber si esta tardará más o menos en ejecutarse, explain QUERY PLAN. Por ejemplo,

Un índice en esta tabla es una estructura de datos ordenada que se puede usar para encontrar un registro o su clave primaria en tiempo O(log n). Cuando creamos un índice para una columna (o para un conjunto de columnas), SQLite mantiene una lista ordenada de la información de la columna/s indexada/as así como los valores de sus claves primarias.
Vamos a ver un ejemplo de esto añadiendo un índice en la columna title de la tabla tags:
CREATE INDEX tag_titles ON tags (title);

 
Ahora cuando ejecutamos la sentencia SELECT que hemos definido antes, SQLite puede usar el índice tag_titles para efectuar una búsqueda binaria entre los valores de title para determinar que el registro que estamos buscando es el que tiene rowid = 5, y entonces puede usar este segundo valor en una nueva búsqueda binaria en la tabla tags para devolver el registro completo.

En resumen: usar el índice tag_titles hace que el rendimiento de la consulta pase de O(n) a O(log n + log n) = O(log n), el cual es similar al coste de ejecutar una consulta sobre la clave primaria de la tabla.
Si ahora utilizamos el comando EXPLAIN QUERY PLAN, veremos que el resultado ha cambiado:

---

## Los ordenadores por dentro II: Binario
- **URL:** https://fun.codelearn.es/theory#course_20_los_ordenadores_por_dentro_ii_binario
- **Guardado:** 2026-12-17 12:36:29 UTC

La desaparición de nuestro mundo > Buscando pistas: la conexión Von Neumann > Los ordenadores por dentro I: Elementos básicos




Dentro de un ordenador (I)



Los ordenadores primitivos eran calculadoras simples.




A un nivel muy básico, los ordenadores no han cambiado demasiado desde entonces:




COGEN DATOS DE ENTRADA (INPUT) → HACEN CÁLCULOS → DEVUELVEN RESPUESTAS (OUTPUT)




 



Elementos básicos




Un ordenador consiste en cuatro partes principales:





Entrada


Memoria


Procesador


Salida





Los dispositivos de entrada recogen información, de manera similar a como nuestras orejas y ojos recogen información del mundo que nos rodea. La memoria almacena la información, mientras que los procesadores la examinan y la alteran, tal y como lo hace el cerebro humano. Los dispositivos de salida muestran los resultados de los cálculos del procesador, tal como una persona hace cuando habla o se mueve después de haber decidido qué hacer.

---

## Los ordenadores por dentro III: El código binario
- **URL:** https://fun.codelearn.es/theory#course_20_los_ordenadores_por_dentro_iii_el_c_digo_binario
- **Guardado:** 2026-12-17 12:36:29 UTC

La desaparición de nuestro mundo > Buscando pistas: la conexión Von Neumann > Los ordenadores por dentro II: Binario
            
            
              
                
  
  
  
  
  
    
  Dentro de un ordenador (II)
El hardware de un ordenador
El hardware (hardware en inglés) consiste en las partes físicas de un ordenador. Las computadoras contienen varias piezas de hardware que trabajan conjuntamente. A medida que los diseñadores de ordenadores colocan más y más características en máquinas cada vez más y más pequeñas, los componentes de hardware deben ser también más pequeños, generar menos calor y utilizar menos potencia.
 
El binario y las bases
Como lo hacen los ordenadores para solucionar cálculos complejos cuando todo lo que pueden entender son señales eléctricas? Los números binarios se usan para traducir estas señales a números.
 
¿Qué es un número base?
Una base es el número de valores que se pueden representar usando un solo dígito. Cada dígito adicional incrementa el número de valores que se pueden representar por un múltiplo de la base.
 
Sistema decimal: El sistema decimal es el sistema de conteo más familiar y tiene una base 10. Se pueden representar diez valores con un dígito, 100 valores con dos dígitos y 1000 valores con tres dígitos.

---

## Los ordenadores por dentro IV: Hexadecimal
- **URL:** https://fun.codelearn.es/theory#course_20_los_ordenadores_por_dentro_iv_hexadecimal
- **Guardado:** 2026-12-17 12:36:29 UTC

La desaparición de nuestro mundo > Buscando pistas: la conexión Von Neumann > Los ordenadores por dentro III: El código binario




Dentro de un ordenador (III)


El código binario



Al nivel más básico, los ordenadores sólo entienden dos valores: señales eléctricas que están encendidas (on) o apagados (off). Dado que sólo hay dos valores, los ordenadores tratan con números que usan base dos o binario. Cada dígito puede ser un 1 o un 0, y cada dígito adicional en el número vale dos veces el dígito previo. El 1 equivale a un cable con señal eléctrica (on) y 0 equivale a un cable sin señal eléctrica (off).

---

## Los ordenadores por dentro V: Bits, nibbles y bytes
- **URL:** https://fun.codelearn.es/theory#course_20_los_ordenadores_por_dentro_v_bits_nibbles_y_bytes
- **Guardado:** 2026-12-17 12:36:29 UTC

La desaparición de nuestro mundo > Buscando pistas: la conexión Von Neumann > Los ordenadores por dentro IV: Hexadecimal




Dentro de un ordenador (IV)


Hexadecimal



Cuando se usan números en los programas de ordenador a menudo se usa una base 16 (hexadecimal) puesto que es más fácil traducirla desde el binario. Dado que sólo hay 10 símbolos para los números (0-9), los valores del 10 al 16 se representan con las letras de la A a la F.




Los cuartetos: Un cuarteto (nibble) se construye con cuatro dígitos binarios, que se pueden representar con un dígito hexadecimal.

---

## Los ordenadores por dentro VI: ASCII
- **URL:** https://fun.codelearn.es/theory#course_20_los_ordenadores_por_dentro_vi_ascii
- **Guardado:** 2026-12-17 12:36:29 UTC

La desaparición de nuestro mundo > Buscando pistas: la conexión Von Neumann > Los ordenadores por dentro V: Bits, nibbles y bytes

---

## Los ordenadores por dentro VII: Unicode
- **URL:** https://fun.codelearn.es/theory#course_20_los_ordenadores_por_dentro_vii_unicode
- **Guardado:** 2026-12-17 12:36:29 UTC

La desaparición de nuestro mundo > Buscando pistas: la conexión Von Neumann > Los ordenadores por dentro VI: ASCII




Dentro de un ordenador (VI)


Símbolos y códigos



Las computadoras usan el código binario para traducir números en señales eléctricas. Pero ¿cómo lo hace un ordenador para almacenar palabras y caracteres usando código binario?




 



ASCII



Los primeros ordenadores almacenaban la información cada uno de ellos a su propia (y única) manera. Esto funcionaba bien hasta el momento en que los ordenadores necesitaron compartir y mover la información entre ellos. En este punto, se escogió un sistema común, llamado American Standard Code for Information Interchange (ASCII, que se pronuncia Askey).

---

## Los ordenadores por dentro VIII: Puertas lógicas (AND y NOT)
- **URL:** https://fun.codelearn.es/theory#course_20_los_ordenadores_por_dentro_viii_puertas_l_gicas_and_y_not
- **Guardado:** 2026-12-17 12:36:29 UTC

La desaparición de nuestro mundo > Buscando pistas: la conexión Von Neumann > Los ordenadores por dentro VII: Unicode




Dentro de un ordenador (VII)


Unicode



A medida que los ordenadores comenzaron a compartir la información, se empezaron a vislumbrar los límites del código ASCII. Se habían de representar miles de caracteres usados en cientos de lenguas, así pues se acordó un estándar universal llamado UNICODE.

---

## Los ordenadores por dentro VIII (2): Puertas lógicas (OR y XOR)
- **URL:** https://fun.codelearn.es/theory#course_20_los_ordenadores_por_dentro_viii_2_puertas_l_gicas_or_y_xor
- **Guardado:** 2026-12-17 12:36:29 UTC

La desaparición de nuestro mundo > Buscando pistas: la conexión Von Neumann > Los ordenadores por dentro VIII: Puertas lógicas (AND y NOT)




Dentro de un ordenador (VIII)


Puertas Lógicas



Los ordenadores usan las señales electrónicas no sólo para entender los números y las letras, sino también para tomar decisiones usando unos dispositivos llamados puertas lógicas. Hay cuatro tipos básicos de puertas lógicas: "AND", "OR", "NOT" y "XOR" (o exclusive OR).

---

## Los ordenadores por dentro IX: El procesador
- **URL:** https://fun.codelearn.es/theory#course_20_los_ordenadores_por_dentro_ix_el_procesador
- **Guardado:** 2026-12-17 12:36:29 UTC

La desaparición de nuestro mundo > Buscando pistas: la conexión Von Neumann > Los ordenadores por dentro VIII (2): Puertas lógicas (OR y XOR)
            
            
              
                
  
  
  
  
  
    
  Dentro del ordenador (VIII) 2

---

## Los ordenadores por dentro X: La memoria
- **URL:** https://fun.codelearn.es/theory#course_20_los_ordenadores_por_dentro_x_la_memoria
- **Guardado:** 2026-12-17 12:36:29 UTC

La desaparición de nuestro mundo > Buscando pistas: la conexión Von Neumann > Los ordenadores por dentro IX: El procesador




Dentro de un ordenador (IX)


Los procesadores y la memoria



A dentro de un ordenador hay varios tipos de chips electrónicos. Entre los más importantes se encuentra el chip del procesador, que ejecuta los programas, y los chips de memoria, que almacenan información para su acceso instantáneo.




 



El procesador



El procesador es una colección de circuitos muy pequeños y complejos, impresos en un material de tipo vidrio llamado silício. Unos pequeños interruptores llamados transistores se combinan para formar puertas lógicas simples, que se combinan adicionalmente para formar circuitos más complejos. Estos circuitos ejecutan todos los programas de nuestro ordenador.




 




Los circuitos: Los circuitos se mantienen sincronizados mediante un pulso de reloj, tal como una orquesta se mantiene unida por el director.




 



El código máquina



El procesador sólo entiende un conjunto de instrucciones de programación llamadas código máquina. Estas instrucciones simples (que incluyen la suma, la resta y el almacenamiento de información) se combinan para crear programas complejos.




 




Código máquina: El código máquina son sólo números, así que los programadores usan lenguajes de programación (como por ejemplo Python) que son convertidos a código máquina.

---

## Los ordenadores por dentro XI: Programas esenciales
- **URL:** https://fun.codelearn.es/theory#course_20_los_ordenadores_por_dentro_xi_programas_esenciales
- **Guardado:** 2026-12-17 12:36:29 UTC

La desaparición de nuestro mundo > Buscando pistas: la conexión Von Neumann > Los ordenadores por dentro X: La memoria




Dentro de un ordenador (X)


Memoria



Como los procesadores, los chips de memoria se imprimen en silicio. Unas pocas puertas lógicas se combinan para formar un circuito multipastilla. Cada pastilla almacena un bit (la unidad más pequeña de información con un valor binario que puede ser 1 o 0), y se combinan varias pastillas para crear megabytes y gigabytes de almacenamiento.

---

## GNU/Linux I: GNU/Linux y el Software Libre
- **URL:** https://fun.codelearn.es/theory#course_20_gnu_linux_i_gnu_linux_y_el_software_libre
- **Guardado:** 2026-12-17 12:36:29 UTC

La desaparición de nuestro mundo > Buscando pistas: la conexión Von Neumann > Los ordenadores por dentro XI: Programas esenciales




Dentro de un ordenador (XI)


Programas esenciales



Hay unos pocos programas que todo ordenador necesita para funcionar. Alguno de los más importantes son el sistema operativo, los compiladores y los intérpretes.

---

## GNU/Linux II: Conceptos generales
- **URL:** https://fun.codelearn.es/theory#course_20_gnu_linux_ii_conceptos_generales
- **Guardado:** 2026-12-17 12:36:29 UTC

La desaparición de nuestro mundo > Los confidentes secretos: TUX el Pingüino y GNU el Ñu > GNU/Linux I: GNU/Linux y el Software Libre




Sistema operativo GNU / Linux



GNU / Linux es un sistema operativo derivado de UNIX, que se distribuye de forma libre.




En 1984, Richard Stallman fundó el Proyecto GNU con el objetivo de conseguir un sistema operativo libre y abierto. En 1991, Linus Torvalds completó el sistema con su Kernel, al que bautizó como Linux. De esta manera nació el sistema GNU / Linux.



¿GNU? GNU significa GNU is Not Unix



 



¿Qué es el Software Libre?



El hecho de que un programa sea libre está relacionado con la libertad que nos otorga a los usuarios de utilizarlo, modificarlo y distribuirlo, no con el precio al que lo podemos obtener. El software libre busca promover la generación de mejor software y colaborar para que toda la sociedad se vea beneficiada con los avances del software.




Al hablar de software libre suelen clasificar los diversos grados de libertad a los que podemos tener acceso los usuarios:





Libertad Grado 0: El software se puede usar. Es la libertad que nos otorga casi cualquier software.


Libertad Grado 1: El software se puede modificar. Es decir, se puede personalizar, mejorar, adaptar a las necesidades particulares de un determinado usuario. Para poder tener esta libertad, es necesario disponer del CÓDIGO FUENTE del programa.


Libertad Grado 2: El software se puede distribuir. Es decir, se puede copiar, vender, dejar prestado o compartir con las personas que el usuario desee, sin tener que pedir permiso al autor del software.


Libertad Grado 3: El software se puede distribuir modificado. Se trata de la suma de la libertad 1 y 2. Permite que las mejoras que un usuario haya hecho a un determinado software puedan compartirse con otros usuarios.





Para poder considerar que una aplicación cumple con los requisitos del software libre, es necesario que se den las cuatro libertades para cualquier usuario.



FSF: Las bases de los software libre tal y como lo conocemos hoy en día fueron desarrolladas por Richard Stallman y la FSF (Free Software Foundation).

---

## GNU/Linux III: Más conceptos generales
- **URL:** https://fun.codelearn.es/theory#course_20_gnu_linux_iii_m_s_conceptos_generales
- **Guardado:** 2026-12-17 12:36:29 UTC

La desaparición de nuestro mundo > Los confidentes secretos: TUX el Pingüino y GNU el Ñu > GNU/Linux II: Conceptos generales
            
            
              
                
  
  
  
  
  
    
  GNU / Linux: Conceptos Generales
Modo Gráfico - Modo Consola
El sistema operativo GNU / Linux cuenta con una interfaz gráfica llamada XFree86 o simplemente X y que llamamos Modo Gráfico.Por otra parte llamamos Modo Consola al modo que es puramente texto.
 
Comenzar la sesión
GNU / Linux es un sistema multiusuario, por lo tanto, para poder empezar a usarlo debemos introducir el usuario y contraseña que nos identifica (esto debe hacerse en cualquiera de los dos modos de trabajo).
Esto nos dará acceso a nuestros archivos y podremos ejecutar aplicaciones según los permisos que se hayan otorgado a nuestro usuario. Es decir, cada usuario que use el sistema tendrá un tratamiento diferente.
root: Existe un usuario que es el encargado de administrar el sistema y que tiene acceso a los archivos de configuración, así como instalar y desinstalar el sistema. Este usuario tiene de nombre root (o también, superusuario).
 
Permisos y propiedad
En GNU / Linux los permisos sobre los programas y los archivos del sistema son bastante más específicos que en otros sistemas, pues existen los conceptos de propiedad y permisos.

Propiedad: los usuarios son propietarios de archivos. Todos los archivos que un usuario crea son de su propiedad.
Permisos: se refiere a lo que un usuario puede hacer con un determinado fichero, sea o no el propietario de este archivo. Mediante los permisos, se controla quién puede ver, editar o ejecutar archivos al sistema.

 
Consolas virtuales
Un solo ordenador con GNU / Linux puede funcionar con muchas terminales al mismo tiempo. Esta característica se denomina consolas virtuales.
Para cambiar de un terminal a otro normalmente se utiliza la combinación de teclas ALT + F1 (o Ctrl + Alt + F1), ALT + F2 (o Ctrl + Alt + F2), etc.
Dentro de una consola podemos movernos arriba y abajo, usando la combinación de teclas Shift + PgUp y Shift + PgDn.

---

## GNU/Linux IV: Comandos sencillos
- **URL:** https://fun.codelearn.es/theory#course_20_gnu_linux_iv_comandos_sencillos
- **Guardado:** 2026-12-17 12:36:29 UTC

La desaparición de nuestro mundo > Los confidentes secretos: TUX el Pingüino y GNU el Ñu > GNU/Linux III: Más conceptos generales




GNU / Linux: Conceptos Generales (III)


La línea de comandos



Cuando se inicia sesión en un terminal o en Modo Consola, nos encontraremos ante el prompt (indicador), que es la línea de comandos GNU / Linux. El formato de este prompt será similar a:



codelearn@codelearn:~$ 



A continuación del prompt podemos escribir comandos, que son herramientas simples que realizan una sola tarea. Algunos de estos comandos pueden recibir opciones o parámetros, que pueden hacerlos realizar tareas diferentes. También hay que saber que existen mecanismos para combinar dos o más comandos para realizar tareas más complejas.



Case Sensitive: GNU / Linux es sensible a las mayúsculas y las minúsculas (case sensitive), de tal manera que si queremos obtener la salida correcta es necesario escribir los comandos tal y como aquí indicaremos.




 



Comandos sencillos (I)


date



Ejecutando el comando date obtenemos la fecha y la hora actual del sistema. También es el comando que se usa para cambiar la fecha de un equipo.



codelearn@codelearn:~$ date
fri feb 27 12:09:30 CET 2015



 



who



El comando who nos permite ver los usuarios que están usando el sistema, incluyendo la fecha en la que se conectaron al sistema.



codelearn@codelearn:~$ who
codelearn tty2 2015-02-27 11:51
codelearn :0 2015-02-27 08:59 (:0)
codelearn pts/0 2015-02-27 09:29 (:0)



Existe una versión alternativa, whoami, que nos muestra únicamente nuestra conexión.



codelearn@codelearn:~$ whoami
codelearn pts/0 2015-02-27 09:29 (:0)

---

## GNU/Linux V: Comandos relacionados con archivos y directorios
- **URL:** https://fun.codelearn.es/theory#course_20_gnu_linux_v_comandos_relacionados_con_archivos_y_directorios
- **Guardado:** 2026-12-17 12:36:29 UTC

La desaparición de nuestro mundo > Los confidentes secretos: TUX el Pingüino y GNU el Ñu > GNU/Linux IV: Comandos sencillos




Comandos sencillos (II)


uptime



Podemos ver cuánto tiempo hace que se ha iniciado el sistema en nuestro ordenador con el comando uptime. También obtendremos alguna información adicional, como por ejemplo la cantidad de usuarios que están usando el sistema o la carga promedio que tiene el procesador.



codelearn@codelearn:~$ uptime
12:28:13 up 3:29, 3 users, load average: 0,00, 0,04, 0,06



 



clear



El comando clear sirve para limpiar la pantalla.



codelearn@codelearn:~$ clear



 



echo



El comando echo muestra por pantalla todo lo que recibe por la línea de comandos.



codelearn@codelearn:~$ echo Hello
Hello



 



Comandos relacionados con archivos y directorios (I)


pwd



El comando pwd muestra la ruta de directorios en la que estamos situados en el momento de ejecutarlo.



codelearn@codelearn:~$ pwd
/home/codelearn



 



ls



El comando ls lista los archivos dentro de un determinado directorio.




Si ejecutamos el comando sin ninguna opción, listará los archivos del directorio actual. Si, en cambio, ejecutamos ls directorio, nos listará los archivos de este directorio.




Puede recibir varias opciones:





-l : Muestra mucha más información sobre los archivos, como por ejemplo el usuario y el grupo al que pertenece, el tamaño, los permisos, etc.



-a : Muestra todos los archivos, incluyendo los ocultos.



-t : Ordena los archivos mostrados por fecha de modificación.






Estas opciones pueden combinarse usando un solo símbolo '-', como por ejemplo, ls -lat.



codelearn@codelearn:~$ ls
app minecraft share file.txt

---

## GNU/Linux VI: Más comandos relacionados con archivos y directorios
- **URL:** https://fun.codelearn.es/theory#course_20_gnu_linux_vi_m_s_comandos_relacionados_con_archivos_y_direct
- **Guardado:** 2026-12-17 12:36:29 UTC

La desaparición de nuestro mundo > Los confidentes secretos: TUX el Pingüino y GNU el Ñu > GNU/Linux V: Comandos relacionados con archivos y directorios




Comandos relacionados con archivos y directorios (II)


cp



El comando cp utiliza para copiar archivos.




Si escribimos cp origen destino, copiaremos el archivo origen con el nombre destino. Podemos tener más de un archivo origen, pero siempre un solo destino.




El origen y el destino pueden ser archivos o directorios.



codelearn@codelearn:~$ ls
file1.txt
codelearn@codelearn:~$ cp file1.txt copy1.txt
codelearn@codelearn:~$ ls
file1.txt copy1.tx



 



mv



El comando mv se utiliza para mover archivos de una ubicación a otra, o para cambiar el nombre de los ficheros.




Si escribimos mv origen destino, moveremos el archivo origen a la ubicación destino, cambiando también su nombre en el proceso.




Podemos tener más de un archivo origen, pero siempre un solo destino.




El origen y el destino pueden ser archivos o directorios.



codelearn@codelearn:~$ ls
file1.txt
codelearn@codelearn:~$ mv file1.txt newfile.txt
codelearn@codelearn:~$ ls
newfile.txt



 



Comandos relacionados con archivos y directorios (III)


rm



Para eliminar archivos usamos el comando rm. Se debe usar con cuidado, pues una vez borrado un archivo no hay ninguna manera de recuperarlo.




Si queremos que rm nos pregunte si queremos o no borrar un archivo, debemos usar la opción -y, mientras que si queremos que no nos lo pregunte debemos usar la opción -f.



codelearn@codelearn:~$ ls
file1.txt file2.txt
codelearn@codelearn:~$ rm file1.txt
codelearn@codelearn:~$ ls
file2.txt



 



Ruta:Una ruta absoluta es una ruta escrita respecto a la raíz del sistema (/). Una ruta relativa es una ruta escrita a partir de nuestra ubicación actual.



 



mkdir



El comando mkdir permite crear directorios.




Para usarlo escribiremos mkdir directorio, donde el directorio puede ser una ruta absoluta o una ruta relativa.



codelearn@codelearn:~$ ls
file1.txt
codelearn@codelearn:~$ mkdir test
codelearn@codelearn:~$ ls
file1.txt test

---

## GNU/Linux VII: Aún más comandos relacionados con archivos y directorios
- **URL:** https://fun.codelearn.es/theory#course_20_gnu_linux_vii_a_n_m_s_comandos_relacionados_con_archivos_y_d
- **Guardado:** 2026-12-17 12:36:29 UTC

La desaparición de nuestro mundo > Los confidentes secretos: TUX el Pingüino y GNU el Ñu > GNU/Linux VI: Más comandos relacionados con archivos y directorios




Comandos relacionados con archivos y directorios (IV)


rmdir



Para eliminar directorios usamos el comando rmdir. Se debe usar con cuidado, pues una vez borrado un directorio no hay ninguna manera de recuperarlo.




Este comando sólo funcionará si el directorio está vacío. En caso contrario, se deberán borrar primero los archivos, para luego borrar el directorio.



codelearn@codelearn:~$ ls
file1.txt test
codelearn@codelearn:~$ rmdir test
codelearn@codelearn:~$ ls
file1.txt



 



Directorio home: Otra manera de ir directamente al directorio personal del usuario (home) es utilizar cd ~, ya que el símbolo ~ identifica el directorio de cada usuario.



cd



El comando cd permite cambiar nuestra ubicación del árbol de directorios del sistema.




Por ejemplo, cd / nos lleva al directorio raíz del sistema. Para cambiar a otro directorio dentro del árbol, podemos usar cd directorio, donde el directorio puede ser una ruta absoluta o una ruta relativa hasta el directorio.




Usado sin ningún parámetro, cd nos lleva hasta el directorio personal del usuario (hombre).




Para cambiar el directorio padre (el anterior al que nos encontramos), usamos cd .. (cuidado: no olvidar el espacio!).



codelearn@codelearn:~$ ls
file1.txt test
codelearn@codelearn:~$ cd test/
codelearn@codelearn:~$ ls




 



Comandos relacionados con archivos y directorios (V)


du



El pedido du nos muestra el espacio de disco que ocupan todos los directorios a partir del directorio actual. El número de la primera columna es el espacio ocupado por el directorio y está expresado en kb.




Existen las siguientes opciones:





du -s, muestra únicamente el total.



du -a, muestra lo que ocupan los archivos, además de los directorios.



du -h, muestra el listado en formato más entendible (human readable).



du file, nos dice cuando ocupa el archivo solicitado.





codelearn@codelearn:~$ ls
file1.txt test
codelearn@codelearn:~$ du -a -h
124k file1.txt
2,7



 



find



El comando find permite encontrar archivos, usando diversas técnicas. En principio se le pasa como parámetro únicamente una ruta, el comando buscará todos los archivos y directorios que se encuentren a partir de esta ruta.




Usando otros parámetros es posible buscar los archivos por varios criterios. Entre otros, por ejemplo:





find -name “hello.txt”, encuentra todos los archivos llamados hello.txt que se encuentren a partir del directorio actual.



find . -size 50k, busca los archivos que ocupan 50 kilobytes a partir del directorio actual.



find /home/user -empty, encuentra todos los archivos que se encuentran vacíos, a partir del directorio /home/user.





codelearn@codelearn:~$ ls
file1.txt test
codelearn@codelearn:~$ find . -name "file1.txt"
file1.txt

---

## GNU/LInux VIII: Comandos relacionados con procesos
- **URL:** https://fun.codelearn.es/theory#course_20_gnu_linux_viii_comandos_relacionados_con_procesos
- **Guardado:** 2026-12-17 12:36:29 UTC

La desaparición de nuestro mundo > Los confidentes secretos: TUX el Pingüino y GNU el Ñu > GNU/Linux VII: Aún más comandos relacionados con archivos y directorios
            
            
              
                
  
  
  
  
  
    
  Comandos relacionados con archivos y directorios (VI)
cat
Ejecutando el comando cat file podremos ver el contenido del archivo.
codelearn@codelearn:~$ lsfile1.txt provacodelearn@codelearn:~$ cat file1.txthellohow are you
 
wc
El comando wc file se utiliza para contar la cantidad de líneas, palabras y letras que tiene un archivo.
codelearn@codelearn:~$ lsfile1.txt provacodelearn@codelearn:~$ wc file1.txt2 4 17 file1.txt
 
Comandos relacionados con procesos (I)
Cada aplicación que se ejecuta dentro de un sistema GNU / Linux es un proceso. Algunos procesos están ejecutándose sin que nosotros lo sepamos. Otros procesos comienzan a ejecutarse cuando nosotros lo indicamos.
Cada proceso que se ejecuta dentro de nuestro ordenador tiene un número que lo identifica, llamado Process ID (PID). Este número será el que tendremos que utilizar para referirnos a este proceso con otros comandos.
 
top
El comando top nos muestra algunos de los procesos que se están ejecutando, ordenados por el tiempo de procesador del ordenador que consumen. Muestra algunos datos adicionales de cada proceso, por ejemplo, en la primera columna, podemos observar el PID de cada uno de ellos.
Además, muestra otros datos sobre el uso que se le está dando la máquina.
Para salir, pulsamos la letra q.
codelearn@codelearn:~$ topProcesses: 128 total, 2 running, 1 stuck, 125 sleeping, 748 threads 11:56:19Load Avg: 1.12, 0.98, 0.90 CPU usage: 9,3% user, 8,14% sys, 82.81% idleSharedLibs: 53M resident, 0B data, 10M linkedit.MemRegions: 63614 total, 1842M resident, 40M private, 431M shared.PhysMem: 1241M wired, 1731M active, 948M inactive, 3920M used, 174M free.VM: 310G vsize, 1283M framework vsize, 66031866(73) pageins, 89592222(0) pageoutsNetworks: packets: 62150261/65G in, 3958461/12G out.Disks: 12567862/290G read, 14251909/328G written.PID COMMAND %CPY TIME #TQ #WQ #POR #MREGS RPRVT RSHRD RSIZE77730 taskgated 0.0 00:18.19 2 1 37 55 3184K 3836K 3584K74542 airportd 0.0 01:24.63 4 4 72 62 2772K 3208K 3740K67960 geod 0.0 00:05.16 3 1 77 77 452K 1584K 504K

---

## GNU/LInux IX: Shell
- **URL:** https://fun.codelearn.es/theory#course_20_gnu_linux_ix_shell
- **Guardado:** 2026-12-17 12:36:30 UTC

La desaparición de nuestro mundo > Los confidentes secretos: TUX el Pingüino y GNU el Ñu > GNU/LInux VIII: Comandos relacionados con procesos




Comandos relacionados con procesos (II)


ps



El comando ps muestra la lista de procesos que se están ejecutando en el ordenador. En particular, resulta interesante la salida de ps ax, que nos muestra todos los procesos, tanto los de nuestro usuario como los de los otros e incluso los procesos que no tienen usuario.




La primera columna de la salida de ps también contiene el PID del proceso.



codelearn@codelearn:~$ ps
PID TTY TIME CMD
20804 ttys000 0:00.19 -bash



 



Ctrl + Z



La combinación de teclas Ctrl + Z sirve para suspender una tarea durante su ejecución.




Por ejemplo, si estamos ejecutando el proceso top y pulsamos Ctrl + Z, se suspenderá la ejecución de top y volveremos a obtener la línea de comandos. Antes de retornar a la línea de comandos pero, nos indicará cuál es el número de trabajo del proceso que hemos suspendido.




 



Ctrl + C



La combinación de teclas Ctrl + C sirve para detener una tarea durante su ejecución.




 



kill



Este comando sirve para interrumpir la ejecución de un determinado proceso. El comando envía una señal al proceso por el que (normalmente) se cierra.




Podemos ejecutarlo teniendo en cuenta el PID del proceso (por ejemplo, kill -9 1234) o bien teniendo en cuenta el número de trabajo (por ejemplo, kill -9 %2).



codelearn@codelearn:~$ ps
PID TTY TIME CMD
20804 ttys000 0:00.19 -bash
20937 ttys000 0.00.01 emacs
codelearn@codelearn:~$ kill -9 20937
[2]+ Killed: 9 emac



 



Comandos relacionados con la obtención de información (I)



En GNU / Linux existen muchos documentos de ayuda, manuales y HOWTOs, que están pensados para que cualquier persona pueda encontrar información sobre lo que está buscando.




A continuación veremos algunas comandos para obtener más información desde el terminal.





 



man



Un comando muy importante es man. Este comando nos mostrará las hojas del manual del programa que queremos buscar. Por ejemplo, man date nos mostrará el manual asociado al comando date, donde se nos explicará que hace el comando y cómo podemos usarlo.




Nos podemos mover dentro de las páginas del manual usando la barra espaciadora, Enter y los cursores. Para salir, utilizaremos la q.




 



info



El comando info es muy similar a man. Las páginas que nos muestra este comando suelen tener una mayor cantidad de información sobre la aplicación que estamos consultando.




Por ejemplo, info sh-utils, contiene información detallada sobre algunas de las utilidades del intérprete de comandos (shell).




 



help



Algunas de los comandos forman parte del núcleo interno del intérprete de comandos y, por esta razón, no tienen una página propia del manual que las explique.




Para saber de qué manera usar estos comandos, usamos el comando help. La ayuda que nos da este comando es más sintética que la de man.




 



Archivos con información



Dentro del directorio /usr/share/doc, encontramos una gran cantidad de documentos que tratan las diferentes aplicaciones que tenemos instaladas en nuestro sistema.




En particular, el director /usr/share/doc/HOWTO, contiene artículos sobre cómo hacer determinadas cosas dentro de nuestro sistema.

---

## GNU/Linux X: Shell (metacaracteres)
- **URL:** https://fun.codelearn.es/theory#course_20_gnu_linux_x_shell_metacaracteres
- **Guardado:** 2026-12-17 12:36:30 UTC

La desaparición de nuestro mundo > Los confidentes secretos: TUX el Pingüino y GNU el Ñu > GNU/LInux IX: Shell
            
            
              
                
  
  
  
  
  
    
  Shell
El Shell es el intérprete de comandos. A GNU / Linux existen varios shell que se usan habitualmente:
 
sh
Es el shell por excelencia. Fue escrito por Steven Bourne y por eso se la suele llamar el Bourne Shell, y es suficientemente básico para que funcione en todas las plataformas. 
csh
Un shell algo mejor respecto al sh. Recibe su nombre del lenguaje de programación C. Al escribir scripts en este shell puede usarse una sintaxis similar a la de C.
 
ksh
El ksh (Korn Shell) incluye un historial de comandos y está basado en sh, pero con algunos añadidos básicos para hacerlo más amigable.
 
bash
Uno de los shell más avanzados es bash. El nombre significa Bourne Again Shell y suele ser el shell predeterminado de las distribuciones. Ofrece las mismas opciones que el csh pero incluye funciones avanzadas tanto para el usuario como para el programador.
En particular, podremos acceder a un historial de los comandos ejecutados, que se conserva incluso al pasar de una sesión a otra, usando los cursores. Además, completa los nombres de los comandos y archivos automáticamente, al pulsar la tecla TAB.
 
 
Metacaracteres (I)
Además de ejecutar los comandos que nosotros le indicamos, el shell interpreta ciertos caracteres especiales: estos caracteres se denominan METACARACTERES.
Cuando nosotros usamos algún metacarácter, los comandos no lo reciben, sino que el shell lo reemplaza por lo que le corresponda y le pasa al comando ejecutando el resultado de este reemplazo. Esto es lo que se entiende por interpretar: reemplazar el carácter por otro carácter o por una cadena de caracteres, según corresponda.
 
 
Metacaracteres relacionados con archivos
*
Cuando el shell encuentra un *, lo reemplaza por una lista de los archivos que concuerdan con la expresión indicada. Por ejemplo,
codelearn@codelearn:~$ ls *
nos mostrará todos los archivos del directorio.
codelearn@codelearn:~$ ls a*
nos mostrará todos los archivos del directorio que empiezen  por a.
codelearn@codelearn:~$ ls *o
nos mostrará todos los archivos del directorio que acaben por o.
codelearn@codelearn:~$ ls /usr/local/*
nos mostrará todos los archivos que estén en el directorio /usr/local/.
En caso de que no hubiera ningún archivo que coincidiera con la expresión, generalmente, nos mostrará la expresión que hayamos escrito.
 
 
?
Al encontrar un ? el shell lo reemplaza por cualquier otro carácter. Es decir, la expresión que escribimos se reemplazará para todos los archivos que en aquella posición tengan cualquier carácter y que en el resto de la cadena tengan lo que hemos escrito.Por ejemplo,
 
codelearn@codelearn:~$ ls ?ola
podría mostrar los archivos como hola, sola, mola.
codelearn@codelearn:~$ ls a??a
podría mostrar archivos como alla, arca, asia.
Como ocurría con *, si ningún fichero concuerda con el patrón, generalmente, nos mostrará la misma expresión que hemos escrito.

---

## GNU/Linux XI: Shell (más metacaracteres)
- **URL:** https://fun.codelearn.es/theory#course_20_gnu_linux_xi_shell_m_s_metacaracteres
- **Guardado:** 2026-12-17 12:36:30 UTC

La desaparición de nuestro mundo > Los confidentes secretos: TUX el Pingüino y GNU el Ñu > GNU/Linux X: Shell (metacaracteres)




Shell: metacaracteres (II)


Metacaracteres relacionados con archivos


[ ]



Cerrados por corchetes, podemos escribir un rango de caracteres con los que queremos que shell concuerde.




Por ejemplo,



codelearn@codelearn:~$ ls [af] *



nos mostrará todos los archivos que comienzan con a o con f.




Podemos además especificar un rango de caracteres, con un guión en medio. Por ejemplo, a-z (letras minúsculas), 0-9 (números), etc.y combinarlos con caracteres individuales siempre que no sea ambigua la interpretación (¡cuidado! Hay que considerar la concordancia con el carácter -).




Por ejemplo, podemos querer sólo los archivos que comienzan con números seguidos de un -. En este caso escribiríamos ls [0-9] - * o ls [0-9] [0-9] - *, si comienzan con dos números seguidos de un -.




 




 



[^ ]



Cuando al principio de la cadena que está cerrada por los corchetes encontramos el carácter ^, estamos indicando que deben coincidir todos los caracteres que no se encuentren en el rango.




Por ejemplo,



codelearn@codelearn:~$ ls [^0 - 9]*



nos mostrará todos los archivos que no empiezan con un número.




 



Metacaracteres relacionados con comandos




Ejecutar un comando es tan sencillo como escribir el comando y pulsar ENTER. Sin embargo, utilizando algunos de los metacaracteres de shell podemos combinar los comandos entre sí y obtener resultados mucho más potentes:



;



el; es un separador de comandos. Nos permite ejecutar un comando a continuación de otra, equivalente a lo que pasaría si ejecutáramos primero uno y, al terminar, ejecutáramos el siguiente.




 



( )



Los paréntesis sirven para cerrar grupos de comandos y tratarlos como si fueran uno solo.




 



&



El & envía el comando a background, esto quiere decir que nos devuelve la línea de comandos inmediatamente después de pulsar Enter, mientras que el comando sigue ejecutándose en segundo plano.




Para ver un ejemplo, usaremos el comando sleep, un comando simple que espera una determinada cantidad de segundos. Por ejemplo, sleep 5, espera 5 segundos antes de volver a la línea de comandos.




Ahora si usamos &, por ejemplo, (sleep 20; echo Hola) &. En escribirlo nos mostrará el PID del comando que estamos ejecutando y nos devolverá el shell; 20 segundos después, veremos aparecer "Hola" en nuestra línea de comandos.

---

## GNU/Linux XII: Gestión de archivos
- **URL:** https://fun.codelearn.es/theory#course_20_gnu_linux_xii_gesti_n_de_archivos
- **Guardado:** 2026-12-17 12:36:30 UTC

La desaparición de nuestro mundo > Los confidentes secretos: TUX el Pingüino y GNU el Ñu > GNU/Linux XI: Shell (más metacaracteres)




Shell: metacaracteres (IV)


Otros metacaracteres


'...'



Al encontrar una cadena cerrada entre ' ', el shell tomará el contenido de la cadena literalmente, es decir, sin interpretar los metacaracteres contenidos en ella.




Por ejemplo,



codelearn@codelearn:~$ echo '* ?* [A-Z-]*'



nos mostrará * ?* [A-Z-]*




Hay que notar que si no cerramos las comillas y pulsamos ENTER, el shell nos mostrará una línea en blanco esperando que continuemos introduciendo el comando, hasta que cerremos las comillas.




 



\



Usamos \ para escapar el siguiente carácter. Escapar significa que el shell no lo interpretará como un metacarácter.




Por ejemplo,



codelearn@codelearn:~$ echo \*



nos mostrará un *




 



#



El # es el señalador de comentario. Si el shell encuentra un # al principio de una palabra, descartará todos los caracteres hasta el final de la línea.




Por ejemplo,



codelearn@codelearn:~$ echo 3.1416 # Pi with error



nos mostrará únicamente 3.1416





Entrada y Salida



GNU / Linux tiene una amplia gestión de entrada y salida, es una de las características principales que nos permite combinar pequeñas herramientas para obtener resultados más complejos.




La mayoría de los comandos que escribimos tienen una entrada estándar, una salida estándar y una salida para errores estándar, Las denominamos stdin, stdout y stderr respectivamente.




La entrada estándar predeterminada es el teclado, mientras que la salida estándar y la salida estándar para errores es, por omisión, la pantalla.




Un comando genérico lee datos de la entrada estándar, las procesa de alguna manera y luego emite el resultado por la salida estándar. En caso de que durante el proceso ocurriera algún error, se emitiría un aviso de este error por la salida de errores.




El shell se encargará de relacionar estos tres, la cual no impide que un determinado programa gestione su entrada y su salida de una manera diferente.




 




 



>



El carácter > nos permite direccionar la salida estándar de un comando a un archivo. De modo que ps x > processes.txt guardará en el archivo processes.txt la salida del comando ps.




 



<



El carácter < nos permite direccionar la entrada estándar de un comando desde un archivo. Por ejemplo, el comando mail nos sirve para enviar mensajes a otros usuarios. Si escribimos mail user < file, enviará un mensaje con el contenido del file al usuario user.




 



>>



Usar un >> en lugar de un > nos permite direccionar la salida estándar a un archivo, sin sobrescribirlo, sino que agrega los datos que nosotros queramos al final. Si ahora escribimos ps ax >> processes.txt, tendremos el listado de procesos dos veces en un mismo archivo.




 



2>



Utilizar 2> nos permite redirigir la salida de errores en un archivo. Por ejemplo, si ejecutamos ls ugly-fle 2> text.txt, el error de ls indicándonos que el ugly-file no existe se almacenará en el archivo text.txt.




 



| (pipe)




Para relacionar la salida estándar de un comando con la entrada estándar de otro comando, usamos el carácter |. Por ejemplo, podemos relacionar la salida de ls con la entrada de wc. Escribiendo ls | wc, la salida de este comando será la cantidad de líneas, palabras y caracteres que ha producido ls.




Este comando recibe el nombre de pipe, que en inglés significa tubería. Es decir que es un comando que entuba la salida de un comando con la entrada de otro.



¡ERROR! Es necesario tener en cuenta que un comando no puede usar como entrada y salida un mismo archivo. Por ejemplo, al ejecutar cat file > file el intérprete de comandos nos indicará que esto no es posible.

---

## GNU/Linux XIII: Más sobre gestión de archivos
- **URL:** https://fun.codelearn.es/theory#course_20_gnu_linux_xiii_m_s_sobre_gesti_n_de_archivos
- **Guardado:** 2026-12-17 12:36:30 UTC

La desaparición de nuestro mundo > Los confidentes secretos: TUX el Pingüino y GNU el Ñu > GNU/Linux XII: Gestión de archivos
            
            
              
                
  
  
  
  
  
    
  Gestión de archivos (I)
Una de las características de GNU / Linux es que todo es un archivo. Esto no es una simplificación: el sistema representa los dispositivos (disco rígido, placa de sonido, CD, DVD, conexiones de red, etc.) que están conectados a él como archivos.
Estos archivos se encuentran ubicados a partir del directorio raíz (/), a partir del cual se abre un árbol de directorios. Si escribimos ls /, veremos los directorios que se abren desde la raíz.
Una de las ventajas de la gestión de archivos de GNU / Linux es que los usuarios no necesitan saber dónde está cada directorio. Cuando hacemos ls /, puede suceder que algunos directorios se encuentren en el disco rígido del PC, otros se encuentren en un servidor de la red, otros en algún otro servidor y nosotros ni nos damos cuenta.
Identificamos con el nombre de file-system a una estructura jerárquica de directorios y ficheros. Es decir, una determinada colección de archivos. En un solo sistema GNU / Linux pueden estar montados varios file-systems diferentes. Es decir, un solo sistema GNU / Linux puede agrupar los archivos que están almacenados en diferentes particiones de un disco rígido, en un USB, etc.
El árbol de directorios que vemos desde el directorio raíz es la forma en la que organizamos los archivos, no necesariamente el lugar donde los archivos están ubicados físicamente.
Existen diferentes maneras de ordenar la información dentro de los directorios. A continuación veremos un orden básico que la mayoría de las distribuciones siguen.
 
/bin
Contiene los archivos ejecutables básicos del sistema. Muchas de estos comandos ya los hemos usado o los usaremos en un futuro. Así pues, podemos encontrar algunas de los comandos de shell que ya se han mencionado.
 
/dev
Contiene los archivos que representan dispositivos. Los archivos que se encuentran en este directorio están relacionados con periféricos de la máquina. Por ejemplo, /dev/hda representa al primer disco duro IDE, /dev/hda1 representa la primera partición del primer disco duro IDE, /dev/tty representa la consola actual que se está usando, etc. Así, echo hello > /dev/tty nos mostrará la misma salida que un simple echo hola.Un dispositivo curioso es /dev/null. Se trata de un dispositivo que borra todo lo que se mueva a él, como si se tratara de un agujero negro. Otro dispositivo interesante es /dev/random, que nos muestra "basura random", es decir, cualquier tipo de caracteres, generados al azar según los procesos que se estén ejecutando en la máquina y la entrada de la usuario.
 
/etc
Contiene los archivos de configuración del sistema y de muchos de los programas instalados en el sistema. Además, contiene los scripts de inicio que se ejecutan cuando arranca la máquina. Generalmente los archivos que se encuentran en este directorio pueden ser editados sólo por el administrador de la máquina.
 
/home
En este directorio se encuentran los directorios principales de los usuarios. En ellos los usuarios tienen permisos de lectura, escritura y ejecución, según deseen.
 
/lib
Contiene las librerías necesarias para ejecutar los comandos que se encuentran en /bin y /sbin. Las librerías son rutinas que los programas usan frecuentemente y pueden ser compartidas por varios programas al mismo tiempo.
Esto se debe a que las librerías no están incluidas dentro de los programas, a fin de que sea sencillo reutilizarlas y aprovechar mejor el espacio.
 
 
/sbin
Este directorio contiene programas ejecutables. Estos son mayoritariamente herramientas administrativas, que sólo están (o deberían estar) disponibles para el usuario root.
 
/usr
Contiene archivos que serán usados una vez que el sistema ya esté en funcionamiento y no son imprescindibles para el sistema.
Por dentro se subdivide nuevamente en un árbol muy parecido al del directorio raíz en el que se puede encontrar, entre otros, directorios como src (donde se suelen guardar los archivos con el código fuente del sistema), games (donde hay juegos), X11R6 (que contiene el sistema X), share (que contiene archivos a los que pueden acceder todos los programas y todos los usuarios).

---

## GNU/Linux XIV: Más aún sobre gestión de archivos
- **URL:** https://fun.codelearn.es/theory#course_20_gnu_linux_xiv_m_s_a_n_sobre_gesti_n_de_archivos
- **Guardado:** 2026-12-17 12:36:30 UTC

La desaparición de nuestro mundo > Los confidentes secretos: TUX el Pingüino y GNU el Ñu > GNU/Linux XIII: Más sobre gestión de archivos




Gestión de archivos (II)



El contenido de un fichero común no es más que una sucesión de bytes, pero lo que resulta interesante es saber cómo se encuentra la información almacenada en el mismo y como se accede a ella.
 



Inodes



Un inode contiene el tamaño de un fichero, las tres fechas relacionadas con el fichero (modificación del contenido, acceso al contenido y modificación del inode), los permisos, el propietario, el grupo, el número de enlaces (links) e información sobre dónde se encuentran físicamente los datos (los bytes) del archivo en el disco.




¡Hay que fijarse en que el nombre del archivo no se encuentra en el inode!




De esta forma un directorio es simplemente un archivo que contiene una lista de números de inodes y nombres de archivo.




 



Links



Dentro del inode almacena el número de enlaces del archivo. Un enlace es una entrada en un directorio.




Un archivo puede tener muchos enlaces. Esto significa que dos ficheros con nombre diferente pueden apuntar a un mismo inode y, por tanto, tener el mismo contenido. Son el mismo fichero con nombres diferentes.




Es importante recalcar que una vez creado el enlace, es imposible decir cuál es el nuevo archivo y cual es el que ya estaba creado. Si borramos uno de estos archivos, no se borrará el contenido del archivo, sino únicamente la entrada del directorio, y se decrementará la cantidad de enlaces en el inode. Solo se eliminará el contenido del archivo cuando el número de enlaces llegue a cero.




Este tipo de enlaces se llaman hard links. Existe otro tipo de enlace llamados soft links o también sym links (Symbolic Links). Estos enlaces no comparten el inode del otro fichero, ni aumentan la cantidad de enlaces que tiene el otro archivo, porque se trata únicamente de un puntero a otro archivo, que se puede encontrar en cualquier parte del sistema de ficheros. Es muy similar al Acceso Directo de los sistemas Windows.




 




 



ln



El comando ln nos permite crear tanto hard links como soft links.




Para crear un hard link tendremos que escribir



codelearn@codelearn:~$ ln old new



De tal manera que new estará asignado al mismo inode al que ya estaba asignado old. Si escribimos ls -li en el directorio actual, podemos ver el número de inode en la primera columna y el número de links en la tercera columna. Veremos que tanto old como new tienen el mismo número de inodes y links.




Para crear un soft link usaremos



codelearn@codelearn:~$ ln -s old new



En este caso, al escribir el comando ls -li veremos que nuevo tiene un inodo diferente a viejo y que en el nombre aparece la ruta a la que apunta.




 



Permisos y grupos



Todos los archivos en GNU / Linux tienen un propietario y un grupo. Para ver el propietario y el grupo, podemos escribir



codelearn@codelearn:~$ ls -l



De la información que se muestra, la tercera columna es el usuario y la cuarta el grupo.




Si analizamos la primera columna, vemos lo siguiente:





El primer carácter nos indica qué tipo de archivo es. Si hay una 'd' es un directorio, si hay una 'l' es un soft link y si hay un '-' se trata de un archivo común.


Los siguientes tres caracteres indican los permisos que tiene el archivo para su propietario. La primera columna indica permiso de lectura y puede tener una 'r' si está habilitado el permiso o '-' si no lo está. La segunda columna indica permiso de escritura y puede tener una 'w' si está habilitado o un '-' si no lo está. La tercera columna indica permiso de ejecución y puede tener una 'x' si está habilitado o un '-' si no lo está.


Los otros tres caracteres son los permisos para el grupo y, los últimos tres, son los permisos para el resto de los usuarios.





En el caso de los directorios, el permiso de lectura significa que se puede listar el contenido del directorio, el permiso de escritura significa que se pueden crear y borrar archivos en el directorio y el permiso de ejecución significa que se pueden buscar archivos, usar pedidos como cd, etc.

---

## Comandos, Ficheros y Directorios
- **URL:** https://fun.codelearn.es/theory#course_20_comandos_ficheros_y_directorios
- **Guardado:** 2026-12-17 12:36:30 UTC

La desaparición de nuestro mundo > Los confidentes secretos: TUX el Pingüino y GNU el Ñu > GNU/Linux XIV: Más aún sobre gestión de archivos




Gestión de archivos (III)


chmod



Para cambiar los permisos de un archivo usamos el comando chmod. Sólo el propietario de un archivo (o el administrador del sistema) puede cambiar los permisos de un archivo.




Aunque no tenga ninguno de los permisos explicados, el propietario de un archivo siempre tiene permiso para cambiar los permisos de un archivo.




Existen dos maneras de usar este comando: podemos sumar o restar permisos a los que ya tiene el archivo, o bien configurar todos los permisos a la vez.




Si queremos sumar o restar determinados permisos, usaremos la siguiente sintaxis:




chmod quién+qué file





Dónde quién puede ser: u (usuario propietario), g (grupo), o (otros), o bien a (todos). Y qué puede ser: r (lectura), w (escritura) o x (ejecución). Los permisos que no se añadan y no se saquen se mantendrán como estaban.




Así, si escribimos:



codelearn@codelearn:~$ chmod u+r file



Estamos agregando permisos de lectura al usuario para el archivo. En cambio si escribimos:



codelearn@codelearn:~$ chmod a+x, go-w file



Lo que estamos haciendo es añadir permisos de ejecución a todos los usuarios y quitando el de escritura a todos los que no sean propietario.




Si deseamos cambiar los permisos de un directorio, de manera recursiva (es decir, para todos los archivos), podemos usar la opción -R.



Más rápido? Existe una manera más rápida, pero también algo más complicada, para cambiar los permisos. Consideramos r = 4, w = 2 y x = 1. El valor del permiso que queremos asignar será la suma de los permisos. Y, además, se han de escribir para el usuario, el grupo y otros.Por ejemplo,



 



codelearn@codelearn:~$ chmod 644 fitxer

Asigna permisos de lectura y escritura (4 + 2) para el usuario, y sólo de lectura (4) para el grupo y los demás.



 



codelearn@codelearn:~$ chmod 755 fitxer

Asigna permisos de lectura, escritura y ejecución (4 + 2 + 1) al usuario, y de lectura y ejecución (4 + 1) al grupo y los otros.


groups



Un usuario puede pertenecer a varios grupos. Para ver a qué grupos pertenece un usuario, podemos usar el comando groups.



codelearn@codelearn:~$ groups


 


chgrp



El comando chgrp permite cambiar el grupo de un archivo. Escribimos



codelearn@codelearn:~$ chgrp newgroup file



y el archivo habrá cambiado al nuevo grupo.




Cabe destacar que sólo podemos cambiar el grupo a otro grupo al que también pertenecemos. Para hacerlo recursivamente podemos añadir la opción -R.




 



chown



Este comando sólo lo puede ejecutar el superusuario (root) y permite cambiar el propietario de un archivo.




Para usar el comando escribimos



codelearn@codelearn:~$ chown usuari:grup fitxer



Para hacerlo recursivamente podemos añadir la opción -R.

---

## El Editor VI I
- **URL:** https://fun.codelearn.es/theory#course_20_el_editor_vi_i
- **Guardado:** 2026-12-17 12:36:30 UTC

La desaparición de nuestro mundo > Los confidentes secretos: TUX el Pingüino y GNU el Ñu > Comandos, Ficheros y Directorios




Comandos relacionados con archivos y directorios


head



El comando head muestra por la línea de comandos las 10 primeras líneas de un archivo. Podemos usar el parámetro -n para especificar el número de líneas a mostrar.



codelearn@codelearn:~$ head -n3 foo.txt
línea1
línea2
línea3



 



tail



El comando tail muestra por la línea de comandos las 10 últimas líneas de un archivo. Podemos usar el parámetro -n para especificar el número de líneas a mostrar.



codelearn@codelearn:~$ tail -n3 foo.txt
línea98
línea99
línea100

---

## El Editor VI II
- **URL:** https://fun.codelearn.es/theory#course_20_el_editor_vi_ii
- **Guardado:** 2026-12-17 12:36:30 UTC

La desaparición de nuestro mundo > ¿Y ahora? ¿Números romanos? El enigma del VI > El Editor VI I




Editor VI (I)


Iniciando el Editor Vi



Vi es un editor de texto para consola. Es el editor de texto tradicional de GNU / Linux y, en muchos sistemas, es el único disponible, de tal modo que es importante saber usarlo, aunque sólo sea básicamente.




El Editor VI permite al usaurios crear nuevos fichero o editar los ya existentes. El comando básico para iniciar el editor es



codelearn@codelearn:~$ vi filename



También podemos iniciar el editor sin indicar ningún nombre de archivo, pero entonces, cuando queramos guardar el trabajo que hayamos hecho, tendremos que indicarle a VI el nombre con el que queremos guardar el archivo.




La primera vez que iniciamos VI, veremos una pantalla el margen izquierdo de la que aparecerá llena con el carácter (~). Así es como se representan las líneas vacías.




En la parte inferior de la pantalla se mostrará el nombre del archivo (en caso de que hubiera hayamos dado uno) y su tamaño, de la siguiente manera:



"filename" 21 lines, 385 character



Si se trata de un archivo nuevo que aún no se ha guardado, VI lo indicará de la siguiente manera:



"newfile" [New file]



 



Como salir de VI



Ahora que ya sabemos como entrar a VI, hay también saber la manera de salir. Para poder salir del Editor VI es necesario que nos encontremos en el modo comando (recuerda que para entrar en el modo comando hay que pulsar la tecla ESC).




La orden para salir de VI es :q, es decir, que una vez nos encontramos en el modo comando, se deben pulsar los dos puntos, seguidos del carácter 'q', y terminar pulsando ENTER. Si el archivo ha sufrido alguna modificación, el editor nos avisará y no nos permitirá cerrarlo. Si queremos salir del editor sin que aparezca este mensaje de aviso, el pedido para salir es :q!.




Naturalmente sin embargo, lo más habitual en un editor de texto es guardar los cambios que hayamos hecho. El comando para hacer esto es :w. También podemos combinar esta orden con la de salir, de la siguiente manera :wq. También podemos guardar los cambios en un fichero diferente, especificando su nombre justo después del comando :w (por ejemplo :w file2).




Otra manera de guardar los cambios y salir de VI es el comando zz. Cuando nos encontramos en el modo comando, escribimos zz; obtendremos el mismo resultado que con :wq.




 




 



Los dos modos de trabajo de Vi



El modo comando del Editor VI permite introducir comandos para manipular texto.




El modo edición hace que todo aquello que se escribe se incorpore al fichero.




Por defecto, el editor VI se inicia en el modo comando. Hay varias formas de pasar al modo edición. La más común consiste en pulsar la tecla a o i. Una vez nos encontramos en el modo inserción, podemos salir de él pulsando la tecla ESC. Podemos pulsar varias veces la tecla ESC seguidamente para estar seguros de que hemos salido del modo edición.




 



Cómo usar las funciones del modo comando



En el modo comando las órdenes siguen normalmente el siguiente esquema (las llaves significan que los parámetros son optativos):



[number] command [where]



La mayoría de las instrucciones constan de un solo carácter.




number es cualquier número que comience por un carácter entre 1 y 9. Por ejemplo, la instrucción x borra el carácter que se encuentre en el lugar del cursor. Si dentro del comando, se teclea 23x, se borrarán 23 caracteres.




Algunas órdenes usan un parámetro optativo [where], en el que se puede especificar cuántas líneas o en qué parte del documento afecta al orden. El parámetro donde puede ser también cualquier orden que mueva el cursor.




 



Comandos básicas




:e file -> abre el archivo file.


:q -> sale del programa, sólo si ya se han grabado los cambios.


:q! -> sale del programa sin grabar los cambios.


:w -> graba el archivo.


:w file -> graba el archivo con el nombre indicado en file.



:wq -> graba el archivo y después sale del programa.





 



Teclas de movimientos




0 -> Inicio de línea


b -> palabra anterior


h -> izquierda


k -> arriba


G -> final de fichero


$ -> final de línea


w -> próxima palabra



l -> derecha


j -> abajo





 



Números y movimiento: En la mayoría de estos comandos se les puede añadir un número al principio. El efecto de este número será el de multiplicar el resultado del comando por el número introducido. Por ejemplo, 10J hace que nos movamos 10 líneas hacia abajo. En el caso de G, el número que se añada antes puede ser el número de la línea al que deseamos ir. Por ejemplo, si queremos ir a la primera línea del archivo tenemos que escribir 1G.

---

## Shell scripts I: El primer shell script
- **URL:** https://fun.codelearn.es/theory#course_20_shell_scripts_i_el_primer_shell_script
- **Guardado:** 2026-12-17 12:36:30 UTC

La desaparición de nuestro mundo > ¿Y ahora? ¿Números romanos? El enigma del VI > El Editor VI II




Editor vi (III)


Control de pantalla




Ctrl - f -> Mueve una página adelante


Ctrl - b -> Mueve una página atrás


Ctrl - l -> Redibuja la pantalla


Ctrl - d -> Mueve media página adelante


Ctrl - u -> Mueve media página atrás





 



Algunos comandos sencillos en VI




a -> Incia el modo edición. Los caracteres pulsados se irán insertando detrás del cursor. Si se especifica una cifra, el texto que se haya insertado se repetirá este número de veces.


h -> Mover el cursor una posición hacia la izquierda.


i -> Incia el modo edición. Los caracteres pulsados se irán insertando encima del cursor. Si se especifica una cifra, el texto que se haya insertado se repetirá este número de veces.


j -> Mover el cursor una línea hacia abajo.


k -> Mover el cursor una línea hacia arriba.


l -> Mover el cursor una posición hacia la derecha.


r -> Sustituye el carácter sobre el que se encuentra el cursor. Debe especificar una cifra para sustituir un número determinado de caracteres.


u -> Deshace el último cambio realizado en el archivo. Si se pulsa uno de nuevo, se rehará el cambio.


x -> Borra el carácter que se encuentra bajo el cursor. Si se incluye una cifra, esta especifica el número de caracteres que se han de borrar, que serán aquellos que se encuentren detrás del cursor.




Números y texto: Muchas de estos comandos también aceptan un número que los preceda, de tal manera que se pueden seleccionar varios caracteres, palabras o líneas de una misma vez. Así, podríamos escribir 3x para cortar tres caracteres.




 



Cortar, copiar y pegar




d -> Esta instrucción borra texto del archivo. El comando puede ir precedido de una cifra y seguido de la indicación de un movimiento. Si se duplica el comando pulsando dd, se borrará la línea entera. Algunas opciones de aplicación del comando son:




d^ -> borra desde la posición del cursor hasta el comienzo de la línea.


d$ -> borra desde la posición del cursor hasta el final de la línea.


dw -> borra desde la posición del cursor hasta el final de la palabra.


3dd  -> borra tres líneas desde la posición del cursor hacia abajo.






p -> Los comandos para pegar son p y P. La única diferencia entre ellos es el lugar en que enganchan respecto del cursor. p pega el contenido del búfer general o específico detrás de la posición del cursor, mientras que P pega delante del cursor. Si una cifra antes del pedido pegar, el texto se pegará el número de veces que hayamos indicado.


y -> También existe el comando y (copiar) que funciona de forma similar al comando d, aunque no borra el texto.


yy -> copia la línea.





 



Como dar forma y verificar nuestro código



El editor VI tiene una serie de funciones que ayudan a los programadores a dar forma a sus códigos de forma pulcra. Existe una variable para determinar la tabulación que se da a los diferentes niveles del código. Por ejemplo, el comando para hacer que la tabulación tenga una anchura de 4 espacios es



:set sw=4



Los siguientes comandos sirven para marchar las tabulaciones de una línea o para sacarlas, y pueden modificarse con una cifra:





<< -> Quitar una tabulación hacia la izquierda.


>> -> Aplica una tabulación hacia la derecha.





El editor VI dispone también de una función muy útil para verificar que el código no hayan quedado paréntesis o llaves sin cerrar. El comando % buscará el paréntesis o clave izquierda correspondiente a un determinado signo de paréntesis o llave derecha, y viceversa. Podemos colocar el cursor en encima de un paréntesis o clave y pulsar % para que el cursor se mueva hasta el paréntesis o clave que le corresponde. Si hay un paréntesis o llave desapareado, VI emitirá una señal acústica para indicar que no se ha encontrado el símbolo correspondiente.

---

## Shell scripts II: Probando shell scripts
- **URL:** https://fun.codelearn.es/theory#course_20_shell_scripts_ii_probando_shell_scripts
- **Guardado:** 2026-12-17 12:36:30 UTC

La desaparición de nuestro mundo > La armadura de la cáscara: el poder de los shell scripts > Shell scripts I: El primer shell script




Shell scripts - básico (I)



Siempre que interactuamos con el shell estamos creando pequeños programas. Cuando estos pequeños programas los guardamos en un fichero para poderlos ejecutar después, los llamamos un "script". Estos scripts sirven, entre otras cosas, para llevar a cabo las tareas de automatización.




Los shell scripts son básicamente programas escritos en el lenguaje del shell, aunque, si se han de escribir más de varias decenas de líneas de script, es mejor recurrir a un lenguaje diferente del shell.




Normalmente los shell scripts se deben crear cuando es necesario combinar en una única acción una tarea rutinaria.




 



Primer script de shell



En primer lugar creamos un archivo que contenga el siguiente texto:



#!/bin/bash





who | wc -l




Esto lo podemos hacer usando el comando echo con la salida estándar redirigida a un fichero, o bien usando el editor VI o el editor nano. A este archivo le pondremos el nombre howmany.sh.




Para poder ejecutar este pequeño script, debemos usar el intérprete del shell. Hay dos formas de hacerlo:




- Podemos escribir en el terminal



codelearn@codelearn:~$ sh howmany



Lo que invocará el intérprete de shell llamado sh para que interprete nuestro script y la ejecute,




- El archivo no podemos ejecutarlo directamente, porque en crearlo debemos hacerlo como archivo de texto, y no tiene permisos de ejecución. Para que podamos ejecutarlo debemos añadirle el permiso:



codelearn@codelearn:~$ chmod +x howmany.sh



Una vez hemos añadido los permisos, nuestro archivo ha pasado a ser un ejecutable y se puede invocar como cualquier otro comando. Para invocarlo escribiremos:



codelearn@codelearn:~$ ./howmany.sh



 



La variable PATH



Nos puede llamar la atención el ./ que tenemos que escribir al principio del archivo para ejecutarlo. Esto simboliza el directorio actual. Lo que le estamos diciendo al sistema es que busque el archivo en el directorio actual. ¿Y por qué se debe hacer? Pues porque el directorio actual no está en la lista de los directorios en los que el shell búsqueda para encontrar un determinado comando.




Los directorios en los que el shell busca son /bin, /usr/bin y en algunos otros. Estos directorios donde se realiza la búsqueda están definidos en una variable llamada PATH.




Para poder ver el contenido de la variable PATH, podemos ejecutar desde la línea de comandos:



codelearn@codelearn:~$ echo $PATH



Es importante recalcar que la variable se denomina PATH pero para ver su contenido le añadimos el símbolo $ delante. Este símbolo es un metacarácter de shell y le dice a este que lo que viene a continuación es una variable.




 



Variables de entorno



Además de la variable PATH existen muchas otras variables. Algunas están determinadas por el sistema y otras por nosotros.




Llamamos entorno al conjunto de variables (como el PATH, el nombre de usuario, el directorio actual, el directorio principal, las preferencias de lenguaje, etc.) que determinan la consola que estamos usando en este momento. Podemos ver cuáles son las variables de nuestro entorno escribiendo:



codelearn@codelearn:~$ set



A estas variables de entorno, nosotros podemos añadir nuestras propias variables. Para ello podemos escribir: variable=valor. Y escribiendo echo $variable podremos ver el valor que le asignamos a la variable.




Al ejecutar un programa, este programa recibe una copia de nuestro entorno, donde algunas variables pueden mantenerse (variables exportadas) y otros pueden no estar allí. Un programa puede modificar las variables que tiene en su entorno, pero no las del entorno anterior. A su vez, dentro de este programa podemos ejecutar un nuevo programa, que tendrá su propio entorno, con sus propias variables.




Para hacer que los programas hereden las variables que nosotros definimos, existe un comando llamada export, que nos asegura que los programas que se ejecutan, reciban esta variable en su entorno.

---

## Shell scripts III: Comandos para filtrar
- **URL:** https://fun.codelearn.es/theory#course_20_shell_scripts_iii_comandos_para_filtrar
- **Guardado:** 2026-12-17 12:36:30 UTC

La desaparición de nuestro mundo > La armadura de la cáscara: el poder de los shell scripts > Shell scripts II: Probando shell scripts




Shell scripts - básico (III)


Variables de entorno: ejemplos


Prueba 1



Crea un script con el nombre script.sh que contenga:



#!/bin/bash





echo $variable




Dale permisos de ejecución al script con el comando



codelearn@codelearn:~$ chmod +x script.sh



Este script no mostrará nada, ya que la variable aún no se ha exportado. Para que el script muestre el valor de la variable debemos ejecutar, desde la línea de comandos,



codelearn@codelearn:~$ export variable
codelearn@codelearn:~$ ./script.sh



Al ejecutar el script de nuevo veremos el valor de la variable.




 



Prueba 2



Crea un script con el nombre script.sh que contenga:



#!/bin/bash





variable2=value2; export variable2




Dale permisos de ejecución al script con el comando



codelearn@codelearn:~$ chmod +x script.sh



Ejecutamos el script y, después, desde la línea de comandos escribimos



codelearn@codelearn:~$ ./script.sh
codelearn@codelearn:~$ echo variable2



Esto no nos mostrará nada, ya que como hemos dicho antes, no se puede modificar el entorno anterior.




 



Prueba 3




Crea un script con el nombre script.sh que contenga:



#!/bin/bash





cd /; echo $PWD; export PWD




Dale permisos de ejecución al script con el comando



codelearn@codelearn:~$ chmod +x script.sh



Ejecutamos el script y, después, desde la línea de comandos escribimos



codelearn@codelearn:~$ ./script.sh



Al ejecutar el script cabe notar que, por mucho que el echo nos haya mostrado que el cd había cambiado de directorio, al volver del script nos mantendremos en el directorio en el que estábamos al ejecutarlo.




 



Parámetros de los comandos



Cuando ejecutamos un comando puede suceder que necesite parámetros. En el caso de los scripts, los parámetros se encuentran en variables especiales que identificamos como $1, $2, $3, etc. El nombre de la variable nos indica la ubicación del parámetro.




Ver su funcionamiento en un script es muy sencillo:





Crea un script con el nombre script.sh que contenga:



#!/bin/bash





echo $1




Dale permisos de ejecución al script con el comando



codelearn@codelearn:~$ chmod +x script.sh



Ejecutamos el script y, después, desde la línea de comandos escribimos



codelearn@codelearn:~$ ./script.sh 23



Esto nos mostrará el parámetro que le hemos pasado al script al ejecutarlo.




Para tener el caso de un script un poco más útil, escribiremos un script que nos permita convertir rápidamente en ejecutables los próximos scripts que realicemos:




Crea un script con el nombre cx.sh que contenga:



#!/bin/bash





chmod +x $1




Dale permisos de ejecución al script con el comando



codelearn@codelearn:~$ chmod +x cx.sh



Ejecutamos el script y, después, desde la línea de comandos escribimos



codelearn@codelearn:~$ ./cx.sh script.sh



Ahora el archivo script.sh tiene permisos de ejecución.




Podemos mejorar este script, de tal manera que recibirá más parámetros y podrá hacer ejecutables más archivos a la vez. Así, podríamos escribir



chmod +x $1 $2 $3 …



Pero existe una manera más elegante y más eficiente de hacerlo



chmod +x $*



Al encontrar $*, la shell lo sustituirá por todos los parámetros que haya recibido el script.




Por último, veamos la relación entre las comillas dobles (“) y los parámetros. Supongamos que tenemos un script con el nombre salute.sh que contiene las líneas:



#!/bin/bash





echo “Good morning $1”




Al ejecutarlo de la siguiente manera obtendríamos:



codelearn@codelearn:~$ salute.sh Marrameu
Good Morning Marrame



Si en el ejemplo anterior hubiéramos usado comillas simples (‘), la salida del comando habría sido Good Morning $1, ya que dentro de las comillas simples el metacarácter $ no se interpreta.

---

## Shell scripts IV: Más pedidos útiles
- **URL:** https://fun.codelearn.es/theory#course_20_shell_scripts_iv_m_s_pedidos_tiles
- **Guardado:** 2026-12-17 12:36:30 UTC

La desaparición de nuestro mundo > La armadura de la cáscara: el poder de los shell scripts > Shell scripts III: Comandos para filtrar




Filtros - básicos (I)



Existen una gran variedad de programas que reciben una entrada, la procesan y emiten una salida. A estos programas los llamamos filtros. Estos son una parte fundamental del sistema ya que relacionando filtros simples se puede conseguir prácticamente cualquier cosa.




Entre estos filtros podemos encontrar:





cat -> para mostrar por pantalla la entrada.


grep, tail, head y cut -> para seleccionar una parte de la entrada.


less y more -> para paginar la entrada.


sort -> para ordenar la entrada.


tr -> para alterar la entrada en forma ordenada.


comm y diff -> para comparar dos entradas.


wc -> para contar la entrada





Vamos a ver en detalle algunos de estos comandos.




 



grep



Un comando muy útil que nos proporciona GNU / Linux es grep. Su función principal es imprimir por pantalla sólo las líneas que concuerden con un patrón que nosotros le indiquemos.




por ejemplo



codelearn@codelearn:~$ ls -l | grep file



Nos mostrará por pantalla todas las líneas del ls -l que concuerdan con file.




Algunas opciones de grep son:





-i (ignore case) que no tiene en cuenta mayúsculas y minúsculas



-n que muestre el número de línea dentro del archivo



-v que muestre las líneas que no concuerdan con la palabra insertada






 



tail



El comando tail nos permite ver las líneas finales de un fichero (las últimas 10 por defecto).




Para probar el pedido usaremos los logs (informes) del sistema, que se suelen guardar en /var/log. En particular usaremos /var/log/messages que es el archivo que contiene gran parte de los mensajes del sistema. podemos escribir



codelearn@codelearn:~$ tail /var/log/messages



Y comparar el resultado con la salida producida por



codelearn@codelearn:~$ cat /var/log/messages



Además, a tail podemos indicarle cuantas líneas queremos que nos muestre. Con la opción -20, por ejemplo, le estaríamos diciendo que queremos que nos muestre las últimas 20 líneas.




También podemos decirle que nos muestre el contenido del archivo a partir de una determinada línea, por ejemplo



codelearn@codelearn:~$ tail +5 fitxer



Nos mostrará el contenido del archivo desde la línea 5 en adelante.




 



head



Un comando similar a tail es head. Su comportamiento es muy similar, pero en lugar de mostrar las últimas líneas de la entrada, muestra las primeras.



codelearn@codelearn:~$ head /var/log/messages

---


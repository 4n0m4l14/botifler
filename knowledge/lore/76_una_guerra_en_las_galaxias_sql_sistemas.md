# Lore de la aventura: Una guerra en las galaxias (SQL/Sistemas) (id=76)

## Las Bases de Datos
- **URL:** https://fun.codelearn.es/theory#course_76_las_bases_de_datos
- **Guardado:** 2026-12-17 12:36:25 UTC

El retorno de los héroes > La Clase Karel > Teoría Java 31: Polimorfismo
            
            
              
                
  
  
  
  
  
    
  Polimorfismo
El polimorfismo es una característica de la Programación Orientada a Objetos que permite llevar a cabo una única acción de diversas maneras. Por ejemplo, supongamos que tenemos una clase Animal que tiene un método llamado sound (). Como se trata de una clase genérica, no podemos hacer una implementación más precisa del sonido del animal (no sabemos si es un ladrido, un maullido, un rugido, etc.). Por lo tanto, tenemos que programar con un mensaje genérico:
public class Animal {
    ...
    public void sound () {
        Sytema.out.println ( "Animal is making a sound" );
    }
}
Supongamos ahora que tenemos dos sub clases de la clase Animal: Horse y Cat que heredan de la clase Animal. Podemos proporcionar una implementación por el mismo método en las sub clases de la siguiente manera:
public class Horse extends Animal {
    ...
    @Override
    public void sound () {
        System.out.println ( "Neigh" );
    }
    public static void main ( String args[] ) {
        Animal obj = new Horse ();
        obj,sound ();
    }
}
En este caso la salida por pantalla sería:
Neigh
Veamos este otro código:
public class Cat extends Animal {
    ...
    @Override
    public void sound () {
        System.out.println ( "Meow" );
    }
    public static void main ( String args[] ) {
        Animal obj = new Cat ();
        obj,sound ();
    }
}
Y en este otro caso, la salida sería:
Meow
Tal y como se puede ver pues, tenemos una acción común para todas las sub clases, sound (), pero hay diferentes maneras de llevar a cabo la misma acción. Este es un ejemplo perfecto de polimorfismo.

---

## Algunas definciones
- **URL:** https://fun.codelearn.es/theory#course_76_algunas_definciones
- **Guardado:** 2026-12-17 12:36:25 UTC

Una guerra en las galaxias > Buscando a los héroes > Las Bases de Datos




Las Bases de Datos existen desde que el ser humano comenzó a almacenar datos en algún soporte. Así pues, si por datos entendemos dibujos (que son datos, al fin y al cabo), ¡podríamos incluso llegar a decir que las primeras bases de datos fueron las paredes de las cuevas donde nuestros antepasado dibujaron pinturas rupestres!




Actualmente las bases de datos informáticas han quitado el protagonismo a sus antecesores inmediatos, como pueden ser los archivos en papel (aunque seguimos usándolos mucho aún).




De Bases de Datos hay de varios tipos pero, las que más han proliferado y que serán las que nosotros empezaremos a aprender a utilizar son las bases de datos relacionales. Antes de que estas se extendieran masivamente también se utilizaron las bases de datos jerárquicas y las bases de datos en red. Estas actualmente ya están bastante en desuso.




Tal y como hemos dicho, en nuestro caso nos centraremos a conocer la estructura de almacenamiento que se usa en una base de datos relacional. En este caso la información se almacena en soportes informáticos bajo una estructura lógica de almacenamiento, como lo tendría un archivo de papel, por ejemplo: edificio, planta, pasillo, ubicación y ficha. De esta manera es posible recuperar la información que interesa de una manera ágil, gracias a los índices y la estructura organizada del fichero.

---

## El lenguaje SQL
- **URL:** https://fun.codelearn.es/theory#course_76_el_lenguaje_sql
- **Guardado:** 2026-12-17 12:36:25 UTC

Una guerra en las galaxias > Buscando a los héroes > Algunas definciones




A continuación se presentan algunas definiciones que nos puede resultar útil conocer:





Base de datos relacional (BD) -> o, mejor dicho, un sistema gestor de bases de datos (SGBD) es un software que gestiona una o más bases de datos y nos permite explotar los datos almacenados en ellas de forma (relativamente) simple mediante SQL. Algunos ejemplos de SGBD son: Oracle, MySQL, MS SQL Server, PostgreSQL, etc.




Esta es una definición muy simplificada pero que, de momento, servirá para nuestros propósitos. En nuestro caso, el SGBD que usaremos será MySQL. Todo lo que aprendamos nos servirá conceptualmente para otro SGBD, tan sólo habrá que cambiar la sintaxis a utilizar.




Tabla -> es un objeto de almacenamiento perteneciente a una BD. Es una estructura con forma rectangular donde se almacenan registros (también llamadas filas de datos). Cada tabla debe tener un nombre único en la BD.


Registro -> cada una de las filas de una tabla. Un registro está compuesto por campos o atributos.


Campo -> cada uno de los campos de un registro donde se guardan los datos. Cada campo tiene un nombre único para la tabla a la que forma parte. Además, es de un tipo determinado.





Veamos un ejemplo de tabla:







 




Cada registro contiene la información de un empleado. En este ejemplo vemos que la tabla tiene un diseño de cuatro campos y que almacena 8 registros. El nombre de cada campo viene dado por la fila de cabecera. El dato que contiene el campo EmployeeID identifica cada registro.




Los registros de una tabla tienen en común sus atributos, no el propio dato (que cambia de un registro a otro). En este ejemplo, todos los empleados de la tabla tienen en común que todos ellos son empleados de una empresa, con un nombre, apellidos, etc. Por lo tanto, todas las tablas de una BD guardan información de una misma naturaleza con una serie de atributos en común.




De manera resumida pues, podríamos decir que una BD contendrá tablas que, a su vez, contendrán registros y que en estos se encontrarán datos distribuidos en una serie de campos. Cada registro de la tabla guarda información particular de una unidad o miembro de un mismo grupo. El SGBD cumple la función de interfaz entre el usuario y la BD, permitiéndonos interactuar con ellos mediante el lenguaje SQL.

---

## Consultas SQL (I)
- **URL:** https://fun.codelearn.es/theory#course_76_consultas_sql_i
- **Guardado:** 2026-12-17 12:36:25 UTC

Una guerra en las galaxias > Buscando a los héroes > El lenguaje SQL




SQL (Structured Query Language o Lenguaje de consulta estructurado) es un lenguaje estándar de comunicación con bases de datos relacionales. Es decir, se trata de un lenguaje que permite trabajar con la mayoría de bases de datos relacionales.




Es bastante habitual que SQL se utilice desde dentro de otros lenguajes de programación, a fin de dar acceso a los programas que se están desarrollando los contenidos de una BD:




La principal característica de este lenguaje es su simplicidad, ya que con pocos conocimientos se pueden hacer consultas básicas sobre una base de datos.




El lenguaje SQL se puede dividir en tres conjuntos de instrucciones o sentencias según su función:





Las sentencias de definición (DDL Data Definition Language) permiten crear, modificar y borrar estructuras de datos.


Las sentencias de manipulación (DML lenguaje de manipulación de datos) permiten leer, insertar, modificar y borrar registros.


Las sentencias de control (DCL Fecha Control Language) permiten finalizar o rechazar transacciones y autorizar o revocar los permisos de los usuarios.





Nosotros empezaremos familiarizándonos con las sentencias de manipulación de datos.

---

## Consultas SQL (II)
- **URL:** https://fun.codelearn.es/theory#course_76_consultas_sql_ii
- **Guardado:** 2026-12-17 12:36:25 UTC

Una guerra en las galaxias > Buscando a los héroes > Consultas SQL (I)




Nos introduciremos a las consultas SQL con un caso práctico.




Sobre una tabla de PRODUCTS nos plantearemos la siguiente pregunta:




¿Qué productos tienen un precio por debajo de los 20 €?







La respuesta es fácil: Chais, Chang y Aniseed Syrup. Encontrar la respuesta es sencillo porque sólo hay 8 productos, pero si hubiera 12.000 habría costado mucho tiempo responder y, al final, tampoco tendríamos la certeza de no habernos equivocado.




SQL nos permite responder preguntas como ésta de forma rápida y fiable (a no ser que nos hayamos equivocado al escribir la consulta o que haya un error en los propios datos).




Vamos pues a aprender a construir una consulta que nos permita responder a esta cuestión que nos hemos planteado.




Para empezar una consulta SQL nos debemos hacer, como mínimo, tres preguntas:





¿QUÉ DATOS NOS INTERESAN? En este caso el nombre del producto.


¿DÓNDE ESTÁN LOS DATOS? En nuestro caso, se encuentran en la tabla de productos.


¿QUÉ REQUISITO DEBEN CUMPLIR LOS REGISTROS? En este caso, el precio del producto debe ser (estrictamente) inferior a 20 €.





De manera "informal" podríamos expresar lo que queremos hacer de la siguiente manera:




Seleccionar el NOMBRE




de los PRODUCTOS




el PRECIO de los cuales sea menor que 20




En SQL, la consulta a construir parecerá mucho a esta:



SELECT ProductName 

FROM Products

WHERE Price < 20



Y el resultado que nos devuelve el SGBD es el siguiente:







 En general, una consulta SQL simple tendrá la siguiente forma:



SELECT FIELDS (separated by comas)

  FROM TABLE

 WHERE CONDITIONS

---

## Tipos de datos
- **URL:** https://fun.codelearn.es/theory#course_76_tipos_de_datos
- **Guardado:** 2026-12-17 12:36:25 UTC

Una guerra en las galaxias > Buscando a los héroes > Consultas SQL (II)




Fijémonos en las tres cláusulas que aparecen en una consulta SQL simple y la relación de estas con las preguntas de construcción:





Cláusula SELECT -> donde indicamos los campos de la tabla que queremos obtener, separados por comas. Responde a la pregunta: ¿qué datos nos interesan?


Cláusula FROM -> donde indicamos en qué tabla se encuentran estos campos. Responde a la pregunta: ¿dónde se encuentran los datos?


Cláusula WHERE -> donde establecemos la condición que deben cumplir los registros de la tabla que serán seleccionados. Responde a la pregunta: ¿qué requisitos deben cumplir los registros?





Imaginemos ahora la siguiente cuestión:




¿Qué productos tienen un precio comprendido entre 20 y 30 euros (ambos incluidos)?







Si nos hacemos las preguntas de construcción observaremos que las respuestas a las dos primeras son las mismas que en el caso anterior, pero la respuesta para la tercera será diferente. Esto nos indica que las cláusulas SELECT y FROM no cambiarán respecto a la consulta anterior, pero en cambio la cláusula WHERE no será la misma.




Podríamos reescribir pues la consulta de la siguiente manera:



SELECT ProductName 

FROM Products

WHERE Price >= 20 and Price <= 30



Como se puede observar, la condición que acompaña la cláusula WHERE es una condición booleana que devuelve CIERTO para aquellos registros que queremos mostrar.




Existe una forma alternativa de escribir esta cláusula WHERE aprovechando un poco más los recursos que nos ofrece SQL: el operador BETWEEN. La consulta equivalente al anterior sería:



SELECT ProductName 

FROM Products

WHERE Price BETWEEN 20 and 30



El resultado que devolvería cualquiera de las dos consultas (equivalentes) sería:

---

## Operadores
- **URL:** https://fun.codelearn.es/theory#course_76_operadores
- **Guardado:** 2026-12-17 12:36:25 UTC

Una guerra en las galaxias > Buscando a los héroes > Tipos de datos
            
            
              
                
  
  
  
  
  
    
  Un tipo de dato es un concepto propio de la informática, presente en cualquier lenguaje de programación, donde cada entorno de programación tiene su modo particular de definirlos. Los hay muy diversos, clasificados por grupos, definidos por el usuario, etc. Pero hoy por hoy sólo nos interesarán los siguientes cuatro tipos de datos:

Cadena (cadena de texto o alfanumérica)
Número entero (sin decimales)
Número decimal (parte entera + parte decimal)
Fecha

Como ya se ha dicho, cada entorno tiene su manera particular de definir los tipos de datos, aunque todos ellos se rigen en mayor o menor medida por un estándar. Veamos cómo se define cada uno de ellos a MySQL:

Cadena: VARCHAR (tamaño) -> Las cadenas de texto son de tipo VARCHAR y su tamaño máximo para un campo concreto se especifica indicando su longitud entre paréntesis. Por ejemplo, al diseñar la tabla de PRODUCTS debemos valorar qué longitud máxima se establece para el campo ProductName. Cuando indicamos constantes en una consulta SQL, siempre usaremos comillas para las cadenas. Por ejemplo, podríamos escribir una consulta que nos permita saber si en la tabla hay algún producto con el nombre Chais como la siguiente:
SELECT ProductName, Price
FROM Products
WHERE ProductName = "Chais"​
Existen más tipos de datos para cadenas, cada uno con prestaciones diferentes, pero de momento con el tipo VARCHAR es suficiente.
Número entero: INT -> A diferencia del tipo VARCHAR donde establecemos el tamaño máximo, para los números enteros existen varios tipos de datos de tamaño fijo, escogeremos uno u otro en función del tamaño máximo que necesitamos establecer. Cuando tratamos números es más correcto hablar de rango que de tamaño, es decir, bajo qué rango de valores (máximo y mínimo) podemos operar con este tipo. Como en el caso de las cadenas, nos quedaremos sólo con uno para simplificar: INT. El valor máximo y mínimo que puede tomar un número de este tipo es bastante alto y bajo como para no tener que preocuparnos en el contexto de esta aventura.
Número decimal: FLOAT -> Para los números decimales también existen varios tipos de datos con diferentes rangos de valores posibles, aunque por ahora nosotros asumiremos que sólo existe el tipo FLOAT. Lo único que debemos tener en cuenta es que separaremos la parte entera de la parte decimal mediante un punto.
Fecha: DATE -> El tipo DATE tiene el tamaño apropiado para registrar un dato de: año + mes + día. Existen otros tipos que permiten registrar fechas (como el tipo DATETIME, por ejemplo, que además registra también la hora), pero por ahora no los usaremos. Un dato de tipo DATE y/o DATETIME se expresa en forma de cadena con un formato determinado, de tal manera que quien procesa este dato sabe cuál es el año, el día o el mes en función de la posición que ocupa en la cadena. Por ejemplo, si tenemos el siguiente dato: 4 de noviembre de 2006, para expresarlo como DATE deberíamos escribir una cadena en formato 'aaaa-mm-dd', donde aaaa indica cuatro dígitos para el año, mm dos dígitos para el mes y dd dos dígitos para el día. Por tanto escribiríamos '2006-11-04'.

Por último, podríamos echar un vistazo a la definición de una tabla de empleados llamada Employees y fijémonos en lo que aparece debajo de la columna Type:

Field
Type
Null
Key
Default
Extra

EmployeeID
int(10) unsigned
NO
PRI
 
 

Name
varchar(30)
NO
 
 
 

Surnames
varchar(50)
NO
 
 
 

Birthdate
date
NO
 
 
 

Sex
varchar(1)
NO
 
 
 

Position
varchar(30)
NO
 
 
 

Salary
float unsigned
NO

---

## Totalizar datos (I)
- **URL:** https://fun.codelearn.es/theory#course_76_totalizar_datos_i
- **Guardado:** 2026-12-17 12:36:25 UTC

Una guerra en las galaxias > Buscando a los héroes > Operadores




Un operador es el que opera, normalmente entre dos operandos, estableciendo una operación que, al ejecutarse obtiene un resultado.




Por ejemplo en matemáticas: 3 + 4




"+" es el operador, "3" y "4" son los operandos. El resultado de la operación es 7.




Aunque no lo necesitaremos ahora mismo, aprovechamos la ocasión para comentar que SQL permite calcular ciertas operaciones matemáticas tanto en la cláusula SELECT (para obtener resultados) como en la cláusula WHERE (para establecer condiciones):




El uso de los operadores matemáticos y los operadores de comparación nos permite construir expresiones booleanas. Podemos usar una expresión booleana en la cláusula WHERE para establecer una característica que deben cumplir los registros de la base de datos, y el SGBD descarta todos aquellos registros para los que la característica es falsa, mientras que mantiene aquellos para los que es cierta.




Los operadores de comparación que podemos usar en SQL son los siguientes:





> : "A" > "B" devuelve cierto si A es estrictamente mayor que B; al contrario devuelve falso.


< : "A" < "B" devuelve cierto si A es estrictamente menor que B; al contrario devuelve falso.


= : "A" = "B" devuelve cierto si A es igual que B; al contrario devuelve falso.


>= : "A" >= "B" devuelve cierto si A es mayor o igual que B; al contrario devuelve falso.


<= : "A" <= "B" devuelve cierto si A es menor o igual que B; al contrario devuelve falso.


!= : "A" != "B" devuelve cierto si A es diferente que B; al contrario devuelve falso.





Al construir operaciones con estos operadores, es necesario que los operandos sean del mismo tipo (ya sean cadenas, números o fechas).




Además, también tenemos a nuestra disposición los operadores lógicos. Los operadores lógicos permiten formar expresiones booleanas que toman como operandos otras expresiones booleanas. Los operadores lógicos que podemos usar en SQL son:





AND : "A and B" devuelve cierto si A y B son ciertos a la vez, y falso en caso contrario.


OR : "A or B" devuelve cierto si A o B son ciertos, y falso únicamente cuando tanto A como B son falso.


NOT : "not A" devuelve cierto si A es falso, y falso si A es cierto.





Vamos a aplicar todo esto a un ejemplo: supongamos la tabla de PRODUCTS que ya hemos visto anteriormente.







Supongamos que queremos obtener aquellos productos que tengan un precio superior a 25 € y que su categoría sea 2. La consulta que podríamos utilizar en este caso necesitaría hacer uso de los operadores que hemos aprendido anteriormente:



SELECT *

FROM Products

WHERE Price > 25 and CategoryID = 2








Existe una palabra clave que encontramos a menudo junto con estos operadores: IN. Esta palabra nos permite definir un conjunto de elementos y devolver todos aquellos registros para el que el valor del campo especificado se encuentre en el conjunto determinado:



SELECT *

FROM Products

WHERE SupplierID IN (1, 2)






De igual manera podríamos utilizar NOT IN:



SELECT *

FROM Products

WHERE SupplierID NOT IN (1, 2)

---

## Totalizar datos (II)
- **URL:** https://fun.codelearn.es/theory#course_76_totalizar_datos_ii
- **Guardado:** 2026-12-17 12:36:25 UTC

Una guerra en las galaxias > Buscando a los héroes > Totalizar datos (I)
            
            
              
                
  
  
  
  
  
    
  Dejemos de lado los tipos de datos y sus operaciones con el fin de abordar un recurso de SQL de gran potencia que resulta muy útil: totalizar datos.
Supongamos que nos piden lo siguiente sobre la tabla PRODUCTS: ¿Cuál es el precio medio de los productos?

Si recuperamos las preguntas de construcción,

¿Qué datos nos piden? El precio medio de los productos
¿Dónde se encuentran los datos? En la tabla PRODUCTS
¿Qué requisitos deben cumplir los registros? Ninguno en especial

Pero se nos plantea una duda: el dato que nos piden, "el precio medio de los productos", no aparece en ningún lugar de la tabla. Por lo tanto, ¿cçomo lo podemos conseguir?
Pues SQL nos permite calcularlo, mediante el uso de las funciones SUM (suma) y COUNT (conteo).
Por ejemplo, vamos a obtener primero la suma de los precios de los productos. La consulta a uilitzar sería:
SELECT SUM(Price)
FROM Products

Observarás que el resultado de la consulta devuelve una sola fila y que, en la consulta, hemos tenido que especificar en los paréntesis del SUM cuál es el campo cuyo valor queremos sumar.
Veamos un ejemplo de conteo:
SELECT COUNT(*)
FROM Products

El asterisco que hemos puesto en los paréntesis del COUNT equivale a decir: cualquier campo. Es decir, le estamos diciendo que cuente cuántos registros hay en cualquier campo.
Una vez vistas estas dos funciones, ya podemos resolver la pregunta que nos han planteado al principio: ¿cuál es el precio medio de los productos?
La consulta a utilizar sería:
SELECT SUM(Price) / COUNT(*)
FROM Products
Y el resultado que obtendríamos sería:

---

## Totalizar datos (III)
- **URL:** https://fun.codelearn.es/theory#course_76_totalizar_datos_iii
- **Guardado:** 2026-12-17 12:36:25 UTC

Una guerra en las galaxias > Buscando a los héroes > Totalizar datos (II)




Si te has fijado en los resultados que se han obtenido con el uso de las funciones SUM y COUNT habrás visto que el título del campo resultante es poco explicativo. Para solucionarlo, SQL pone a nuestra disposición la palabra clave AS, que permite rebautizar con un alias (un apodo) las cabeceras de las columnas resultado:



SELECT SUM(Price) / COUNT(*) AS AveragePrice

FROM Products



En este caso el resultado sería:







En general, podemos renombrar cualquier campo o expresión de la cláusula SELECT: para ello sólo tenemos que colocar la palabra AS después del nombre del campo, seguido del alias que queramos. Por ejemplo, podríamos realizar una consulta que recuperara el nombre y el precio de los productos con los siguientes renombramientos de campos:



SELECT ProductName AS Product, Price AS "Product Price"

FROM Products



Y el resultado sería:

---

## Agrupación de datos (I)
- **URL:** https://fun.codelearn.es/theory#course_76_agrupaci_n_de_datos_i
- **Guardado:** 2026-12-17 12:36:25 UTC

Una guerra en las galaxias > Buscando a los héroes > Totalizar datos (III)




Siguiendo con la totalización de datos, ha llegado el momento de conocer un mecanismo simplificado para llevar a cabo la obtención de la media de un campo. En SQL existe la función AVG (average, que en inglés significa media). Es, de hecho, una función como SUM o COUNT, que realiza la tarea equivalente a lo que nosotros hemos hecho de manera "más manual":



SELECT AVG(Price) AS AveragePrice

FROM Products






Hay que hacer notar que estas funciones de totalización no devuelven un dato de la tabla, sino que devuelven un cálculo en función de los datos contenidos en los registros seleccionados, dando como resultado una única fila. Por tanto, no tiene sentido intentar mezclar en la cláusula SELECT campos de la tabla con funciones de totalización. Así pues, una consulta como la siguiente no tiene sentido y el SGBD devolverá un error:



SELECT ProductName, AVG(Price)

FROM Products






Si estamos intentando obtener un dato calculado sobre un grupo de registros, ¿qué sentido tiene acompañarlo de un dato singular de un solo registro? Más adelante veremos todo esto con más detalle pero veamos cómo esta situación puede darse fácilmente en malinterpretar este tipo de funciones. Por ejemplo, supongamos que nos piden: ¿Qué porcentaje de la suma del precio total corresponde a cada producto?



percentatge d'un producte = (preu_producte / total_preus) x 100



Podríamos pensar incorrectamente al crear la siguiente consulta:



SELECT Price / SUM(Price) * 100 AS Percentage

FROM Products



Pero observaremos que estamos intentando que el motor SQL primer obtenga la suma de los precios (recorriendo toda la tabla) para, a continuación, con la suma calculada, volver a recorrer la tabla para aplicar la fórmula para cada registro y así obtener el porcentaje para todos los productos. SQL no funciona así. Nos puede ayudar a no caer en este error saber que, en una consulta SQL donde interviene sólo una tabla, el motor SQL nunca recurrirá la tabla dos veces para proporcionar el resultado.




Por lo tanto, hoy por hoy, habría que resolver este ejercicio por partes:




1- Primero obtener el total del precio de los productos.



SELECT SUM(Price)

FROM Products




2- Y, aplicando este valor para cada producto, obtener el resultado final:



SELECT ProductName, Unit, Price / 185.35 * 100 AS Percentage

FROM Products




Para concluir, comentaremos las funciones MAX (máximo) y MIN (mínimo) que, intuitivamente, ya se ve que se usan para obtener el valor máximo y el valor mínimo de un campo de entre todos los registros seleccionados. Se usan de manera similar a las funciones de totalización que ya hemos visto:



SELECT Max(Price) AS Maxim, Min(Price) AS Minim

FROM Products






Lo único que hay que tener en cuenta es que las funciones MIN y MAX devuelven el valor más grande / pequeño, pero no podemos saber si este valor es único (aparece en un único registro de la tabla) o si se encuentra en varios registros.

---

## Agrupación de datos (II)
- **URL:** https://fun.codelearn.es/theory#course_76_agrupaci_n_de_datos_ii
- **Guardado:** 2026-12-17 12:36:25 UTC

Una guerra en las galaxias > Buscando a los héroes > Agrupación de datos (I)
            
            
              
                
  
  
  
  
  
    
  Continuaremos hablando de la totalización de datos, que es un caso particular de la agrupación de datos. Es decir, cuando totalizamos datos de una tabla, en realidad estamos totalizando datos dentro de un solo y único grupo. De ahí que todos los ejemplos de totalización que hemos visto hasta ahora devuelvan una sola y única fila.
Por ejemplo, si nos hacemos la pregunta, ¿cuántos productos hay? Llegamos a la conclusión de que son todos los registros de la tabla. Pero si en cambio decimos, ¿cuántos productos hay del suministrador 2? Veremos que la repuesta no deja de ser el total de registros de un solo grupo: el del SupplierID 2. Y podríamos seguir totalizando datos así, construyendo consultas SQL que devuelvan una sola fila con el total de un solo grupo de registros. Esto no parece muy práctico: ¿no sería más razonable construir una sola consulta SQL que, en lugar de devolver una sola fila con el total de un solo grupo, retornara varias filas, una para cada grupo donde cada fila exprese el total de su grupo?
Supongamos la tabla PRODUCTS que ya conocemos:

Construiremos una consulta que nos permita obtener el total de productos por SupplierID. Esto lo conseguiremos con una nueva cláusula: GROUP BY y, en consecuencia, tenemos que añadir una cuarta pregunta a las preguntas de construcción:

¿Qué datos nos piden? El número de productos por suministrador.
¿Dónde se encuentran los datos? En la tabla PRODUCTS
¿Qué requisitos deben cumplir los registros? Ninguna, necesitamos que intervengan todos los registros.
¿Como debemos de agrupar los datos? Por SupplierID

La consulta que adapta estas cuestiones sería:
SELECT SupplierID, COUNT(*) AS Products
FROM Products
GROUP BY SupplierID

Veremos que el resultado de la consulta devuelve tres filas, una por cada SupplierID, donde cada fila indica el número de productos que distribuye cada proveedor.
En general cuando acompañamos uno o más campos de la tabla con funciones de totalización, estos campos deberán formar parte de la cláusula GROUP BY. Un campo en lo que agrupamos puede omitirse de la cláusula SELECT, aunque entonces, ignoraremos a qué grupo representa cada fila del resultado. Así, podríamos haber escrito la consulta como:
SELECT COUNT(*) AS Products
FROM Products
GROUP BY SupplierID

Pero si un campo aparece en la cláusula SELECT junto a funciones de totalización, entonces forzosamente tendremos que agrupar por este campo o, lo que es lo mismo, debe formar parte de la cláusula GROUP BY.
Podemos agrupar por tantos campos como necesitemos. Por ejemplo, supongamos que ahora queremos agrupar los datos de nuestros productos primero por SupplierID y, después, por CategoryID. Entonces usaríamos la siguiente consulta:
SELECT SupplierID, CategoryID, count(*) AS Products
FROM Products
WHERE ProductId <= 8
GROUP BY SupplierID, CategoryID
Obteniendo el siguiente resultado:

---

## Filtranto cálculos de totalización
- **URL:** https://fun.codelearn.es/theory#course_76_filtranto_c_lculos_de_totalizaci_n
- **Guardado:** 2026-12-17 12:36:25 UTC

Una guerra en las galaxias > Buscando a los héroes > Agrupación de datos (II)




Es un buen momento para hacer un paréntesis en la agrupación de datos y presentar la palabra clave DISTINCT. Con esta podremos eliminar las filas redundantes de un resultado SQL, por lo que permite obtener los diferentes valores de un campo existentes en una tabla o grupo de registros seleccionados.




Por ejemplo, supongamos que queremos obtener todos los SupplierID de la tabla PRODUCTS:



SELECT SupplierID

FROM Products



Obtendríamos el siguiente resultado:







Como se puede observar, hay valores repetidos. Pero gracias a la palabra clave DISTINCT podríamos filtrar estos resultados para obtener los valores distintos de entre los registros:



SELECT DISTINCT SupplierID

FROM Products

---

## Ordenación de los resultados
- **URL:** https://fun.codelearn.es/theory#course_76_ordenaci_n_de_los_resultados
- **Guardado:** 2026-12-17 12:36:26 UTC

Una guerra en las galaxias > Buscando a los héroes > Filtranto cálculos de totalización




Podríamos plantearnos la siguiente pregunta: ¿qué distribuidores nos proporcionan más de 2 productos?




Podríamos pensar en modificar la respuesta a la tercera pregunta de construcción (¿Qué requisitos deben cumplir los registros?) y decir "el número de productos del distribuidor debe ser mayor que 2". Pero eso estaría mal, porque estaríamos modificando la cláusula WHERE de la consulta, que afecta a registros individuales cuando, en realidad, el filtro que estamos buscando aplica sobre un campo calculado.




Para realizar este tipo de filtros necesitamos una nueva cláusula, HAVING y, por tanto, una nueva pregunta de construcción: ¿Qué requisitos deben cumplir los datos totalizados?



SELECT SupplierID, COUNT(*) AS Products

FROM Products

GROUP BY SupplierID

HAVING COUNT(*) > 2






De los tres SupplierID sólo dos cumplen la condición de proporcionar más de dos artículos.




Consideraremos que la cláusula HAVING como una cláusula WHERE para los cálculos de totalización. Por tanto, lo que filtraremos con HAVING serán cosas del estilo: que la suma sea inferior a ..., que la media sea igual a ..., que el máximo sea superior a ... Por lo tanto, si no hay ha cláusula GROUP BY, tampoco habrá cláusula HAVING.

---

## Operador LIKE / Valor NULL
- **URL:** https://fun.codelearn.es/theory#course_76_operador_like_valor_null
- **Guardado:** 2026-12-17 12:36:26 UTC

Una guerra en las galaxias > Buscando a los héroes > Ordenación de los resultados




Y llegamos a la última cláusula de una consulta SQL, ORDER BY, la cual permite ordenar las filas del resultado por una o más columnas.




Esta cláusula siempre irá al final de una consulta y también será la última cosa que llevará a cabo el motor de SQL antes de devolvernos el resultado.




Así pues la introducción de esta cláusula implica la necesidad de una última pregunta de construcción: ¿cómo deben ordenarse los datos resultantes?




Supongamos que queremos obtener una lista ordenada de los productos por el precio, de tal forma que el primero sea el de menor coste y el último el de mayor.



SELECT ProductName, Price

FROM Products

ORDER BY Price






Observemos cómo introduciendo la cláusula ORDER BY e indicando la columna por la que ordenar, el resultado viene ordenado de forma ascendente (ASC), es decir, de menor a mayor.




¿Y si quisiéramos ordenar de forma inversa, de mayor a menor? En este caso hay que indicar que la ordenación es descendente (DESC). Veamos esto modificando la consulta anterior:



SELECT ProductName, Price

FROM Products

ORDER BY Price DESC






En este ejemplo hemos ordenado por sólo un campo, pero podríamos ordenar por más de uno de los campos que se muestran en el resultado. Por ejemplo, podríamos querer obtener los productos, sus distribuidores y sus precios pero que el resultado estuviera ordenado de forma descendente por SupplierID y de manera ascendente por Price:



SELECT ProductName, SupplierID, Price

FROM Products

ORDER BY SupplierID DESC, Price ASC

---

## Producto Cartesiano
- **URL:** https://fun.codelearn.es/theory#course_76_producto_cartesiano
- **Guardado:** 2026-12-17 12:36:26 UTC

Una guerra en las galaxias > Buscando a los héroes > Operador LIKE / Valor NULL




Operador LIKE



Este operador se aplica a datos de tipo cadena y se usa para buscar registros que contengan un determinado patrón.




Por ejemplo podríamos querer todos los productos de la tabla PRODUCTS que empiecen por "CH". Para ello podríamos escribir la siguiente consulta:



SELECT *

FROM Products

WHERE ProductName LIKE "Ch%"



En este caso el resultado que obtendríamos sería el siguiente:








Si observamos la consulta que hemos utilizado veremos que en la cláusula WHERE hemos añadido una condición booleana que hace uso del operador LIKE seguida del patrón de búsqueda "Ch%", donde el % representa el comodín, es decir, un carácter que reemplaza cualquier cadena de texto (incluso la cadena vacía). De modo que lo que estamos buscando es cualquier nombre de producto que empiece por los caracteres "Ch" seguido por cualquier cosa.
Mediante el uso del comodín, podremos buscar cualquier patrón por el que empiece, por el que termine o que esté en medio de la cadena.


 


 


El valor NULL


Cuando se diseña una tabla para una base de datos uno de los aspectos que podemos contemplar por cada campo es si éste acepta o no valores NULL. A veces es útil disponer de campos que permitan almacenar valores NULL. Por ejemplo supongamos que dispusiéramos de un campo adicional en la tabla de PRODUCTS para contener la fecha de caducidad de los artículos. Como no todos los artículos tienen fecha de caducidad, no todos los registros tienen porque tener algún valor en este campo.
El problema radica en que el valor NULL es algo especial (realmente, un valor indeterminado) y, a veces, puede alterar los resultados que obtenemos al generar consultas, pues a menudo es ignorado a la hora de devolver los resultados.
Es por este motivo que SQL nos propociona el operador IS NULL e IS NOT NULL. Sabiendo que la tabla que estamos consultando contiene campos con valores que pueden ser NULL, será necesario que completemos la cláusula WHERE de la manera adecuada.
Por ejemplo, podríamos pedir la información de todos aquellos productos que tienen fecha de caducidad mediante la siguiente consulta:




SELECT ProductName, Price, ExpireDate

FROM Products

WHERE ExpireDate IS NOT NULL

---

## Uniones (UNION ALL)
- **URL:** https://fun.codelearn.es/theory#course_76_uniones_union_all
- **Guardado:** 2026-12-17 12:36:26 UTC

Una guerra en las galaxias > Karel Inside > Producto Cartesiano




En la teoría de conjuntos, el producto cartesiano es un producto directo de conjuntos. En particular, el producto cartesiano de dos conjuntos X e Y, expresado como X x Y, es el conjunto de todos los pares ordenados en los que el primer componente pertenece a X y el segundo a Y.




Por ejemplo, supongamos que tenemos el conjunto {1, 2, 3} y {"a", "b"}. Entonces el producto cartesiano de estos dos conjuntos se convertiría en un nuevo conjunto formado por: {(1, "a"), (1, "b"), (2, "a"), (2, "b"), ( 3, "a"), (3, "b")}, es decir, en la combinación de cada elemento del primer conjunto con cada elemento del segundo conjunto.




Si trasladamos esto al ámbito de las BD, una tabla es en realidad un conjunto de registros y, al realizar una consulta como la siguiente:



SELECT *

FROM Table1, Table2



El motor SQL realiza el producto cartesiano de los dos conjuntos, combinando todos los registros de la Table1 con todos los registros de la Table2, de tal manera que cada fila resultado es una de las combinaciones posibles. Por tanto, el número de flles resultantes será igual al número de registros de la Table1 multiplicado por el número de registros de la Table2.




Para verlo más claro, vamos a considerar las dos tablas:




TABLA SHIPPERS







TABLA PRODUCTS (simplificada)




Podríamos obtener el producto cartesiano de estas dos tablas escribiendo la siguiente consulta:



SELECT *

FROM Shippers, Products



Y obtendríamos el siguiente resultado:







 




En este caso hemos recuperado todos los campos para las dos tablas pero, como ya sabemos, habríamos podido sustituir el asterisco de la cláusula SELECT por los campos de cada tabla que quisiéramos en concreto. Fijémonos también que el orden importa, es decir, como se ha indicado primero la tabla shippers, el producto se hace por cada registro de esta tabla contra los registros de la tabla PRODUCTS.




¿Y qué pasa cuando en una consulta SQL donde intervienen más de una tabla, existen uno o más campos con el mismo nombre y estos campos aparecen en la cláusula SELECT? Pues nos encontramos ante un caso de ambigüedad, y el SGBD devolverá un mensaje de error.




Para solucionar esto existe el concepto de Alias de tabla, es decir, SQL nos permite renombrar tablas de la cláusula FROM utilizando la palabra clave AS, tal y como ya ocurría con el renombrado de campos.




Por ejemplo podríamos reescribir la consulta anterior quedándonos sólo con los nombres de distribuidor y producto como:



SELECT S.ShipperName, P.ProductName 

FROM Shippers AS S, Products AS P

---

## Relaciones entre tablas (I)
- **URL:** https://fun.codelearn.es/theory#course_76_relaciones_entre_tablas_i
- **Guardado:** 2026-12-17 12:36:26 UTC

Una guerra en las galaxias > Karel Inside > Uniones (UNION ALL)




Ya hemos visto cómo, al cruzar los datos de dos tablas, el SGBD reúne los registros mediante el producto cartesiano colocando los registros de la segunda tabla junto a los registros de la primera tabla. Ahora vamos a ver la manera de colocar los registros de una tabla debajo de los registros de la otra, es decir, vamos a unir dos consultas mediante las palabras clave UNION ALL.



SELECT S.ShipperName

FROM Shippers AS S

UNION ALL 

SELECT P.ProductName

FROM Products AS P



Y el resultado que obtendríamos sería:







Es importante observar que para realizar la operación de unión es necesario que ambas consultas devuelvan el mismo número de columnas, de lo contrario la consulta SQL devolverá error.




Una variante de UNION ALL es indicar sólo la palabra clave UNION: en este caso las filas duplicadas desaparecerán del resultado (es decir, si entre las consultas implicadas existen filas repetidas, al realizar la unión sólo nos quedaremos con una).

---

## Relaciones entre tablas (II)
- **URL:** https://fun.codelearn.es/theory#course_76_relaciones_entre_tablas_ii
- **Guardado:** 2026-12-17 12:36:26 UTC

Una guerra en las galaxias > Karel Inside > Relaciones entre tablas (I)




Las relaciones son el que (aparte de dar nombre a las BD relacionales), hace de este modelo una potente herramienta de reunión de datos. Para poder entender qué son las relaciones previamente hay que definir los conceptos de clave primaria y clave foránea.




 



Clave primaria



Para identificar cada registro de una tabla es necesario establecer una clave primaria con el propósito de identificar cada registro de forma única. Por tanto, el valor (o valores) que actúan como clave primaria de un registro no se pueden repetir en el resto de registros de la tabla, ni en los futuros registros que puedan existir. De esto se encarga el SGBD: cuando establecemos un campo (o campos) como clave primaria, si intentamos introducir un dato duplicado como clave primaria en un nuevo registro, el SGBD devolverá un mensaje de error.




Una recomendación habitual es establecer un campo único que sirva como clave primaria y utilizar los números naturales (que no tienen repeticiones) como valor para este campo.




 



Clave foránea



La clave (o claves) foráneas de una tabla son referencias a registros de otra tabla, formándose entre ambas tablas una relación. Un registro de la tabla que tiene la clave foránea, apunta a un solo registro de la tabla a la que hace referencia. Por lo tanto, una clave foránea apuntará siempre a la clave primaria de otra tabla.




El SGBD se encargará de garantizar que no creamos una clave foránea que no apunte a un campo que no sea clave primaria en otra tabla, así como devolverá un error si insertamos como valor de una clave foránea un valor que no existe como clave primaria en la tabla a la que se hace referencia. Esto se llama integridad referencial, pues el SGBD no permite incoherencias referenciales.

---

## Relación 1 a N
- **URL:** https://fun.codelearn.es/theory#course_76_relaci_n_1_a_n
- **Guardado:** 2026-12-17 12:36:26 UTC

Una guerra en las galaxias > Karel Inside > Relaciones entre tablas (II)




Relaciones



El modo de relacionar registros entre tablas es, por tanto, mediante referencias para las que se utilizan los identificadores definidos como claves primarias y claves foráneas.




Supongamos una academia donde se imparten clases, por tanto, existirán cursos, profesores y alumnos. En nuestra base de datos diseñamos una tabla para cada entidad, es decir, una por alumnos, una para profesores y una por cursos. Vamos a ver cómo se relacionan entre sí estas tres entidades y como establecen estas relaciones en la base de datos.




Intuitivamente podemos pensar: la academia ofrece cursos que imparten los profesores a los alumnos que estén matriculados. Lo que pasa es que para construir nuestra base de datos relacional con esto no basta, pues también necesitamos conocer en qué medida se relacionan entre sí estas tres entidades, es decir, hay que conocer la cardinalidad de la relación.




Veamos primero el diseño de las tablas, los datos que contienen y qué campo (o campos) juegan el papel de clave primaria.




NOTA: Los campos clave se han bautizado con el prefijo ID (abreviatura de identificador):




TABLA COURSES







TABLA TEACHERS







TABLA STUDENTS







A estas tablas se las denomina "masters" (maestros), pues contienen información relevante y concreta de cada entidad. Así hablaremos del master de profersores, o del master de alumnos.




Para establecer relaciones entre estas tres tablas necesitamos conocer un poco más en detalle la actividad en la academia. Podríamos llegar a la siguiente conclusión:





Cada curso lo imparte un único profesor, sin embargo, algún profesor imparte más de un curso.


Cada curso tiene varios alumnos, y algunos alumnos cursan dos o más cursos.

---

## Relación N a M
- **URL:** https://fun.codelearn.es/theory#course_76_relaci_n_n_a_m
- **Guardado:** 2026-12-17 12:36:26 UTC

Una guerra en las galaxias > Karel Inside > Relación 1 a N




Relación de cardinalidad 1 a N



Supongamos la siguiente relación:




Cada curso lo imparte un único profesor, sin embargo, algún profesor imparte más de un curso.




Sólo necesitaremos crear un nuevo campo en la tabla COURSES que informe de qué profesor lo imparte. Este dato es una clave primaria de la tabla TEACHERS que se aloja en la tabla COURSES (de ahí lo de clave foránea). Por tanto, el campo que haga la función de clave foránea en la tabla COURSES debe ser forzosamente una referencia a la clave primaria de la tabla TEACHERS.




Este tipo de relación se denomina "relación de uno a varios", también denominada de 1 a N: UN profesor imparte VARIOS cursos, pero UN curso es impartido por UN único profesor.




En estos casos siempre se diseña una clave foránea en la tabla "hija" (COURSES) que apunta a la tabla "padre" (TEACHERS).




Debemos diseñar una clave foránea en la tabla COURSES para alojar los valores que son clave primaria de la tabla TEACHERS. En este caso diseñaremos un campo que llamaremos ID_Teacher que contendrá el identificador del profesor que imparte el curso que representa cada registro. Veamos como queda la tabla COURSES:







Observando los datos de la tabla podemos ver como cada curso lo imparte un único profesor y que algún profesor imparte más de un curso. También se puede ver como uno de los cursos no se ha asignado a ningún profesor, pues el campo ID_Teacher aparece como null.




Por lo tanto una clave foránea apuntará a un solo registro de la tabla "padre" o no apuntará a ninguno; en este caso se guardará un valor indeterminado o null, pero nunca contendrá un valor que no exista en la tabla "padre".




Se nos puede ocurrir pensar en que sería mucho más fácil guardar simplemente el nombre del profesor que imparte el curso en lugar de su identificador, que nos dice poco a simple vista. Esto sería una transgresión de la filosofía de las bases de datos relacionales que se puede resumir en las siguientes ideas:





No se debe duplicar la información en la base de datos.


Cualquier cambio o corrección de esta información sólo se debe realizar en un único lugar.


Evitaremos la ambigüedad al no llamar al mismo de forma diferente en diversas ubicaciones de la base de datos.





Veamos por ejemplo la consulta que podríamos utilizar para reunir los cursos con el nombre del profesor que les imparte:



select C.Title, T.Name, T.First_name

from COURSES C, TEACHERS T

WHERE C.ID_Teacher = T.ID_Teacher



Y el resultado sería:







Es interesante hacer notar que si no hubiéramos escrito la cláusula WHERE en la consulta anterior, el SGBD realizaría el producto cartesiano entre los cursos y los profesores, es decir, asociaría todos los profesores con todos los cursos. El hecho de disponer de un indicador para cada curso que informa del profesor que lo imparte permite filtrar el resultado del producto cartesiano.




Una consulta alternativa para presentar de manera un poco más atractiva el resultado podría ser:



select 'Course of ' || C.Title || ' taugh by ' || T.Name || ' ' || T.First_name AS Courses

from COURSES C, TEACHERS T

WHERE C.ID_Teacher = T.ID_Teacher



Y lo que obtendríamos en este caso sería:

---

## Relación 1 a 1
- **URL:** https://fun.codelearn.es/theory#course_76_relaci_n_1_a_1
- **Guardado:** 2026-12-17 12:36:26 UTC

Una guerra en las galaxias > Karel Inside > Relación N a M




Relación cardinalidad N a M



Supongamos la siguiente relación:




Cada curso tiene varios alumnos, y algunos alumnos cursan dos o más cursos.




Esta relación es un poco más complicada de establecer en la base de datos, pues un alumno puede cursar varios cursos y, a la vez, un curso es cursado por varios alumnos. Esta relación se denomina de "VARIOS a VARIOS" o bien de N a M.




Necesitamos crear una nueva tabla denominada tabla de relación y que tiene como propósito definir la relación de N a M. La nueva tabla STUDENTS_COURSES contendrá, como mínimo, las claves primarias de ambas tablas (STUDENTS y ​​COURSES). La clave primaria de la nueva tabla la formarán los dos campos conjuntamente y, a su vez, cada uno de ellos por separado será la clave foránea de la tabla STUDENTS y ​​COURSES respectivamente.




Vamos a ver la tabla STUDENTS_COURSES:







Observamos que en esta tabla sólo hay referencias. Cada registro establece una relación entre un registro de la tabla STUDENTS y ​​un registro de la tabla COURSES. Veamos ahora lo que resulta de la unión de los alumnos con los cursos que hace cada uno de ellos:



select S.ID_Student, S.Name, S.First_name, C.ID_Course, C.Title

from STUDENTS_COURSES SC, STUDENTS S, COURSES C

where SC.ID_Student = S.ID_Student and SC.ID_Course  = C.ID_Course



Y en este caso el resultado que obtendríamos sería:







Una lista algo mejor presentada podría ser la que obtendríamos con la siguiente consulta:



select C.Title AS Course , S.First_name || ', ' || S.Name AS Student

from STUDENTS_COURSES SC, STUDENTS S, COURSES C

where SC.ID_Student = S.ID_Student and SC.ID_Course  = C.ID_Course

order by C.Title , S.First_Name , S.Name



Y el resultado sería:







NOTA: La tabla de relación que hemos creado puede contener más información que las claves, si hace falta. Por ejemplo, se podría almacenar la nota que ha obtenido el alumno en cursar el curso.

---

## Reunión Interna - Inner join / on
- **URL:** https://fun.codelearn.es/theory#course_76_reuni_n_interna_inner_join_on
- **Guardado:** 2026-12-17 12:36:26 UTC

Una guerra en las galaxias > Karel Inside > Relación 1 a 1
            
            
              
                
  
  
  
  
  
    
  Cardinalidad Relación 1 a 1
No nos extenderemos demasiado en este tipo de relación, pues no suele suceder con frecuencia. En cualquier caso estas relaciones pueden verse como una relación 1 a N donde la N vale 1, es decir, como una relación padre - hijos donde el hijo es único.
En estos casos, cuando sólo se espera un hijo por registro padre, podemos añadir la clave foránea a cualquiera de las dos tablas que intervienen en la relación, aunque lo más correcto es establecerla en la tabla que NO sea master. A efectos prácticos es igual que la tabla padre apunte a la tabla hija o que sea a la inversa, es decir, que la tabla hija apunte a la tabla padre. Lo único verdaderamente importante es saber cómo se ha establecido la relación para poder "atacar" correctamente la base de datos a la hora de escribir las consultas SQL.

---

## Reunión externa - left outer join / right outer join
- **URL:** https://fun.codelearn.es/theory#course_76_reuni_n_externa_left_outer_join_right_outer_join
- **Guardado:** 2026-12-17 12:36:26 UTC

Una guerra en las galaxias > Karel Inside > Reunión Interna - Inner join / on




Esta cláusula está diseñada para reunir registros de varias tablas. En esta cláusula intervienen las claves primarias y foráneas y no intervienen (o lo hacen en la cláusula WHERE) los filtros propiamente dichos.




Vamos a ver una consulta que planteamos en las fichas de teoría anterior pero, esta vez, usando esta sintaxis. La consulta es la que realiza la reunión entre los profesores y los cursos que imparte cada uno usando INNER JOIN / ON:



SELECT * 

FROM COURSES C INNER JOIN TEACHERS T

ON C.ID_Teacher = T.ID_Teacher



Esto generaría el siguiente resultado:







Si antes hemos dicho que el SGBD realiza el producto cartesiano entre dos tablas y, posteriormente mediante la cláusula WHERE, ignora aquellos registros que no tienen sentido y mostrar que guardan una relación, ahora lo podríamos ver de la siguiente manera: el SGBD recorrerá la tabla hija (COURSES) y, por cada uno, asociará el registro de la tabla padre (TEACHERS) que sastisfaci la cláusula ON.




Para asociar el profesor no es necesario realizar, por cada curso, un recorrido secuencial sobre la tabla TEACHERS hasta encontrarlo, ya que en la cláusula ON estamos indicando su clave primaria, por lo que el motor SQL usará el índice que la clave lleva implícito para localizar un profesor de forma mucho más eficiente (lo podemos imaginar tal y como lo haríamos nosotros para localizar un capítulo concreto de un libro utilizando el índice). Es por tanto, una manera más eficiente de recuperar esta información.




Vamos a ver otro ejemplo de esta cláusula para obtener los cursos en que se ha matriculado el alumno con identificador 1:



SELECT C.Title AS Course

FROM STUDENTS_COURSES SC INNER JOIN COURSES C

ON SC.ID_Course = C.ID_Course

WHERE SC.ID_Student = 1



Generaría el siguiente resultado:







Aquí hemos podido ver como en la cláusula WHERE hemos establecido un filtro propiamente dicho y, en la cláusula ON se establece la condición de reunión que el motor de la BD debe aplicar entre las tablas que se están uniendo.




Veamos un último ejemplo de reunión interna en la que aparecen tres tablas. En este caso queremos obtener la reunión de los alumnos con los cursos que cursa cada uno de ellos.



SELECT C.Title As Course , S.First_name || ', ' || S.Name AS Student

FROM STUDENTS_COURSES SC INNER JOIN STUDENTS S

ON SC.ID_Student = S.ID_Student INNER JOIN COURSES C

ON SC.ID_Course  = C.ID_Course

ORDER BY C.Title , S.First_name , S.Name



El resultado en este caso sería:







Si ahora sobre esta consulta se quisiera reducir el resultado a un curso o un alumno en concreto, se añadiría la pertinente cláusula WHERE con el filtro deseado, justo antes de la cláusula ORDER BY.

---

## El modelo entidad - relación
- **URL:** https://fun.codelearn.es/theory#course_76_el_modelo_entidad_relaci_n
- **Guardado:** 2026-12-17 12:36:26 UTC

Una guerra en las galaxias > Karel Inside > Reunión externa - left outer join / right outer join




La reunión externa puede verse en este caso como una reunión interna donde no es necesario que el registro hijo tenga información de la clave foránea para mostrarse. Por ejemplo, cuando se mostraban los cursos conjuntamente con los profesores que los imparten: como uno de los cursos no tiene profesor asignado (el campo ID_Teacher se encuentra en null), este curso no se muestra, pues no satisface la cláusula ON. La reunión externa ofrece la posibilidad de mostrar estos registros con los campos de la clave foránea a null.




La reunión externa siempre se realizará por la izquierda o por la derecha, una de las dos. De este modo expresamos el deseo de considerar todos los registros de la tabla a la izquierda o a la derecha de la cláusula OUTER JOIN, aunque no se encuentren coincidencias con la otra table según la cláusula ON. Dicho de otro modo, haremos un OUTER JOIN por la izquierda, si la tabla que colocamos a la izquierda es la que tiene claves foráneas con valor null; en cambio, lo haremos por la derecha si la tabla que contiene los valores null se encuentra a la derecha. Veamos la consulta que muestra los cursos y sus profesores, aunque el curso no tenga profesor asignado:



select *

from COURSES C LEFT outer join TEACHERS P 

on C.ID_Teacher = P.ID_Teacher



El resultado que obtendríamos en este caso sería:







Como en este caso usamos LEFT OUTER JOIN, la tabla de la izquierda (COURSES) será considerada por completo aunque no tenga éxito la cláusula ON (en este caso los campos de la tabla situados a la derecha de la cláusula se mostrarán a null).




Invirtiendo el orden de las tablas (ponemos la tabla TEACHERS a la izquierda y la tabla COURSES a la derecha), deberíamos usar el RIGHT OUTER JOIN.




Vamos a ver ahora el conteo sobre reuniones externas. Por ejemplo, podemos contar los alumnos que hay matriculados en cada curso. Si usáramos un INNER JOIN para obtener este resultado, veríamos que los cursos sin alumnos serían ignorados, en vez de aparecer con un 0, como sería de esperar. Por tanto, en este caso habrá que usar una reunión externa:



SELECT C.Title AS Course, COUNT(SC.ID_Student) AS STUDENTS, COUNT(1) AS Records

FROM COURSES C LEFT OUTER JOIN STUDENTS_COURSES SC

ON SC.ID_COURSE = C.ID_COURSE

GROUP BY C.Title



En este caso, el resultado sería:







En la anterior consulta se han contado tanto alumnos como registros, para poder observar la diferencia. La única fila en que estos datos son diferentes es para el curso Advanced SQL. Como la reunión externa devuelve la fila con los datos del alumno a null para los cursos sin alumno, al realizar el recuento de registros el valor es 1 (el registro existe), pero al realizar el recuento del campo ID_Teacher éste es ignorado por la función COUNT pues es null.

---

## Entidades fuertes y débiles
- **URL:** https://fun.codelearn.es/theory#course_76_entidades_fuertes_y_d_biles
- **Guardado:** 2026-12-17 12:36:26 UTC

Una guerra en las galaxias > Karel Inside > El modelo entidad - relación




El modelo entidad-relación es una herramienta para generar el modelo de datos que describe la estructura y relaciones de una BD. Estos modelos, al mismo tiempo, están describiendo una situación real, con elementos reales que se relacionan entre sí. Por ejemplo: la actividad de un almacén de fruta.




Obviamente, no se está describiendo la actividad concreta de, por ejemplo, cargar un camión de fruta, pero si que se está describiendo que, en esta realidad (el almacén de fruta) hay una entidad llamada REPARTIDOR que está relacionada a otra entidad llamada PEDIDO que, a su vez, está relacionada con otra entidad llamada CLIENTES, etc.




El modelo entidad-relación es un diagrama que ayuda a generar la estructura de datos con la que gestionar un problema o actividad real. Una vez este modelo se ha convertido en una estructura dentro de la BD, es decir, las tablas con sus claves primarias y foráneas, mediante SQL es posible mantener el funcionamiento de la actividad alimentando esta base de datos, así como analizar los datos en beneficio de la actividad. Por ejemplo, en el caso del almacén de fruta, la estructura de datos debería permitir registrar pedidos de los clientes pero, también y en consecuencia, obtener las ventas por cliente en un período determinado.




Esta aventura NO tiene el propósito directo de aprender a diseñar modelos entidad-relación (esto lo haremos más adelante ;) ), pero si hacer una primera aproximación. En esencia lo que queremos hacer ahora es plasmar una realidad en forma de entidades relacionadas entre sí que posteriormente será traducido a tablas dentro de una base de datos con sus claves primarias y foráneas.




Vamos a ver, por ejemplo, el modelo entidad-relación simplificado (sin los atributos o campos de cada entidad) que describe la BD de la academia que hemos estado trabajando hasta ahora:






Observamos que existen tres entidad: COURSES, TEACHERS y STUDENTS. También podemos ver la cardinalidad de las relaciones mediante los indicadores que hay a ambos lados de éstas, junto a las entidades que están relacionando.

Para establecer la cardinalidad de las relaciones nos debemos formular las preguntas que responden a esta cuestión. Por ejemplo, supongamos la relación COURSES - TEACHERS y veamos cómo se establece la cardinalidad de esta relación:


 




Un profesor puede impartir diversos cursos. Esto implica que se debe escribir una N junto a la entidad COURSES de esta relación.


Un curso es impartido por un único profesor. Esto implica que se debe escribir un 1 junto a la entidad TEACHERS de esta relación.





Como ya se ha dicho con anterioridad, este tipo de relación implica añadir una clave foránea de la tabla TEACHERS en la tabla COURSES. Es decir, el campo ID_Teacher de la tabla COURSES.




Supongamos ahora la relación COURSES - STUDENTS:





En un curso se matriculan varios alumnos. Esto implica que se debe escribir una M junto a la entidad STUDENTS de esta relación.


Un alumno puede asistir a varios cursos. Esto implica que se debe escribir una N junto a la entidad COURSES de esta relación.





En este momento es interesante hacer notar que se ha utilizado la letra M ya que la N ya se utiliza en el otro lado de la relación. Con ello se indica que es una relación de VARIOS en VARIOS, pudiendo ser N y M de valor diferente para un curso y alumno dado.




Como ya hemos dicho anteriormente, este tipo de relación implica crear la BD una mesa auxiliar llamada tabla de relación.

---

## Funciones
- **URL:** https://fun.codelearn.es/theory#course_76_funciones
- **Guardado:** 2026-12-17 12:36:26 UTC

Una guerra en las galaxias > Karel Inside > Entidades fuertes y débiles




Existen dos tipos de entidades:





las fuertes (también llamadas a veces maestros) que identifican sus registros con una clave propia.


las débiles que dependen de una entidad fuerte para identificar sus registros (o, lo podemos imaginar como una entidad que no tiene sentido sin una entidad fuerte donde apoyarse).





Un ejemplo típico de entidad débil es la entidad LINEAS_FACTURAS que depende del maestro de FACTURAS para identificar sus registros. La cardinalidad de la relación es de 1 a N, pues una factura puede tener varias líneas, mientras que una línea sólo puede pertenecer a una factura.




Pues bien, a la entidad débil LINEAS_FACTURAS la clave primaria será compuesta y en esta estará el campo ID_Factura que, a su vez será también clave foránea de la tabla FACTURAS. El otro campo que formará parte de la clave primaria será, por ejemplo, ID_Linea, de tal manera que para identificar un registro de la entidad LINEAS_FACTURAS se necesita la clave de su maestro (o entidad fuerte) además del ID_Linea. Por ejemplo,




factura: 92054




línea: 3




Identifica la tercera línea de la factura 92054.




La cardinalidad de la relación de una entidad débil con su maestro siempre será de 1 a N. Las entidades débiles se representan en el diagrama entidad-relación con un doble rectángulo:

---

## Insert SQL
- **URL:** https://fun.codelearn.es/theory#course_76_insert_sql
- **Guardado:** 2026-12-17 12:36:26 UTC

Una guerra en las galaxias > Karel Inside > Funciones
            
            
              
                
  
  
  
  
  
    
  A continuación se presentan algunas de las funciones que tenemos disponibles en SQL (concretamente en SQLite) para formatear, cambiar o manipular los resultados obtenidos por las consultas.
En esta ficha sólo introduciremos algunas de las funciones más habituales. Puedes encontrar más información (así como funciones adicionales) en la web oficial de SQLite.
Funciones de agregación SQLite

Nombre
Descripción

AVG
Devuelve la media de los valores no-nulls de un grupo

COUNT
Devuelve el número total de filas de una tabla

MAX
Devuelve el valor máximo de todos los valores de un grupo

MIN
Devuelve el valor mínimo de todos los valores de un grupo

SUM
Devuelve la suma de los valores no-nulls de una columna

GROUP_CONCAT
Concatena los valores no-nulls de una columna

 
 
Funciones de manipulación de Strings SQLite

Nombre
Descripción

SUBSTR
Extrae y devuelve una subcadena con una longitud predefinida comenzando en una posición específica de la cadena dada

TRIM
Devuelve una copia de una cadena para la que se ha eliminado un caracter específico del principio y del final de la cadena dada

LTRIM
Devuelve una copia de una cadena para la que se ha eliminado un caracter específico del principio de la cadena dada

RTRIM
Devuelve una copia de una cadena para la que se ha eliminado un caracter específicos del final de la cadena dada

LENGTH
Devuelve el número de caracteres en una cadena o el número de bytes en un BLOB

REPLACE
Devuelve una copia de una cadena con cada aparición de una subcadena reemplazada por otra subcadena

UPPER
Devuelve una copia de una cadena con todos sus caracteres convertidos a mayúscula

LOWER
Devuelve una copia de una cadena con todos sus caracteres convertidos a minúscula

INSTR
Buscar una subcadena en una cadena y devuelve un entero indicando la posición de la primera aparición de la subcadena

 
Funciones de control de flujo SQLite

Nombre
Descripción

COALESCE
Devuelve el primer argumento no-null

IFNULL
Acepta dos argumentos y devuelve el primer argumento no-null

NULLIF
Devuelve null si el primer argumento es igual al segundo

 
 
Funciones de fecha y tiempo SQLite

Nombre
Descripción

DATE
Calcula la fecha basándose en múltiples modificadores de fecha

TIME
Calcula el tiempo basándose en múltiples modificadores de fecha

DATETIME
Calcula la fecha y el tiempo basándose en uno o más modificadores de fecha

JULIANDAY
Devuelve el día del calendario Juliano, el cual es el número de días desde el mediodía de Greenwich del día 24 de noviembre del año 4714 AC

STRFTIME
Formatea la fecha en función de una cadena de formato

 
 
Funciones matemáticas SQLite

Nombre
Descripción

ABS
Devuelve el valor absoluto de un número

RANDOM
Devuelve un número al azar entre un número entero mínimo y un número entero máximo

ROUND
Redondea un número decimal a una precisión determinada

---

## Update SQL
- **URL:** https://fun.codelearn.es/theory#course_76_update_sql
- **Guardado:** 2026-12-17 12:36:26 UTC

Una guerra en las galaxias > Karel Inside > Insert SQL




La instrucción INSERT permite crear o insertar nuevos registros en una tabla.




Veamos su su sintaxis con un ejemplo práctico: la inserción de un registro en la tabla STUDENTS.



INSERT INTO STUDENTS (ID_Student , Name , First_name ) 

VALUES (7 , 'Tony' , 'Stark') ;



En este comando de inserción podemos ver que los datos de tipo numérico no van entre comas, mientras que los datos de tipo cadena y fecha si que van entre comas simples.




En general la sintaxis de la instrucción INSERT es la siguiente:



INSERT INTO nombre_tabla (lista de campos separados por comas) 

VALUES (lista de datos separados por comas) ;



Donde uno de los datos de la lista VALUES se corresponde y se asigna a cada campo de la tabla en el mismo orden de aparición de la sentencia INSERT.




Se debe mencionar que, si la clave primaria que identifica el registro que se pretende insertar ya la usa otro registro existente en la tabla, el SGBD rechazaría la operación y devolvería un error de "clave primaria duplicada".

---

## Delete SQL
- **URL:** https://fun.codelearn.es/theory#course_76_delete_sql
- **Guardado:** 2026-12-17 12:36:26 UTC

Una guerra en las galaxias > Karel Inside > Update SQL




La instrucción UPDATE permite actualizar registros de una tabla.




Debemos, por tanto, indicar qué registros se quieren actualizar mediante la cláusula WHERE y qué campos mediante la cláusula SET. Además, se deberá indicar qué nuevo dato se guardará en cada campo.




Así, por ejemplo, supongamos que para el curso para el que no había profesor finalmente se ha decidido quién lo impartirá. La sintaxis para actualizar el profesor que impartirá el curso será la siguiente:



UPDATE COURSES

SET ID_Teacher = 2

WHERE ID_Course = 5;



La instrucción anterior asignará un 2 en el campo ID_Teacher de la tabla COURSES en los registros que tengan el campo ID_Course con valor 5. Como sabemos que el campo ID_Course es la clave primaria de la tabla, sólo se modificará un único registro (si es que existe). Obviamente en este caso, como que el campo que se pretende actualizar es la clave foránea de la tabla TEACHERS, si no existe un registro en esta tabla que tenga como identificador el 2, el SGBD devolverá un error de clave no encontrada.




En general la sintaxis de la instrucción UPDATE es la siguiente:



UPDATE nombre_tabla 

SET campo1 = valor1,

    campo2 = valor2,

    ...

    campoN = valorM

WHERE condiciones

---

## Sobre SQLite
- **URL:** https://fun.codelearn.es/theory#course_76_sobre_sqlite
- **Guardado:** 2026-12-17 12:36:26 UTC

Una guerra en las galaxias > Karel Inside > Delete SQL
            
            
              
                
  
  
  
  
  
    
  La instrucción DELETE permite eliminar registros de una tabla.
Su sintaxis es simple, pues sólo tenemos que indicar qué registros queremos eliminar mediante la cláusula WHERE.
La siguiente consulta elimina todos los registros de la tabla STUDENTS los que el nombre termine en ny:
DELETE FROM STUDENTS
WHERE name LIKE '%ny'
En este caso sólo existe un estudiante que cumpla la condición y, por tanto, sólo se eliminará un registro de la base de datos.
En general la sintaxis de la instrucción DELETE es la siguiente:
DELETE FROM nombre_tabla
WHERE condiciones

---

## Instalación SQLite
- **URL:** https://fun.codelearn.es/theory#course_76_instalaci_n_sqlite
- **Guardado:** 2026-12-17 12:36:26 UTC

Una guerra en las galaxias > El banco de datos > Sobre SQLite




SQLite es una base de datos embedida (es decir, icorporada) que se ha convertido en una opción popular para disponer de almacenamiento (local o en el cliente) en los navegadores web y teléfonos móviles.




SQLite no es un motor de bases de datos cliente / servidor (como la mayoría de los otros SGBDs). Por el contrario, SQLite se encuentra embedido en la propia acplicació que lo usa. Esto significa que las aplicaciones que hacen uso de SQLite necesitan menos configuración que las bases de datos de tipo cliente / servidor.




Muchos lenguajes de programación proporcionan enlaces para trabajar con SQLite, incluyendo C, C #, C ++, Java, JavaScript, Ruby, Python y muchos más.




Aunque a menudo se habla de que algunos SGBDs como Oracle, MySQL y SQL Server son los más populares del mundo, SQLite se considera normalmente como el SGBD más desplegado del mundo (entendiendo como desplegado que se encuentra en más sistemas del mundo).




De acuerdo a la web de SQLite, algunos de los lugares donde nos podemos encontrar este SGBD son:





Cada dispositivo Android


Cada dispositivo iOS y cada iPhone


cada Mac


Cada máquina con Windows 10


Cada navegador Firefox, Chrome o Safari


Cada instancia de Skype


Cada instancia de iTunes


PHP y Python


etc.





Tal y como ya hemos dicho, SQLite es un SGBD sin servidor: SQLite escribe y lee directamente de ficheros del disco. Una base de datos completa de SQL con múltiples tablas, índices, disparadores y vistas, se encuentra contenida en un único archivo.




Una de las ventajas principales de SQLite es que no necesita ningún tipo de configuración para hacerlo funcionar (no hay ningún proceso de servidor que se vaya a iniciar, detener o configurar como en las bases de datos cliente / servidor). No hay administrador de bases de datos para dar permisos: SQLite se basa en los permisos de archivo.




Cada distribución de SQLite incluye un programa de línea de comandos que se puede usar para crear bases de datos, definir tablas, insertar o cambiar filas, lanzar consultas o realizar cualquier gestión que haga falta.

---

## Creando una base de datos
- **URL:** https://fun.codelearn.es/theory#course_76_creando_una_base_de_datos
- **Guardado:** 2026-12-17 12:36:26 UTC

Una guerra en las galaxias > El banco de datos > Instalación SQLite




SQLite se encuentra instalado en muchos sistemas operativos por defecto, así que hay bastantes posibilidades de que ya lo tengamos instalado en nuestro equipo (sin saberlo). Por lo tanto, antes de ponernos a instalarlo, puede resultar interesante comprobar que no lo tengamos previamente.




La manera más fácil de averiguarlo consiste en escribir el comando



sqlite3



en la línea de comandos de nuestro ordenador (CMD en los sistemas Windows, Shell en GNU / Linux y Terminal en Mac).




Si SQLite se encuentra instalado en nuestro equipo, al escribir el comando deberíamos ver algo similar a:







Si no se encuentra instalado, habremos recibido un mensaje de "command not found".




Supongamos que no tengamos SQLite instalado: tendremos que descargarlo desde la web oficial (descargaremos el archivo sqlite-tools correspondiente a nuestra plataforma).




Una vez descargado tendremos que Extraer el archivo ZIP para proceder a la instalación:



Si tenemos un sistema Windows, extraeremos los contenidos del archivo ZIP en una carpeta llamada sqlite y añadiremos esta carpeta a la variable de entorno PATH (para poder invocar el comando SQLite3 desde la consola de comandos de Windows). Sin embargo, también podremos invocar la línea de comandos haciendo doble click en el archivo sqlite3.exe

---

## Adjuntando una base de datos
- **URL:** https://fun.codelearn.es/theory#course_76_adjuntando_una_base_de_datos
- **Guardado:** 2026-12-17 12:36:27 UTC

Una guerra en las galaxias > El banco de datos > Creando una base de datos




SQLite no usa un comando CREATE DATABASE como la mayoría de los otros SGBDs (como MySQL, SQL Server, etc.).




SQLite nos da la opción de crear una nueva base de datos (o abrir una existente) cada vez que iniciamos la utilidad de línea de comandos. Cuando usamos sqlite3 para iniciar la utilidad de la línea de comandos, podemos añadir el nombre de una base de datos. Si existe un archivo de base de datos con ese nombre, se abrirá la base de datos. Si no existe, se creará una nueva base de datos con ese nombre.




En otras palabras, para crear una nueva base de datos a SQLite, simplemente hay que escribir sqlite3 seguido del nombre del archivo que queremos usar como base de datos. Por ejemplo, la siguiente sentencia crea una nueva base de datos music.db:







Este código crea un archivo de base de datos en el directorio actual. Para crear la base de datos en otro directorio, simplemente escribiremos la ruta:







Hay que fijarse en que los comandos SQLite terminan en un punto-y-coma (;). Esto le indica a SQLite que el pedido está completa y que ya se puede ejecutar. Si olvidamos de poner el; veremos que aparece un prompt de continuación (como ...>), lo que significa que SQLite está a la espera de que introduzcamos más informaciones. Simplemente deberemos escribir; y pulsar ENTER para ejecutar el comando.




Para comprobar que la base de datos se ha creado correctamente podemos usar el comando .databases:







(O también podemos navegar al directorio para comprobar que el archivo está presente).




Observamos que el ejemplo de arriba empieza por sqlite>: este es el prompt de la línea de comandos. También notarás que no hemos incluido el ; al final del comando. Esto es así porque los comandos que comienzan con un punto (como .databases) NO NECESITAN ;




Ahora mismo el archivo de la base de datos es un archivo en blanco.

---

## Crear una tabla
- **URL:** https://fun.codelearn.es/theory#course_76_crear_una_tabla
- **Guardado:** 2026-12-17 12:36:27 UTC

Una guerra en las galaxias > El banco de datos > Adjuntando una base de datos




También podemos usar el comando ATTACH DATABASE para crear una base de datos desde la utilidad de comandos de SQLite.




Cuando usamos este comando, es necesario proporcionar un nombre de archivo para la base de datos, así como un alias. Si el archivo ya existe, se adjuntará esta base de datos. De lo contrario el archivo se creará.




Adjuntar y separar una base de datos puede resultar útil para trasladar esta base de datos de un SGBD a otro de forma segura.




A continuación se presenta un ejemplo de uso de ATTACH DATABASE para crear una base de datos:







A continuación podemos revisar la lista de bases de datos usando el comando .databases:







De manera similar, podemos separar una base de datos de la conexión con el comando DETACH DATABASE. Si después de este pedido volvemos a mostrar las conexiones veremos que nuestra base de datos ya no estará disponible.

---

## Insertar información
- **URL:** https://fun.codelearn.es/theory#course_76_insertar_informaci_n
- **Guardado:** 2026-12-17 12:36:27 UTC

Una guerra en las galaxias > El banco de datos > Crear una tabla
            
            
              
                
  
  
  
  
  
    
  Para crear una tabla a SQLite usaremos la sentencia CREATE TABLE.
Ejecutar esta sentencia crea una tabla en la base de datos actual. Cuando creamos una tabla, también especificamos las columnas que ésta contendrá, así como sus tipos de datos.
Por ejemplo, el siguiente código crea una tabla llamada Artists:

Esto crea una tabla con dos columnas (denominadas ArtistId y ArtistName).
La columna ArtistId tiene un tipo INTEGER (entero) y la columna ArtistName tiene un tipo TEXT (cadena). Cuando usamos NOT NULL estamos especificando que la columna debe contener un valor para cada registro.
También hemos especificado que la columna ArtistId es la clave primaria. Esta será la columna de identificador único para la mesa.
Si queremos verificar que la tabla se ha creado, podemos usar el comando .tables:

También podemos usar el comando .schema para ver los detalles de la tabla. Para usar este comando, escribir .schema seguido del nombre de la tabla:

Y el resultado que veríamos sería:

---

## Creando Relaciones
- **URL:** https://fun.codelearn.es/theory#course_76_creando_relaciones
- **Guardado:** 2026-12-17 12:36:27 UTC

Una guerra en las galaxias > El banco de datos > Creando Relaciones




SQLite, al tratarse de un SGBD relacional, soporta la creación de relaciones de igual manera que lo hacen otros SGBDs relacionales. Esto significa que podemos crear múltiples tablas y luego relacionarlas unas con otras a través de relaciones.




Una relación es donde tenemos múltiples tablas que contienen información relacionada y la información se encuentra conectada por un valor común que se encuentra almacenado en ambas tablas.




El siguiente diagrama muestra esta idea:







 




Vamos a añadir una nueva tabla llamada Albums y luego la relacionaremos con la tabla Artists a través de una relación. Haciendo esto conseguiremos ver a qué artista pertenece un álbum concreto. Vamos pues a crear esta nueva tabla:







La creación de esta nueva tabla es muy similar a como lo hemos hecho con la tabla Artists pero aquí hemos añadido FOREIGN KEY (ArtistId) REFERENCES Artists (ArtistId) al final de la sentencia.




Esto crea una restricción de clave foránea en la columna Albums.Artistid, lo que significa que cualquier información que se añada en esta columna debe tener correspondencia a un valor de la columna Artists.ArtistId. Si no hacemos esto, sería posible tener un álbum que no perteneciera a ningún artista. En otras palabras, podríamos tener registros huérfanos en la base de datos, lo cual no es nunca bueno si queremos mantener la integridad referencial de la base de datos.




Ahora, si ejecutamos el comando .tables, deberíamos ver las dos tablas en la base de datos:







Una vez hemos creado la tabla con su clave foránea, podemos probar que todo funciona intentando introducir un dato erróneo, como por ejemplo, insertando un álbum con un ArtistId que no se corresponda a ninguna ArtistId de la tabla Artists:







Y obtendríamos un resultado como el siguiente:







Esto se debe a que la restricción de clave foránea ha impedido la inserción del valor erróneo.



¡IMPORTANTE! Si no has recibido un mensaje de error al insertar datos erróneos, hay que comprobar las configuraciones. Ejecuta el siguiente comando: PRAGMA foreign_keys; Si el resultado es 0 significa que las restricciones de clave foránea se encuentran deshabilitadas. De hecho, este es el comportamiento por defecto de SQLite (por temas de retrocompatibilidad). Para activar la restricción de clave foránea hay que escribir el comando: PRAGMA foreign_keys = ON; Ahora al ejecutar de nuevo el comando PRAGMA foreign_keys; deberíamos obtener un 1, lo que indica que las restricciones de clave foránea se encuentran activas y, por tanto, que recibiremos un mensaje de error al intentar insertar un dato erróneo.

---

## Alterando una tabla (I)
- **URL:** https://fun.codelearn.es/theory#course_76_alterando_una_tabla_i
- **Guardado:** 2026-12-17 12:36:27 UTC

Una guerra en las galaxias > El banco de datos > Creando Relaciones
            
            
              
                
  
  
  
  
  
    
  SQLite, al tratarse de un SGBD relacional, soporta la creación de relaciones de igual manera que lo hacen otros SGBDs relacionales. Esto significa que podemos crear múltiples tablas y luego relacionarlas unas con otras a través de relaciones.
Una relación es donde tenemos múltiples tablas que contienen información relacionada y la información se encuentra conectada por un valor común que se encuentra almacenado en ambas tablas.
El siguiente diagrama muestra esta idea:

 
Vamos a añadir una nueva tabla llamada Albums y luego la relacionaremos con la tabla Artists a través de una relación. Haciendo esto conseguiremos ver a qué artista pertenece un álbum concreto. Vamos pues a crear esta nueva tabla:

La creación de esta nueva tabla es muy similar a como lo hemos hecho con la tabla Artists pero aquí hemos añadido FOREIGN KEY (ArtistId) REFERENCES Artists (ArtistId) al final de la sentencia.
Esto crea una restricción de clave foránea en la columna Albums.Artistid, lo que significa que cualquier información que se añada en esta columna debe tener correspondencia a un valor de la columna Artists.ArtistId. Si no hacemos esto, sería posible tener un álbum que no perteneciera a ningún artista. En otras palabras, podríamos tener registros huérfanos en la base de datos, lo cual no es nunca bueno si queremos mantener la integridad referencial de la base de datos.
Ahora, si ejecutamos el comando .tables, deberíamos ver las dos tablas en la base de datos:

Una vez hemos creado la tabla con su clave foránea, podemos probar que todo funciona intentando introducir un dato erróneo, como por ejemplo, insertando un álbum con un ArtistId que no se corresponda a ninguna ArtistId de la tabla Artists:

Y obtendríamos un resultado como el siguiente:

Esto se debe a que la restricción de clave foránea ha impedido la inserción del valor erróneo.
¡IMPORTANTE! Si no has recibido un mensaje de error al insertar datos erróneos, hay que comprobar las configuraciones. Ejecuta el siguiente comando: PRAGMA foreign_keys; Si el resultado es 0 significa que las restricciones de clave foránea se encuentran deshabilitadas. De hecho, este es el comportamiento por defecto de SQLite (por temas de retrocompatibilidad). Para activar la restricción de clave foránea hay que escribir el comando: PRAGMA foreign_keys = ON; Ahora al ejecutar de nuevo el comando PRAGMA foreign_keys; deberíamos obtener un 1, lo que indica que las restricciones de clave foránea se encuentran activas y, por tanto, que recibiremos un mensaje de error al intentar insertar un dato erróneo.

---

## Alterando una tabla (II)
- **URL:** https://fun.codelearn.es/theory#course_76_alterando_una_tabla_ii
- **Guardado:** 2026-12-17 12:36:27 UTC

Una guerra en las galaxias > El banco de datos > Alterando una tabla (II)




SQLite no permite usar cláusulas como ALTER COLUMN y ADD CONSTRAINT, que son parte del estándar SQL. Sin embargo, existen formas alternativas para hacer estas acciones en SQLite.




 



Alterando una columna



Supongamos que queremos cambiar el nombre de una columna de Year a ReleaseDate. Además, también queremos eliminar una restricción de NOT NULL.




Para ello podemos crear una nueva tabla basada en la tabla vieja (con la definición de la nueva columna), llenar esta nueva tabla con la información de la tabla vieja y, una vez hecho, eliminar la tabla vieja y renombrar la nueva tabla como la vieja.




Vamos a hacer esto paso a paso:



Crear una nueva tabla



En primer lugar, creamos la nueva tabla (observa que hemos cambiado el nombre de la columna de Year a ReleaseDate):







Por tanto, ahora tenemos las siguientes tablas en nuestra base de datos:







 



Insertar información



Ahora hay que insertar la información de la tabla vieja a la nueva tabla.




Usaremos una sentencia INSERT combinada con una consulta SELECT para recuperar la información a insertar en la nueva tabla:







Podemos verificar que la información se ha insertado correctamente consultando el contenido de la nueva tabla:




 



Eliminar la tabla vieja



Finalmente hay que decidir si se quiere conservar, modificar o eliminar la antigua tabla.




De momento, no veremos esto y dedicaremos más explicaciones más adelante.

---

## Alterando una tabla (III)
- **URL:** https://fun.codelearn.es/theory#course_76_alterando_una_tabla_iii
- **Guardado:** 2026-12-17 12:36:27 UTC

Una guerra en las galaxias > El banco de datos > Alterando una tabla (II)
            
            
              
                
  
  
  
  
  
    
  SQLite no permite usar cláusulas como ALTER COLUMN y ADD CONSTRAINT, que son parte del estándar SQL. Sin embargo, existen formas alternativas para hacer estas acciones en SQLite.
 
Alterando una columna
Supongamos que queremos cambiar el nombre de una columna de Year a ReleaseDate. Además, también queremos eliminar una restricción de NOT NULL.
Para ello podemos crear una nueva tabla basada en la tabla vieja (con la definición de la nueva columna), llenar esta nueva tabla con la información de la tabla vieja y, una vez hecho, eliminar la tabla vieja y renombrar la nueva tabla como la vieja.
Vamos a hacer esto paso a paso:
Crear una nueva tabla
En primer lugar, creamos la nueva tabla (observa que hemos cambiado el nombre de la columna de Year a ReleaseDate):

Por tanto, ahora tenemos las siguientes tablas en nuestra base de datos:

 
Insertar información
Ahora hay que insertar la información de la tabla vieja a la nueva tabla.
Usaremos una sentencia INSERT combinada con una consulta SELECT para recuperar la información a insertar en la nueva tabla:

Podemos verificar que la información se ha insertado correctamente consultando el contenido de la nueva tabla:
 
Eliminar la tabla vieja
Finalmente hay que decidir si se quiere conservar, modificar o eliminar la antigua tabla.
De momento, no veremos esto y dedicaremos más explicaciones más adelante.

---

## Eliminando una tabla
- **URL:** https://fun.codelearn.es/theory#course_76_eliminando_una_tabla
- **Guardado:** 2026-12-17 12:36:28 UTC

Una guerra en las galaxias > El banco de datos > Eliminando una tabla




Para eliminar una tabla en SQLite podemos usar la sentencia DROP TABLE.




Ejecutar esta sentencia eliminará una tabla de la base de datos, es decir, será completamente borrada del esquema de la base de datos así como del archivo que almacena la base de datos en el disco. Así pues, ¡la información no se podrá recuperar de ninguna manera! Los índices y los disparadores asociados a esta tabla también se eliminarán.




Vamos a ver esto en práctica. De entrada comprobamos qué tablas tenemos en la base de datos:







Vemos que aparecen un par de tablas de prueba que hemos generado en fichas de teoría anteriores, así que vamos a eliminarlas.




El siguiente código elimina la tabla Albums1:







Si después de ejecutar este código volvemos a mirar qué tablas hay en nuestra base de datos observaremos que se ha producido un cambio:







La tabla ya no está.




También podemos usar la cláusula IF EXISTS para comprobar que la tabla existe antes que el SQLite pruebe a borrarla. Hacer esto impide cualquier error que se pueda generar en el caso de que la table no exista.




Empezamos probando de eliminar una tabla que no exista SIN usar la cláusula IF EXISTS:







En este caso obtendríamos el siguiente resultado:







Vamos pero a probar la misma consulta pero esta vez llevando a cabo la comprobación de si existe:







Esta vez el resultado sería:







Vemos que no ha pasado nada, pero aún más importante: no se ha producido ningún error.




Para terminar nos podríamos preguntar que pasaría si intentáramos eliminar una tabla que contuviera claves primarias, y existieran claves foráneas relacionadas.




¡Probemos!







El resultado sería:







Como era de esperar, el comando ha fallado. Así que si necesitamos eliminar una tabla, ¡antes hay que haber eliminado cualquier tabla asociada!

---

## Eliminando una base de datos
- **URL:** https://fun.codelearn.es/theory#course_76_eliminando_una_base_de_datos
- **Guardado:** 2026-12-17 12:36:28 UTC

Una guerra en las galaxias > El banco de datos > Eliminando una tabla
            
            
              
                
  
  
  
  
  
    
  Para eliminar una tabla en SQLite podemos usar la sentencia DROP TABLE.
Ejecutar esta sentencia eliminará una tabla de la base de datos, es decir, será completamente borrada del esquema de la base de datos así como del archivo que almacena la base de datos en el disco. Así pues, ¡la información no se podrá recuperar de ninguna manera! Los índices y los disparadores asociados a esta tabla también se eliminarán.
Vamos a ver esto en práctica. De entrada comprobamos qué tablas tenemos en la base de datos:

Vemos que aparecen un par de tablas de prueba que hemos generado en fichas de teoría anteriores, así que vamos a eliminarlas.
El siguiente código elimina la tabla Albums1:

Si después de ejecutar este código volvemos a mirar qué tablas hay en nuestra base de datos observaremos que se ha producido un cambio:

La tabla ya no está.
También podemos usar la cláusula IF EXISTS para comprobar que la tabla existe antes que el SQLite pruebe a borrarla. Hacer esto impide cualquier error que se pueda generar en el caso de que la table no exista.
Empezamos probando de eliminar una tabla que no exista SIN usar la cláusula IF EXISTS:

En este caso obtendríamos el siguiente resultado:

Vamos pero a probar la misma consulta pero esta vez llevando a cabo la comprobación de si existe:

Esta vez el resultado sería:

Vemos que no ha pasado nada, pero aún más importante: no se ha producido ningún error.
Para terminar nos podríamos preguntar que pasaría si intentáramos eliminar una tabla que contuviera claves primarias, y existieran claves foráneas relacionadas.
¡Probemos!

El resultado sería:

Como era de esperar, el comando ha fallado. Así que si necesitamos eliminar una tabla, ¡antes hay que haber eliminado cualquier tabla asociada!

---

## Exportando datos a un fichero CSV
- **URL:** https://fun.codelearn.es/theory#course_76_exportando_datos_a_un_fichero_csv
- **Guardado:** 2026-12-17 12:36:28 UTC

Una guerra en las galaxias > El banco de datos > Eliminando una base de datos




Para eliminar una base de datos en SQLite sólo hay que eliminarla del sistema de archivos. Es decir, como SQLite no usa las sentencias CREATE DATABASE ni DROP DATABASE como la mayoría de otros sistemas de gestión de bases de datos, bastará con eliminar el archivo de la base de datos de nuestro sistema de ficheros para borrar completamente la base de datos.




Si no conocemos el nombre o la ruta de la base de datos, bastará con ejecutar el comando .databases:







Una vez sabemos su ubicación podemos navegar y borrar el archivo.




A menudo también nos puede interesar separar (detach) una base de datos de la conexión actual: esto no la borrará, simplemente la hará desaparecer de nuestra conexión a SQLite.




Podemos separar una base de datos utilizando la sentencia DETACH y el alias de la base de datos:







Si usamos el comando .databases para ver las bases de datos de la conexión actual de SQLite, veremos que la base de datos Movies ya no aparece:

---

## Importando datos de un fichero CSV (I)
- **URL:** https://fun.codelearn.es/theory#course_76_importando_datos_de_un_fichero_csv_i
- **Guardado:** 2026-12-17 12:36:28 UTC

Una guerra en las galaxias > El banco de datos > Exportando datos a un fichero CSV




Podemos exportar datos de una base de datos SQLite a un archivo CSV (comma separated values). Podemos exportar una tabla entera o el resultado de una consulta.




Vamos a verlo a través de un ejemplo:







Si analizamos este fragmento de código vemos que:





Primero, habilitamos las cabeceras. Esto provocará que los nombres de las columnas se utilicen como cabeceras del archivo CSV. Esto es opcional y si deshabilitamos las cabeceras, el archivo CSV simplemente no contendrá ninguna.


A continuación activamos el modo CSV.


La línea que empieza por .once provoca que la salida se redirija hacia un archivo CSV.


Lo último que hacemos es escribir la consulta a llevar a cabo.





Después de ejecutar la consulta, el archivo CSV contendría lo siguiente:

---

## Importando datos de un fichero CSV (II)
- **URL:** https://fun.codelearn.es/theory#course_76_importando_datos_de_un_fichero_csv_ii
- **Guardado:** 2026-12-17 12:36:28 UTC

Una guerra en las galaxias > El banco de datos > Importando datos de un fichero CSV (I)




De igual forma que hemos podido exportar datos de nuestra base de datos a un archivo CSV, también podemos importar información desde un archivo CSV.




Para importar datos utilizaremos el comando .import, el qual acepta el nombre de un archivo, así como el nombre de una tabla. El nombre del archivo es desde donde se leerá la información, y el nombre de la tabla es donde irá a parar esta información. Si la tabla no existe, ésta se creará automáticamente (basándose en el contenido del archivo CSV).




El siguiente ejemplo importa el contenido de un archivo CSV a una tabla que aún no existe:







Hay que asegurarse de que hemos usado el comando .mode csv antes de .import, pues así evitamos que SQLite interprete el archivo de entrada como si fuera otro formato.




Después de ejecutar este comando, podríamos lanzar el comando .tables para listar las tablas actuales de la base de datos:







La nueva tabla (Catalog) se ha creado y, si ejecutamos una consulta SELECT podemos ver su contenido:







Y si ahora comprobamos el esquema de la tabla veríamos lo siguiente:

---

## Hacer una copia de seguridad de una base de datos
- **URL:** https://fun.codelearn.es/theory#course_76_hacer_una_copia_de_seguridad_de_una_base_de_datos
- **Guardado:** 2026-12-17 12:36:28 UTC

Una guerra en las galaxias > El banco de datos > Importando datos de un fichero CSV (II)




También podemos importar el archivo CSV a una tabla ya existente. Tan sólo tendremos que crear una tabla con las definiciones de columnas apropiadas y luego ejecutar el comando de importación.




No obstante, ¡recuerda eliminar cualquier cabecera que pueda haber en el archivo antes! Cuando importamos una tabla TODAS las líneas del archivo se interpretarán como filas de una tabla. Así que, si el archivo incluye cabeceras, estas se convertirán en información de nuestra tabla.




Vamos a crear una nueva tabla y llenarla con la información de un archivo CSV. Comenzaremos viendo el contenido del archivo:







Y luego creamos la nueva tabla y verificamos que existe:










A continuación utilizamos el comando .import para importar los datos del archivo CSV:







Y, por último, lanzamos una consulta para ver el contenido de la tabla actualizado:

---

## Subconsultas SQLite
- **URL:** https://fun.codelearn.es/theory#course_76_subconsultas_sqlite
- **Guardado:** 2026-12-17 12:36:28 UTC

Una guerra en las galaxias > ¡Hacia las estrellas! > Subconsultas SQLite




Una subconsulta es una consulta SQL que se encuentra nidada dentro de una consulta más larga / grande.




Podemos encontrar subconsultas en:





Una cláusula SELECT


Una cláusula FROM


Una cláusula WHERE





 




Aunque lo más habitual suele ser ubicar la subconsulta en la cláusula WHERE de otra sentencia SELECT.




Podemos usar los operadores de comparación (como por ejemplo >, < o =) y los operadores IN y NOT IN, así como EXISTS.




La subconsulta se ejecutará antes de que su consulta padre, de tal manera que los resultados de la subconsulta se pasarán a la consulta padre.




Vamos a ver la sintaxis:







Por ejemplo, supongamos que tenemos una tabla de trabajadores (employees) donde tenemos almacenada su infomación (ID, nombre, apellido y salario), y queremos recuperar el nombre y apellidos de aquellos trabajadores que tengan un salario superior a la media del salario de todos los trabajadores. Parece claro que, para obtener el resultado deseado es necesario, en primer lugar, saber cuál es el salario medio de todos los trabajadores: es un ejemplo claro de necesidad de una subconsulta:

---

## Vistas de tablas SQLite (I)
- **URL:** https://fun.codelearn.es/theory#course_76_vistas_de_tablas_sqlite_i
- **Guardado:** 2026-12-17 12:36:28 UTC

Una guerra en las galaxias > ¡Hacia las estrellas! > Subconsultas SQLite
            
            
              
                
  
  
  
  
  
    
  Una subconsulta es una consulta SQL que se encuentra nidada dentro de una consulta más larga / grande.
Podemos encontrar subconsultas en:

Una cláusula SELECT
Una cláusula FROM
Una cláusula WHERE

 
Aunque lo más habitual suele ser ubicar la subconsulta en la cláusula WHERE de otra sentencia SELECT.
Podemos usar los operadores de comparación (como por ejemplo >, < o =) y los operadores IN y NOT IN, así como EXISTS.
La subconsulta se ejecutará antes de que su consulta padre, de tal manera que los resultados de la subconsulta se pasarán a la consulta padre.
Vamos a ver la sintaxis:

Por ejemplo, supongamos que tenemos una tabla de trabajadores (employees) donde tenemos almacenada su infomación (ID, nombre, apellido y salario), y queremos recuperar el nombre y apellidos de aquellos trabajadores que tengan un salario superior a la media del salario de todos los trabajadores. Parece claro que, para obtener el resultado deseado es necesario, en primer lugar, saber cuál es el salario medio de todos los trabajadores: es un ejemplo claro de necesidad de una subconsulta:

---

## Vistas de tablas SQLite (II)
- **URL:** https://fun.codelearn.es/theory#course_76_vistas_de_tablas_sqlite_ii
- **Guardado:** 2026-12-17 12:36:28 UTC

Una guerra en las galaxias > ¡Hacia las estrellas! > Vistas de tablas SQLite (I)
            
            
              
                
  
  
  
  
  
    
  Una vista es una consulta que se presenta como una tabla (virtual) a partir de un conjunto de tablas en una base de datos relacional. La mayoría de SGBDs soportan la creación y manipulación de vistas.
Las vistas tienen la misma estructura que una tabla: filas y columnas. La única diferencia es que sólo se almacena la definición, no los datos. Los datos se recuperan mediante una consulta a una vista, se presentan igual que los de una tabla.
De hecho, si no se sabe que se está trabajando con una vista, nada hace suponer que sea así.
Tal y como ocurre con las tablas, se pueden hacer inserciones, actualizar, borrar y seleccionar los datos de una vista. Cabe decir que, aunque SIEMPRE se pueden seleccionar los datos de una vista, a veces hay restricciones para realizar el resto de operaciones sobre las vistas.
Una vista se especifica a través de una expresión de consulta (una sentencia SELECT), que la calcula y que puede realizarse sobre una o más tablas.
Las vistas se crean cuando se necesitan hacer varias sentencias para devolver una tabla final. Los contenidos de una tabla son persistentes (se encuentran almacenados) mientras que los contenidos de una vista son dinámicos (se generan al abrir la vista).
A menudo las vistas se usan para centrar, simplificar y personalizar la percepción de la base de datos para cada usuario. Las vistas también pueden utilizarse como mencanisme de seguridad, que permiten a los usuarios obtener acceso a los datos por medio de la vista, pero no les concede permiso para obtener acceso directo a las tablas base que hay "por detrás" de las vistas.
La sintaxis para crear una vista en SQLite es la siguiente:
CREATE [TEMP] VIEW view_name AS SELECT query_statement
Donde view_name es el nombre que queremos asignar a la vista y query_statement es la consulta de selección que generará la vista.

---

## Transacciones (II)
- **URL:** https://fun.codelearn.es/theory#course_76_transacciones_ii
- **Guardado:** 2026-12-17 12:36:28 UTC

Una guerra en las galaxias > ¡Hacia las estrellas! > Vistas de tablas SQLite (II)




Vamos a ver ejemplos de vistas y su uso.




Empezaremos creando una tabla:







Y seguidamente vamos a crear una vista sobre la tabla company que se dirá my_view:



CREATE VIEW my_view 

AS SELECT * FROM company;



Ahora, una vez creada la vista, la podemos usar como cualquier otra tabla de la base de datos:







Veamos otro ejemplo. Queremos crear una nueva vista sobre la tabla company, pero esta vez la consulta que generará la vista tendrá alguna restricción:



CREATE VIEW my_view1 

AS SELECT * 

FROM company

WHERE yr_tran > 100000;



De nuevo, ya podemos utilizar esta vista como cualquier tabla para lanzar nuestras consultas:







Si queremos ver las vistas que hay en nuestra base de datos, podemos usar el comando .tables (¡cuidado! el resultado del comando no diferencia entre tablas y vistas: habrá pues que asignar nombres que nos puedan dar "pistas"!).







Finalmente, si en algún momento Queremos eliminar una vista de Nuestra base de datos Podemos usar el comando DROP VIEW:



DROP VIEW view_name;

---

## Índices (I)
- **URL:** https://fun.codelearn.es/theory#course_76_ndices_i
- **Guardado:** 2026-12-17 12:36:28 UTC

Una guerra en las galaxias > ¡Hacia las estrellas! > Transacciones (II)
            
            
              
                
  
  
  
  
  
    
  Vamos a ver algunos ejemplos simples de transacciones.
Ejemplo 1
Supongamos que tenemos una tabla COMPANY con los siguientes registros:

Ahora lanzaremos una transacción que se encargará de eliminar todos los registros de la tabla que tengan el valor 25 en el campo AGE. Justo hacer esta consulta desharemos los cambios mediante el comando ROLLBACK:

Si lanzamos una consulta SELECT para volver a ver el contenido de la tabla, observaremos que, a pesar de haber hecho el DELETE, la tabla mantiene su estado original pues el ROLLBACK ha deshecho los cambios provocados por el borrado:

 
Ejemplo 2
Supongamos que seguimos trabajando con la tabla COMPANY con los mismos registros que antes. Ahora iniciaremos una nueva transacción y lanzaremos la consulta para eliminar los trabajadores de 25 años:

Esta vez, hemos confirmado el resultado de la transacción con el comando COMMIT, por tanto, al consultar el contenido actual de la tabla veremos lo siguiente:

 
Ejemplo 3
Seguidamente veremos un ejemplo algo más compllicado. Comenzaremos creando dos nuevas tablas: accounts y account_changes para hacer la demostración.
Empezaremos usando la sentencia CREATE TABLE para crear las dos nuevas tablas:
CREATE TABLE IF NOT EXISTS accounts (
    account_no INTEGER PRIMARY KEY NOT NULL,
    balance    DECIMAL NOT NULL DEFAULT 0
);
 
CREATE TABLE IF NOT EXISTS account_changes(
    account_no integer not null,
    flag text not null,
    amount decimal not null,
    changed_at text not null
);
A continuación insertaremos unos pocos datos en la tabla accounts:
INSERT INTO accounts (account_no, balance)
VALUES (100, 20100);
 
INSERT INTO accounts (account_no,balance)
VALUES (200, 10100);
Si ahora consultamos el contenido de la tabla accounts con una sentencia SELECT veremos lo siguiente:
 
Finalmente construiremos una transacción que constará de varias acciones. Concretamente, queremos transferir 1000 desde la cuenta 100 hasta la cuenta 200, y escribir los cambios que se han producido en la tabla account_changes. Llevaremos a cabo todas estas actividades en una sola transacción:
BEGIN TRANSACTION;
 
UPDATE accounts
SET balance = balance - 1000
WHERE account_no = 100;
 
UPDATE accounts
SET balance = balance + 1000
WHERE account_no = 200;
 
INSERT INTO account_changes(account_no,flag,amount,changed_at) 
values(100,'-',1000,datetime('now'));
 
INSERT INTO account_changes(account_no,flag,amount,changed_at) 
values(200,'+',1000,datetime('now'));
 
COMMIT;
Si ahora observamos el contenido de las tablas account y account_changes podremos ver que se han llevado a cabo todos los cambios:
Tabla accounts

Tabla account_changes

---

## Índices (III)
- **URL:** https://fun.codelearn.es/theory#course_76_ndices_iii
- **Guardado:** 2026-12-17 12:36:28 UTC

Una guerra en las galaxias > ¡Hacia las estrellas! > Índices (I)
            
            
              
                
  
  
  
  
  
    
  A menudo sucede que las consultas SQLite tardan demasiado en ejecutarse. Existe un mecanismo para mejorar el rendimiento de algunas de las consultas que usamos de manera más frecuente.
Cuando definimos una tabla en SQLite tenemos la opción de marcar una columna de tipo INTEGER como AUTO_INCREMENT PRIMARY KEY, o usar la columna ROWID por defecto como clave primaria de la tabla. Cuando añadimos nuevos registros en la tabla, este valor que es único, se va almacenando de manera incremental en la base de datos. El hecho de que los elementos de la tabla se encuentren organizados de esta manera ordenada permite hacer un tipo de búsqueda llamado búsqueda binaria (binary search) en vez de un recorrido (scan) por la tabla a la hora de buscar una información que nos interesa. Aunque todavía no conocemos nada sobre costes de algoritmos, podemos hacer una pequeña aproximación de porqué una búsqueda es mejor que la otra:
-> Búsqueda por recorrido de la tabla: iremos desde el principio hacia delante buscando el elemento que cumpla tener como clave primaria la que nos han dado. Por lo tanto, si la tabla tiene 1000 elementos, en el peor de los casos tendremos que hacer 1.000 comparaciones para encontrar el elemento que buscamos, pero en el mejor de los casos sólo tendremos una comparación (cuando el elemento esté situado en la primera posición ). Esto, en el mundo de la algoritmia y la programación se suele llamar coste del algoritmo, y hace referencia al número de instrucciones "con peso" que tendrá que hacer el programa para resolver el problema. El coste de un algoritmo de scan suele denotar como O(n), que significa que el coste del algoritmo depende del tamaño de los datos a analizar (n).
-> Búsqueda binaria: en el caso de tratar datos ordenados, la búsqueda binaria es más óptima. La búsqueda binaria consiste en empezar a mirar por la mitad de los datos y comparar el índice que buscamos con el índice de la mitad de la tabla. Si nuestro índice es más pequeño que éste, seguiremos buscando sólo hacia la mitad inferior de la tabla; en cambio, si nuestro índice es mayor que la mitad, seguiremos buscando sólo hacia la mitad superior de la tabla. En esta nueva búsqueda el funcionamiento será el mismo, de la mitad que nos queda, comenzaremos comparando nuestro índice con el elemento que se encuentra en la mitad de los datos que nos quedan, y así iremos continuando. Podemos ver que el caso mejor es que el elemento que estamos buscando esté en medio de la tabla (por lo tanto, es el que encontramos la primera vez que buscamos), pero en el caso peor, habremos hecho muchas menos comparaciones que en el escaneo. Concretamente, se puede demostrar matemáticamente que tendremos un coste O(log n), que es inferior a O(n).
Para asegurar que un algoritmo O(log n) es mejor en tiempo que un O(n) podemos ver la representación gráfica de las dos funciones, donde el eje x se corresponde al tamaño del conjunto de datos a tratar y el eje y se corresponde al número de instrucciones para resolver el problema:

Como se puede observar la gráfica para la función O(log n) se encuentra por debajo de la gráfica O(n), por lo tanto, se trata de un algoritmo mejor.

---


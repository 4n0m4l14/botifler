# Lore de la aventura: Perdidos en el Espacio (C++) (id=34)

## Teoría C++ 1: ¿Qué es C++?
- **URL:** https://fun.codelearn.es/theory#course_34_teor_a_c_1_qu_es_c
- **Guardado:** 2026-12-17 12:36:20 UTC

El Segundo Mundo de los Tipos de Datos > La Tierra de los Diccionarios > MÉTODO GET ()
            
            
              
                
  
  
  
  
  
    
  Método get()
Existe un método de los diccionarios llamado get() que permite recuperar la información asociada a una clave o, si la clave no existe en el diccionario, recupera un valor por defecto. Un ejemplo de uso de este método podría ser:
>>> d = {}
>>> x = d.get("hola", 1)
>>> print(x)
1
Como no existe la clave “hola”, a x se le asigna el valor 1 por defecto.
 
>>> d["adios"] = "pepito"
>>> x = d.get("adios", 1)
>>> print(x)
pepito 
Como la clave “adios” sí existe, el valor por defecto no se asigna a x y toma “pepito” como valor asociado a la clave “adios”.

---

## Teoría C++ 2: El compilador de C++
- **URL:** https://fun.codelearn.es/theory#course_34_teor_a_c_2_el_compilador_de_c
- **Guardado:** 2026-12-17 12:36:20 UTC

Perdidos en el Espacio > Poniendo en marcha los motores > Teoría C++ 1: ¿Qué es C++?




¿Qué es C++? ¿Por qué aprender?



C++ es un lenguaje de programación que se puede entender como la evolución del clásico lenguaje C.




¿Qué clase de programas y aplicaciones se pueden crear con C++? Pues todos.




C++ es un lenguaje de propósito general, por lo que podemos programar con él desde sistemas operativos hasta compiladores, pasando por aplicaciones de bases de datos y procesadores de texto, juegos, aplicaciones a medida, etc.




Es uno de los más usados en todo el mundo para el desarrollo de aplicaciones. Por ejemplo, aplicaciones tan conocidas como Microsoft Office, Oracle Database, Google Chrome, MySql, etc. están programadas total (o parcialmente) en este lenguaje.




Así pues, conocer C++ es poder entender las aplicaciones que nos rodean y ser capaces de modificarlas, adaptarlas y arreglarlas.




Para más información del uso de C ++ consulte la siguiente web:




http://www.lextrait.com/vincent/implementations.html

---

## Teoría C++ 3: Archivos ejecutables y enlazadores
- **URL:** https://fun.codelearn.es/theory#course_34_teor_a_c_3_archivos_ejecutables_y_enlazadores
- **Guardado:** 2026-12-17 12:36:20 UTC

Perdidos en el Espacio > Poniendo en marcha los motores > Teoría C++ 2: El compilador de C++




Proceso para la obtención de un programa ejecutable


Archivo fuente y programa (o código fuente)



Los programas C y C++ se escriben con la ayuda de un editor de textos.




Los archivos que contienen programas en C o C++ en forma de texto se conocen como archivo fuente, y el texto del programa que contiene se conoce como programa fuente (o código fuente). Nuestro objetivo es escribir el código fuente de nuestras aplicaciones sin errores.




 



El compilador de C++



C++ es un lenguaje de programación compilado. Esto significa que el código fuente no se puede ejecutar directamente, hay que llevar a cabo un proceso de traducción para que nuestros dispositivos la entiendan. A este proceso le llamamos compilación, y consiste en obtener un fichero equivalente a nuestro programa fuente pero que sea comprensible para el ordenador.




Este archivo resultante se conoce como archivo objeto, y su contenido se llama código objeto.




Los compiladores son programas traductores, que leen un archivo de texto que contiene el programa fuente y generan un fichero que contiene el código objeto. El código objeto no suele tener ningún significado para una persona y, además, es diferente para cada ordenador y para cada sistema operativo. Por lo tanto, existen diferentes compiladores para diferentes sistemas operativos y para cada tipo de ordenador.

---

## Teoría C++ 4: Funcionamiento compilador
- **URL:** https://fun.codelearn.es/theory#course_34_teor_a_c_4_funcionamiento_compilador
- **Guardado:** 2026-12-17 12:36:20 UTC

Perdidos en el Espacio > Poniendo en marcha los motores > Teoría C++ 3: Archivos ejecutables y enlazadores




Ficheros ejecutables y enlazadores



Un fichero objeto, aunque puede ser entendido por un ordenador, aún no es ejecutable. Hay varias razones para esto:





Nuestros programas utilizarán, en general, funciones que se encontrarán incluidas en librerías externas. Es necesario combinar nuestro fichero objeto con estas bibliotecas para obtener un ejecutable.


Muy a menudo nuestros programas están compuestos por varios archivos fuente y de cada uno de ellos obtendrá un fichero objeto. Es necesario unir todos los archivos objeto más las bibliotecas en un único archivo ejecutable.


Se deben dar ciertas instrucciones al ordenador para que cargue a memoria el programa y los datos, y para que organice la memoria de manera que se disponga de suficiente espacio.


No siempre obtendremos un archivo ejecutable para el código que escribimos, pues a veces querremos crear, por ejemplo, librerías y en este caso el proceso será diferente.





Existe un programa que hace todo esto: se llama linker o enlazador. El enlazador coje todos los ficheros objeto que componen nuestro programa, los combina con los archivos de bibliotecas que sean necesarios y crea un archivo ejecutable.




Una vez terminada la fase de enlazado, ya podemos ejecutar nuestro programa.

---

## Teoría C++ 5: El primer programa C++
- **URL:** https://fun.codelearn.es/theory#course_34_teor_a_c_5_el_primer_programa_c
- **Guardado:** 2026-12-17 12:36:20 UTC

Perdidos en el Espacio > Poniendo en marcha los motores > Teoría C++ 4: Funcionamiento compilador




El compilador GCC



GCC es un compilador integrado del proyecto GNU para C, C++, Objective C y Fortran. Este es capaz de recibir un programa fuente en cualquiera de estos lenguajes y generar un programa ejecutable en la máquina donde tiene que funcionar.



Sintaxis



g++ [ opció | fitxer ] ...




Las opciones van precedidas por un guión (como es habitual en Linux). No pueden agruparse varias opciones detrás de un mismo guión. Algunas opciones requieren después un nombre de archivo o directorio, otros no. Finalmente pueden darse varios nombres de fichero a incluir en el proceso de compilación.



Opciones



-c




Realiza el preprocesamiento y la compilación, obteniendo el archivo en código objeto. No se hace enlazado.




-o fitxer




Indica el nombre del archivo de salida, sean cuales sean las etapas realizadas.




-Wall




Ver todos los mensajes de error y advertencia del compilador.



Ejemplos



g++ hello hello.cpp




Compila el programa en C ++ hello.cpp, generando el archivo ejecutable hello




g++ -c hello.cpp




No genera el ejecutable, sino el código objeto en el archivo hello.o. Si no se indica nombre para el archivo objeto, usa el nombre del archivo en C++ y pone la extensión .o

---

## Teoría C++ 6: Tipos de variables
- **URL:** https://fun.codelearn.es/theory#course_34_teor_a_c_6_tipos_de_variables
- **Guardado:** 2026-12-17 12:36:20 UTC

Perdidos en el Espacio > Poniendo en marcha los motores > Teoría C++ 5: El primer programa C++




Nuestro primer programa C ++



Vamos a ver nuestro primer programa en C++:




int main(){




    int numero;




    numero = 2 + 2;




    return 0;




}




Si repasamos el programa línea a línea encontramos lo siguiente:




- Primera línea: es una línea que encontraremos en todos los programas C++ y es la definición de una función, la función principal. Todas las funciones en C++ toman unos valores de entrada, llamados parámetros y devuelven un valor de salida. La primera palabra "int" nos dice que el tipo del valor de retorno de la función es entero (integer). La función "main" siempre devuelve un entero. La segunda palabra es el nombre de la función, en general será el nombre que usaremos cuando queramos llamar o usar la función.




- Segunda línea: todas las sentencias en C++ terminan en punto y coma (;). En el caso de la frase del ejemplo, es una declaración de variable. Una declaración nos dice, a nosotros y al compilador, que en nuestro programa usaremos una variable, llamada "numero", que será de tipo entero. Esta declaración obliga al compilador a reservar un espacio de memoria para almacenar la variable "numero", pero no le otorga ningún valor inicial (en general, en declarar una variable, el espacio reservado contiene una información indeterminada e impredecible). En C++ es obligatorio declarar las variables que se usarán en el programa.




- Tercera línea: se trata de otra sentencia, pues acaba con punto y coma. Esta es una sentencia de asignación. Le asigna a la variable "numero" el valor resultante de evaluar la expresión correspondiente a la operación "2 + 2".




- Cuarta línea: una nueva sentencia que usa la palabra reservada "return". Esta palabra indica al programa que tiene que abandonar la ejecución de la función y continuar a partir del punto en que se llamó la función. El 0 es el valor de retorno de nuestra función (recordamos que la función "main" debe devolver un valor entero). Por convenio, cuando "main" devuelve un 0, esto indica que todo ha ido bien. Un valor diferente suele indicar un error.




Visto este programa nos damos cuenta de que, a parte de sumar 2 + 2, no hace nada más. No acepta datos externos y no proporciona ninguna salida de ningún tipo. En realidad es absolutamente inútil, más allá de aprender algunos conceptos básicos.

---

## Teoría C++ 7: Sintaxis de los tipos variables
- **URL:** https://fun.codelearn.es/theory#course_34_teor_a_c_7_sintaxis_de_los_tipos_variables
- **Guardado:** 2026-12-17 12:36:20 UTC

Perdidos en el Espacio > Poniendo en marcha los motores > Teoría C++ 6: Tipos de variables




Tipos de variables



Desde el punto de vista de un programador, una variable es una entidad el valor se puede cambiar a lo largo de la ejecución de un programa. Una variable ocupa un espacio de memoria reservado al ordenador para contener sus valores durante la ejecución de un programa. Cada variable debe pertenecer a un tipo determinado y, este tipo determina, por una parte, el tamaño del espacio de la memoria que ocupará, por otra parte, el modo en que el ordenador manipulará este espacio.

De momento, sólo veremos los tipos fundamentales que son: void, char, int, float, double y bool. Aparte de los tipos básicos, también existen ciertos modificadores que permiten ajustar ligeramente ciertas propiedades de cada tipo y que se pueden combinar entre ellos: short, long, signed y unsigned.

Variable → espacio de memoria del ordenador reservado para contener valores durante la ejecución de un programa.



Tipos de variables en C++



 

void

vacío

 

float

real

char

carácter

 

double

real (con más precisión)

int

entero

 

bool

booleano

 



Modificadores de Variables en C++



 

short

long

signed

unsigned

---

## Teoría C++ 8: Tipo de variable carácter
- **URL:** https://fun.codelearn.es/theory#course_34_teor_a_c_8_tipo_de_variable_car_cter
- **Guardado:** 2026-12-17 12:36:20 UTC

Perdidos en el Espacio > Poniendo en marcha los motores > Teoría C++ 7: Sintaxis de los tipos variables




Tipos de variables: sobre la sintaxis



Si observamos todo lo que aparece en este patrón vemos que:




- Podemos usar signed o unsigned, o ninguna de las dos, ya que ambas se encuentran entre [], y separadas por |.




- La opción por defecto es signed. En este caso pues, si no usamos signed ni unsigned, el compilador elige la opción signed.




- A continuación de char, que debe escribirse de manera obligatoria, tenemos que escribir un texto, que debe ser una única palabra, que actuará como identificador o nombre de la variable. Este identificador es el que usaremos para referirnos a la variable en el programa.




- Opcionalmente, podemos declarar más variables del mismo tipo, añadiendo más identificadores separados por comas (tantos como queramos).




- Finalmente, para terminar la declaración, tenemos que escribir el punto y coma.




Las palabras en inglés son palabras reservadas de C ++, es decir, sólo se pueden usar para lo que se describe en la sintaxis y en ningún otro sitio.




Para crear un identificador se deben tener en cuenta algunas reglas:




- Sólo se pueden usar letras (mayúsculas o minúsculas), números y ciertos caracteres no alfanuméricos, como el '_', pero nunca un punto, una coma, un guión, comillas o símbolos matemáticos o interrogaciones.




- El primer carácter no puede ser un número.




- C ++ distingue entre mayúsculas y minúsculas, de tal manera que los identificadores "numero" y "Numero" son dos variables diferentes.




Algunos ejemplos válidos podrían ser:




signed char cuenta, cuenta2, total;
unsigned char letras;
char caracter, inicial, respuesta;
signed char _letra;




Otro ejemplo lo podemos ver a la hora de declarar una variable de tipo carácter (char), utilizaremos la siguiente sintaxis:




[signed|unsigned] char <identificador>[,<identificador2>[,<identificador3>]...];




Por ejemplo:




char c;




char a, b, c, letra;




signed char a;




unsigned char b;

---

## Teoría C++ 9: Tipo de variable entero
- **URL:** https://fun.codelearn.es/theory#course_34_teor_a_c_9_tipo_de_variable_entero
- **Guardado:** 2026-12-17 12:36:20 UTC

Perdidos en el Espacio > Poniendo en marcha los motores > Teoría C++ 8: Tipo de variable carácter




Tipos de variables: char o carácter



Es el tipo básico alfanumérico, es decir, puede contener un carácter, un dígito numérico o un signo de puntuación. Desde el punto de vista del ordenador, todos estos valores son caracteres.




Este tipo de variable es apto para almacenar números pequeños, como los dedos de la mano, o letras, como la inicial de un nombre.




[signed | unsigned] char <identificador> [, <identificador2> [, <identificador3>] ...];




Por ejemplo:




char c;




char a, b c, letra;

---

## Teoría C++ 10: Tipo de variable float
- **URL:** https://fun.codelearn.es/theory#course_34_teor_a_c_10_tipo_de_variable_float
- **Guardado:** 2026-12-17 12:36:20 UTC

Perdidos en el Espacio > Poniendo en marcha los motores > Teoría C++ 9: Tipo de variable entero




Tipos de variables: int o entero



Las variables enteras almacenan números enteros (dentro de los límites de cada una de sus medidas).




int → 4 bytes → signed → –2,147,483,648 to 2,147,483,647
unsigned int → 4 bytes → unsigned → 0 to 4,294,967,295
short int → 2 bytes → signed → –32,768 to 32,767
unsigned short int → 2 bytes → unsigned → 0 to 65,535
long int → 4 bytes → signed → –2,147,483,648 to 2,147,483,647
unsigned long int → 4 bytes → unsigned → 0 to 4,294,967,295




Este tipo de variables es útil para almacenar números relativamente grandes pero sin decimales, como por ejemplo el número de manzanas que hay en un contenedor.




[signed | unsigned] [short | long] int <identificador> [, <identificador2> [, <identificador3>] ...];




[signed | unsigned] long [int] <identificador> [, <identificador2> [, <identificador3>] ...];




[signed | unsigned] short [int] <identificador> [, <identificador2> [, <identificador3>] ...];




Por ejemplo:




int x, y;




unsigned long int numero;

---

## Teoría C++ 11: Tipo de variable booleano
- **URL:** https://fun.codelearn.es/theory#course_34_teor_a_c_11_tipo_de_variable_booleano
- **Guardado:** 2026-12-17 12:36:20 UTC

Perdidos en el Espacio > Poniendo en marcha los motores > Teoría C++ 10: Tipo de variable float




Tipos de variables: float o coma flotante



Las variables de este tipo almacenan números en formato de coma flotante, es decir, números con decimales.




Si en algún momento necesitamos almacenar números reales exageradamente grandes, también disponemos del tipo double, ahora bien, el aumento de precisión también aumenta el espacio que ocupa.




float <identificador>[,<identificador2>[,<identificador3>]...];




[long] double <identificador>[,<identificador2>[,<identificador3>]...];




float x;




float decimal, numero;




double maximo, mínimo;

---

## Teoría C++ 12: Tipo void
- **URL:** https://fun.codelearn.es/theory#course_34_teor_a_c_12_tipo_void
- **Guardado:** 2026-12-17 12:36:20 UTC

Perdidos en el Espacio > Poniendo en marcha los motores > Teoría C++ 11: Tipo de variable booleano




Tipos de variables: bool o booleanos



Las variables de este tipo pueden tomar sólo dos valores: true (verdadero) o false (falso). Sirven para evaluar expresiones lógicas. Este tipo de variables se pueden usar para almacenar respuestas o para almacenar informaciones que sólo pueden tomar dos valores.




¡Cuidado! En C++ se escriben en minúscula!




bool <identificador>[,<identificador2>[,<identificador3>]...];




bool x;




bool a, b;

---

## Teoría C++ 13: Comentarios
- **URL:** https://fun.codelearn.es/theory#course_34_teor_a_c_13_comentarios
- **Guardado:** 2026-12-17 12:36:20 UTC

Perdidos en el Espacio > Poniendo en marcha los motores > Teoría C++ 12: Tipo void




Tipos de variables: void o sin tipo



En realidad no se pueden declarar variables de tipo void, pues este es un tipo especial que indica la ausencia de tipos. Se usa para indicar el tipo de valor de retorno en funciones que no devuelven ningún valor, y en la declaración de punteros genéricos.




Las funciones que no devuelven ningún resultado son aquellas que llevan a cabo su tarea y no devuelven valores.




void <identificador>[,<identificador2> [,<identificador3>] ...]




void nada;




void x, y, z;

---

## Teoría C++ 14: Declaración de variables
- **URL:** https://fun.codelearn.es/theory#course_34_teor_a_c_14_declaraci_n_de_variables
- **Guardado:** 2026-12-17 12:36:21 UTC

Perdidos en el Espacio > Poniendo en marcha los motores > Teoría C++ 13: Comentarios




Comentarios



En C++ se pueden introducir comentarios en cualquier punto de un programa. Su función es ayudar a seguir el funcionamiento del programa además de documentarlo.




Los comentarios en C++ se delimitan entre /* y */, y cualquier cosa que escribimos en su interior será ignorada por el compilador. Si el comentario tiene una sola línea, podemos usar //. Todo lo que se encuentre a continuación de estos caracteres y hasta el final de línea se interpretará como un comentario.




int main(){




    bool b;




    // Esto es un comentario de una sola línea.




    b = true;




    /* Esto es




    comentario multi línea. */




}

---

## Teoría C++ 15: Conversión de tipos
- **URL:** https://fun.codelearn.es/theory#course_34_teor_a_c_15_conversi_n_de_tipos
- **Guardado:** 2026-12-17 12:36:21 UTC

Perdidos en el Espacio > Poniendo en marcha los motores > Teoría C++ 14: Declaración de variables




Declaración de variables



En el caso del lenguaje C++ es necesario declarar las variables antes de poder usarlas.




El sistema siempre es el mismo: primero se especifica el tipo y, a continuación, una lista de variables y, finalmente, punto y coma.




<tipo> <llista_de_variables>;




En C++ las variables no inicializadas tienen un valor indeterminado y contienen lo que normalmente se denomina "basura".




int main() {




    // Declaramos una variable boolenana y una variable de tipo entero




    bool b;




    int x;




    / * Inicializar las variables con su valor después de haberlas declarado * /




    b = true;




    x = 3;




}

---

## Teoría C++ 16: Arrays
- **URL:** https://fun.codelearn.es/theory#course_34_teor_a_c_16_arrays
- **Guardado:** 2026-12-17 12:36:21 UTC

Perdidos en el Espacio > Poniendo en marcha los motores > Teoría C++ 15: Conversión de tipos
            
            
              
                
  
  
  
  
  
    
  Casting o conversión de tipos
A menudo resulta necesario realizar la conversión de un valor de un tipo a otro. A este proceso se le llama casting.
Hay dos formas totalmente equivalentes de realizar la misma operación, tal y como se puede ver en la siguiente sintaxis:
(<Nombre del tipo>) (<expresión>)
<Nombre del tipo> (<expresión>)
Ejemplos:
d = (int) (r + b);
d = (int) (n + a + r);
es equivalente a
d = int (r + b);
d = int (n + a + r);

---

## Teoría C++ 17: Más sobre Arrays
- **URL:** https://fun.codelearn.es/theory#course_34_teor_a_c_17_m_s_sobre_arrays
- **Guardado:** 2026-12-17 12:36:21 UTC

Perdidos en el Espacio > Poniendo en marcha los motores > Teoría C++ 16: Arrays




Arrays



Los arrays son un tipo de datos estructurado (o compuesto) que permite agrupar datos usando un único identificador. Todos los elementos de un array son de un mismo tipo y, para acceder a cada elemento se usan índices.




No es obligatorio especificar el tamaño del array si le proporcionamos inicialmente el contenido.




// Declaración de un array de 10 enteros




int vector[10];




// Declaración de un array de 10 reales e inicialización




float R[10] = {2, 32, 4.6, 2, 1, 0.5, 3, 8, 0, 12};




// Declaración de un array de reales e inicialización




float S[] = {2, 32, 4.6, 2, 1, 0.5, 3, 8, 0, 12};




// Declaración de un array de enteros e inicialización




int N[] = {1, 2, 3, 6};




// Declaración de un array de Arrays de 3 enteros e inicialización




int M[] [3] = {213, 32, 32, 32, 43, 32, 3, 43, 21};




// Declaración de un array de caracteres e inicialización




char Mensaje[] = "Error de lectura";




char Saludo[] = {'H', 'o', 'l', 'a', 0};

---

## Teoría C++ 18: Biblioteca estándar
- **URL:** https://fun.codelearn.es/theory#course_34_teor_a_c_18_biblioteca_est_ndar
- **Guardado:** 2026-12-17 12:36:21 UTC

Perdidos en el Espacio > Poniendo en marcha los motores > Teoría C++ 17: Más sobre Arrays




Arrays (II)



Para acceder a uno de los valores almacenados en un array será necesario un índice (una expresión entera) con un valor entre 0 y el número de elementos del array -1.




//Declaración de un array de 10 reales y inicialización




float R[10] = {2, 32, 4.6, 2, 1, 0.5, 3, 8, 0, 12};




float x = R[0]; // Recuperamos el primer elemento del array R




Si en algún momento necesitamos conocer el número de elementos de un array podemos usar el operador sizeof. Este operador nos devuelve el tamaño de todo el array en bytes. Podemos obtener el número de elementos, si lo necesitamos, dividiendo este valor entre el tamaño de uno de sus elementos.




int main () {




    int array [231];




    int nElements;




    nElements = sizeof (array) / sizeof (int);




    nElements = sizeof (array) / sizeof (array [0]);




    return 0;




}

---

## Teoría C++ 19: Salida estándar (cout)
- **URL:** https://fun.codelearn.es/theory#course_34_teor_a_c_19_salida_est_ndar_cout
- **Guardado:** 2026-12-17 12:36:21 UTC

Perdidos en el Espacio > Poniendo en marcha los motores > Teoría C++ 18: Biblioteca estándar




Bibliotecas estándar



Todos los compiladores de C++ disponen de ciertas bibliotecas de funciones estándar que facilitan el acceso a la pantalla, el teclado, los discos, la manipulación de cadenas y muchos otros elementos de uso común.




Hay que decir que no todas estas funciones son imprescindibles y, de hecho, no forman parte de C++, pero nos hacen la vida más fácil y no tendría sentido pasarlo por alto.



Biblioteca de entrada y salida de flujo "iostream"



En primer lugar, debermos importar en nuestro programa la biblioteca que nos permitirá tratar con entrada y salida.




#include <iostream>




En el contexto de C ++ todo aquello que hace referencia a "streams" puede visualizarse mejor si usamos un símil con un río o un canal de agua.




Si imaginamos un canal por el que circula el agua, al tirar objetos que floten, estos se moverán hasta el final del canal, siguiendo el flujo de agua. Esta es la idea que se quiere transmitir cuando se llama "stream" a algo en C ++. Por ejemplo, en C ++ el canal de salida es cout, los objetos flotantes serán los argumentos que queremos extraer del ordenador o el programa, la salida del canal es la pantalla.




En esta biblioteca se definen algunas de las funciones aplicables a los "streams", pero todavía no estamos en disposición de acceder a ellas. De momento, tendremos suficiente con saber que existen cuatro "streams" predeterminados:





cin, canal de entrada estándar.


cout, canal de salida estándar.


cerr, canal de salida de errores.


clog, canal de salida del diario o anotaciones.

---

## Teoría C++ 5,5: Más sobre nuestro primer programa
- **URL:** https://fun.codelearn.es/theory#course_34_teor_a_c_5_5_m_s_sobre_nuestro_primer_programa
- **Guardado:** 2026-12-17 12:36:21 UTC

Perdidos en el Espacio > Poniendo en marcha los motores > Teoría C++ 19: Salida estándar (cout)




Salida Estándar (cout)



En la mayoría de programas, la salida estándar por defecto es la pantalla y el objeto stream C ++ definido para acceder es cout.




Para las operaciones de salida, cout se usa conjuntamente con el operador de inserción que se escribe como:




cout << "Sentencia de Salida"; //escribe Sentencia de Salida por pantalla
cout << 120; // imprime el número 120 por pantalla
cout << x; // imprime el valor de x por pantalla




El operador << inserta la información que le sigue al stream que lo precede. En el ejemplo anterior, hemos insertado la cadena "Sentencia de Salida", el número 120 y el valor de la variable x en el stream de salida estándar cout. Hay que tener en cuenta que la sentencia en la primera declaración se encuentra entre doble comas porque se trata de una cadena, mientras que en el último caso al no haber comillas, se trata de una variable. Cabe fijarse también en el segundo ejemplo:




cout << "Hello"; // imprime Hello
cout << Hello; // imprime el contenido de la variable Hello




Podemos encadenar múltiples operaciones de inserción:




cout << “Esto” << “ es una ” << “unica instruccion C++”;




Esta última instrucción escribirá un único mensaje por pantalla: Esto es una única instrucción C ++. Encadenar inserciones es especialmente útil para mezclar valores y variables en una única instrucción:




cout << "Tengo " << edad << " años y mi nombre es " << nombre;




Si asumimos que la variable edad contiene el valor 24 y la variable nombre el valor "Pepito", entonces la salida de la instrucción anterior sería:




Tengo 24 años y mi nombre es Pepito




Lo que cout no hace automáticamente es añadir saltos de línea al final, a no ser que lo forzemos nosotros. Por ejemplo, si escribimos las siguientes instrucciones:




cout << “Esto es una instruccion.”;
cout << “Esto es otra instruccion.”;




La salida por pantalla tendría una sola línea, sin saltos entre las dos:




Esto es una instruccion.Esto es otra instrucción.




Para insertar un salto de línea, debemos escribir un carácter de salto de línea exactamente en la posición que nos interese. En C ++ este carácter se representa como "\n":




cout << "Primera linea.\n";
cout << "Segunda linea.\nTercera linea.";




En este caso tendríamos la siguiente salida por pantalla:




Primera linea.
Segunda linea.
Tercera linea.




Alternativamente también podemos usar el manipulador endl como salto de línea:




cout << "Primera linea." << endl;
cout << "Segunda linea." << endl;




Lo que mostraría por pantalla:




Primera linea.
Segunda linea.




El manipulador endl produce un nuevo carácter de salto de línea, exactamente igual que si hubiéramos escrito "\n", pero también tiene otro comportamiento: esta instrucción vacía el canal de salida, es decir, obliga a su escritura en encontrar esta instrucción. Como este "forzamiento" de vaciado implica un cierto tiempo, es mejor usarlo sólo cuando realmente interese.

---

## Teoría C++ 20: Entrada estándar (cin)
- **URL:** https://fun.codelearn.es/theory#course_34_teor_a_c_20_entrada_est_ndar_cin
- **Guardado:** 2026-12-17 12:36:21 UTC

Perdidos en el Espacio > Poniendo en marcha los motores > Teoría C++ 5,5: Más sobre nuestro primer programa




Más sobre nuestro primer programa



Vamos a completar nuestro primer programa con algunos elementos que es habitual encontrar en la mayoría de programas escritos en C ++:




#include <iostream>




using namespace std;




int main () {




    int numero;




    numero = 2 + 2;




    return 0;




}




El include <iostream> está indicándole al compilador que busque determinadas instrucciones que aparecerán en el programa en un archivo externo llamado iostream.




El comando using namespace std está indicándole al compilador que todo aquello que forme parte de la librería estándar (std viene del inglés "standard"), se utilizará en nuestro programa como si formara parte (de manera más concisa) .




Por ejemplo, la librería iostream incluye un elemento (que veremos más adelante) llamado cout. Un ejemplo de uso en nuestros programas (sin el espacio de nombres std) podría ser el siguiente:




#include <iostream>




int main () {




    int numero;




    numero = 2 + 2;




    std :: cout << numero << std :: endl;




    return 0;




}




Es evidente que, si tenemos que hacer uso muchas veces de cout en nuestros programas, esto puede volverse muy pesado de escribir.




Gracias al uso del espacio de nombres std la escritura de nuestro programa se vuelve mucho más fluida:




#include <iostream>




using namespace std;




int main () {




    int numero;




    numero = 2 + 2;




    cout << numero << endl;




    return 0;




}

---

## Teoría C++ 21: Cin y string
- **URL:** https://fun.codelearn.es/theory#course_34_teor_a_c_21_cin_y_string
- **Guardado:** 2026-12-17 12:36:21 UTC

Perdidos en el Espacio > Recalibrar los sistemas > Teoría C++ 20: Entrada estándar (cin)




Entrada estándar (cin)



En la mayoría de programas, la entrada estándar por defecto es el teclado y el objeto stream C++ definido para acceder a ella es cin.




Para las operaciones de entrada, cin se usa conjuntamente con el operador de extracción que se escribe como >>. Este operador debe venir seguido por una variable que es donde se extraerá y almacenará la información. Por ejemplo:




int edad;
cin >> edad;




La primera instrucción declara una variable de tipo entero llamada edad y la segunda instrucción extrae de cin el valor a almacenar en la variable. Esta operación hace que el programa quede a la espera de una entrada para cin; generalmente, esto significa que el programa quedará esperando que el usuario introduzca una secuencia de datos con el teclado. En este caso, hay que notar que los caracteres introducidos con el teclado sólo se transmiten al programa cuando se pulsa la tecla ENTER.

La operación de extracción sobre cin usa el tipo de variable después del operador >> para determinar cómo interpreta la lectura de caracteres de la entrada; si es un entero, el formato esperado es una serie de dígitos, en una secuencia de cadenas de caracteres, etc.




// Ejemplo de entrada / salida




#include <iostream>
using namespace std;




int main (){
     int i;
     cout << "Por favor introduce un valor entero: ";
     cin >> i;
     cout << "El valor introducido es " << i;
     cout << " y su doble es " << i*2 << ".\n";
     return 0;
}




Por pantalla veríamos lo siguiente:




Por favor introduce un valor entero: 702
El valor introducido es 702 y su doble es 1404.




Como se puede ver, extraer del cin parece hacer muy fácil y directa la tarea de recuperar información de la entrada estándar. Pero este método tiene una contrapartida. ¿Qué pasa en el ejemplo anterior si el usuario introduce algo que no se puede interpretar como un entero? En este caso, la operación de extracción falla y, por defecto, el programa continúa sin establecer un valor para la variable y, produciendo resultados indeterminados si se usa la variable más adelante. Este no es un proceder aceptable, y más adelante veremos cómo enfrentarnos a él.




Las extracciones de cin también se pueden encadenar para recuperar más de un dato en una sola instrucción:




cin >> a >> b;




Esto es equivalente a:




cin >> a;
cin >> b;




En ambos casos, se espera que el usuario introduzca dos valores, uno para la variable a y otro para la variable b. Cualquier tipo de espacio (un espacio en blanco, un tabulador, un carácter de salto de línea, etc.) se puede usar para separar dos operaciones de entrada consecutivas.

---

## Teoría C++ 22: Errores
- **URL:** https://fun.codelearn.es/theory#course_34_teor_a_c_22_errores
- **Guardado:** 2026-12-17 12:36:21 UTC

Perdidos en el Espacio > Recalibrar los sistemas > Teoría C++ 21: Cin y string




Cin y strings



El operador cin puede usarse para obtener cadenas de caracteres como si fueran un tipo fundamental (carácter o número):




string mystring;




cin >> mystring;




El problema pero es que cin siempre considera los espacios (espacios en blanco, tabuladores, saltos de línea, etc.) como finales de introducción de datos por lo que, en este caso obtener una cadena se convierte obtener una única palabra , no una frase.




Para recuperar una línea entera mediante cin, existe una función llamada getline que toma el stream (cin) como primer argumento, y la variable de tipo string como segundo argumento. Por ejemplo:




 




// cin con cadenas





#include <iostream>




#include <string>




using namespace std;




int main() {




    string mystr;




    cout << “¿Cómo te llamas? “;




    getline (cin, mystr);




    cout << “Hola “ << mystr << “.\n”;




    getline (cin, mystr);




    cout << “A mi también me gustan “ << mystr << “ !\n”;




    return 0;




}

---

## Teoría C++ 23: Operadores aritméticos
- **URL:** https://fun.codelearn.es/theory#course_34_teor_a_c_23_operadores_aritm_ticos
- **Guardado:** 2026-12-17 12:36:21 UTC

Perdidos en el Espacio > Recalibrar los sistemas > Teoría C++ 22: Errores




Errores



Por supuesto, somos humanos y por lo tanto nos equivocamos. Los errores de programación pueden clasificarse en varios tipos, dependiendo de la fase en que se presentan:





Errores de sintaxis: son errores en el programa fuente. Pueden deberse a palabras reservadas mal escritas, expresiones erróneas o incompletas, variables que no existen, etc. Los errores de sintaxis se detectan en la fase de compilación. El compilador, además de generar el código objeto, nos dará una lista de errores de sintaxis. De hecho, sólo nos dará una de las dos cosas, pues si hay errores no es posible generar el código objeto.


Avisos: además de errores, el compilador puede dar también avisos (warnings). Los avisos son errores, pero no lo suficientemente graves como para impedir la generación del código objeto. No obstante, es importante corregir estos errores, ya que ante un aviso el compilador debe tomar ciertas decisiones y puede que éstas no coincidan con lo que nosotros pretendemos hacer.


Errores de enlazado: el programa enlazador también puede encontrar errores. Normalmente se refieren a funciones que no se encuentran definidas en ninguno de los archivos objeto ni en las librerías. Quizás hemos olvidado incluir alguna de las librerías o algún archivo objeto, o puede que nos hayamos olvidado definir alguna función o variable, o lo hayamos hecho mal.


Errores de ejecución: incluso después de obtener un archivo ejecutable, es posible que se produzcan errores. En el caso de los errores de ejecución normalmente no obtendremos mensajes de error, sino que simplemente el programa terminará bruscamente.


Errores de diseño o semánticos: son los errores más difíciles de corregir y prevenir. Si nos hemos equivocado en el diseño, nuestro programa acabará sin errores pero el resultado no será el que queríamos obtener.

---

## Teoría C++ 24: Operadores de asignación
- **URL:** https://fun.codelearn.es/theory#course_34_teor_a_c_24_operadores_de_asignaci_n
- **Guardado:** 2026-12-17 12:36:21 UTC

Perdidos en el Espacio > Recalibrar los sistemas > Teoría C++ 23: Operadores aritméticos




Operadores aritméticos



Son usados para crear expresiones matemáticas.




Existen dos operadores unarios que son (+) y (-) y que tienen la sintaxis siguiente:




+ <expresión> (POSITIVO)




- <expresión> (NEGATIVO)




También disponemos de varios operadores binarios (+), (-), (*), (/) y son válidos para enteros y valores reales. Su sintaxis es:




<expresión1> + <expresión2> (SUMA)




<expresión1> - <expresión2> (RESTA)




<expresión1> * <expresión2> (MULTIPLICACIÓN)




<expresión1> / <expresión2> (DIVISIÓN)




Como en el caso de Python, también disponemos del operador del módulo (%) que calcula el residuo resultante de la división de un entero entre otro. Su sintaxis consiste en:




<expresión1> % <expresión2> (MÓDULO)




Finalmente, también hay unos cuantos operadores unarios un poco especiales, ya que sólo pueden trabajar con variables, pues implican (aunque no esten presentes) asignaciones. Se trata de los operadores (++) y (--). El primero de ellos incrementa el valor del operando y el segundo lo reduce (en ambos casos en una unidad).




Existen dos modalidades de uso, dependiendo de si se usa el operador en forma de prefijo o sufijo. Su sintaxis es:




<variable> ++ (post-incremento)




++ <variable> (pre-incremento)




<variable> -- (post-decremento)




-- <variable> (pre-decremento)




En su forma de prefijo, el incremento se efectúa antes de que se evalúe el resto de la expresión; en la forma de sufijo, se aplica el incremento después de que se evalúe el resto de la expresión.




Ejemplos:




 




int x = + 1;




int y = - 1;




 




int a = 3 + 2;




int b = 3 - 2;




int c = 3 * 2;




int d = 3 / 2;




int e = 3 % 2;











int a1 = 100;




int b1 = 10;




int c1 = a1 + ++b1; //en este caso, la variable c1 almacena 111




 




int a2 = 100;




int b2 = 10;




int c2 = a2 + b2 ++; //en este caso, la variable c2 almacena 110 i la variable b2 11

---

## Teoría C++ 25: Operadores de comparación
- **URL:** https://fun.codelearn.es/theory#course_34_teor_a_c_25_operadores_de_comparaci_n
- **Guardado:** 2026-12-17 12:36:21 UTC

Perdidos en el Espacio > Recalibrar los sistemas > Teoría C++ 24: Operadores de asignación




Operadores de asignación



Existen diversos operadores de asignación:




=




+=




-=




*=




/=




%=




<>=




&=




^=




|=




En general, para todos los operadores mixtos la expresión E1 op= E2 tiene el mismo efecto que E1 = E1 op E2.




x = x + 1;




es exactamente equivalente a:




x += 1;




El funcionamiento es siempre el mismo: primero se evalúa la expresión de la derecha, se aplica el operador mixto si existe y se asigna el valor obtenido en la variable de la izquierda.

---

## Teoría C++ 26: Operadores lógicos
- **URL:** https://fun.codelearn.es/theory#course_34_teor_a_c_26_operadores_l_gicos
- **Guardado:** 2026-12-17 12:36:21 UTC

Perdidos en el Espacio > Recalibrar los sistemas > Teoría C++ 25: Operadores de comparación




Operadores de comparación



Estos operadores comparan dos operandos y generan como resultado valores booleanos, cierto y falso, dependiendo de si los operandos cumplen o no la operación indicada.




Existen varios operadores de comparación:




== // igualadad
!= // desigualdad
< // menor
> // mayor
<= // menor o igual
>= // mayor o igual




Ex:




int a = (3 == 2);




int c = (3 > 2);




int b = (1 != 1);




int d = (2 <= 3);

---

## Teoría C++ 27: Estructura if / else
- **URL:** https://fun.codelearn.es/theory#course_34_teor_a_c_27_estructura_if_else
- **Guardado:** 2026-12-17 12:36:21 UTC

Perdidos en el Espacio > Recalibrar los sistemas > Teoría C++ 26: Operadores lógicos




Operadores lógicos



Los operadores lógicos relacionan expresiones lógicas, dando como salida expresiones lógicas también. Su sintaxis consiste en:




&&
||
!




El operador "&&" equivale a "AND" y devuelve cierto si los dos operandos valen cierto. En otro caso el resultado obtenido es falso.




El operador "||" equivale a "OR" y devuelve cierto si uno de los dos operadores o los dos operadores valen cierto. En otro caso el resultado obtenido es falso.




El operador "!" Equivale a "NOT" y devuelve cierto si la expresión evaluada es falsa. En cualquier otro caso devuelve falso.

---

## Teoría C++ 28: Estructura switch
- **URL:** https://fun.codelearn.es/theory#course_34_teor_a_c_28_estructura_switch
- **Guardado:** 2026-12-17 12:36:21 UTC

Perdidos en el Espacio > Recalibrar los sistemas > Teoría C++ 26: Operadores lógicos
            
            
              
                
  
  
  
  
  
    
  Operadores lógicos
Los operadores lógicos relacionan expresiones lógicas, dando como salida expresiones lógicas también. Su sintaxis consiste en:
&&  || !
El operador "&&" equivale a "AND" y devuelve cierto si los dos operandos valen cierto. En otro caso el resultado obtenido es falso.
El operador "||" equivale a "OR" y devuelve cierto si uno de los dos operadores o los dos operadores valen cierto. En otro caso el resultado obtenido es falso.
El operador "!" Equivale a "NOT" y devuelve cierto si la expresión evaluada es falsa. En cualquier otro caso devuelve falso.

---

## Teoría C++ 29: Bucle while
- **URL:** https://fun.codelearn.es/theory#course_34_teor_a_c_29_bucle_while
- **Guardado:** 2026-12-17 12:36:21 UTC

Perdidos en el Espacio > Recalibrar los sistemas > Teoría C++ 28: Estructura switch




Estructura switch



Esta sentencia permite evaluar una variable y ver si es igual a algún valor de una lista. Cada valor de la lista se llama case y la variable se compara para cada caso.




switch (<expresión>){




    [case <expresión constante1>:




        <instrucciones1>




        [break;]




    ]




    [case <expresión constante2>:




        <instrucciones2>




        [break;]




    ]




    …




    [default: <instrucciones>]




}




El cuerpo de la instrucción switch consta de una serie de etiquetas case y una etiqueta opcional. Ninguna de las dos expresiones constantes en las instrucciones case se puede evaluar con el mismo valor. La etiqueta default sólo puede aparecer una vez.




Se evalúa la expresión que acompaña el switch y se compara con la expresión constante de cada etiqueta case para determinar si son iguales. El control se pasa a la instrucción que tenga el mismo valor.




Las etiquetas case y default siguientes a la que ha tomado el control también se ejecutan a no ser que usamos la instrucción break. La instrucción break se utiliza para detener la ejecución y transferir el control a la instrucción situada después de la instrucción switch. Así pues, sin instrucción break, se ejecuta cada instrucción de la etiqueta case hasta el final de la instrucción switch, incluida el default.




Un ejemplo de esta estructura podría ser:




switch (x){




    case 1:




        cout << “x is 1”;




        break;




    case 2:




        cout << “x is 2”;




        break;




    default:




        cout << “x value unknown”;




}

---

## Teoría C++ 30: Bucle for
- **URL:** https://fun.codelearn.es/theory#course_34_teor_a_c_30_bucle_for
- **Guardado:** 2026-12-17 12:36:21 UTC

Perdidos en el Espacio > Recalibrar los sistemas > Teoría C++ 29: Bucle while




Bucle while



La sintaxis de este tipo de bucle en C++ consiste en:




while (<condición>){
    <instrucciones>
}




Las instrucciones se ejecutarán repetidamente mientras la condición sea verdadera. Si no se especifica ninguna condición, se asume que esta es true y el bucle se ejecutará indefinidamente. Si la primera vez que se evalúa el bucle la condición resulta falsa, las instrucciones no lo ejecutarán nunca.




Ex.




while(x < 100){
     x = x + 1;
}




Esto, gracias lo que ya sabemos de C ++, podríamos escribirlo de manera más compacta como:




while(x++ < 100){




}



 


Bucle do ... while



Este bucle es similar al while pero va un paso más allá. Repetiremos una serie de instrucciones, pero evaluaremos la condición al final de ejecutar las instrucciones, lo que garantiza que, como mínimo, las instrucciones del cuerpo del bucle se ejecutarán una vez.




do {
    <instrucciones>
} while (<condición>);





Ex.




int x;




do {




    x = x + 1;




} while (x < 100);

---

## Teoría C++ 31: Funciones
- **URL:** https://fun.codelearn.es/theory#course_34_teor_a_c_31_funciones
- **Guardado:** 2026-12-17 12:36:21 UTC

Perdidos en el Espacio > Recalibrar los sistemas > Teoría C++ 30: Bucle for




Bucle For



Finalmente el bucle for que nos permite simplificar la sintaxis a la hora de codificar recorridos:




for ([<inicialización>]; [<condición>]; [<incremento>]){




    <instrucciones>;




}




Las instrucciones se ejecutan repetidamente mientras la condición resulte verdadera o, dicho de otro modo, hasta que la evaluación de la condición resulte falsa.




Antes de la primera iteración se ejecutará la iniciación del bucle, que puede ser una expresión o una declaración. En este apartado se suelen iniciar las variables usadas en el bucle. Estas variables también pueden ser declaradas en este punto, pero en este caso tendrán validez sólo dentro del bucle for.




Después de cada iteración se ejecutará el incremento de las variables del bucle. Este incremento también es una sentencia de asignación y no tiene porque ser necesariamente un incremento.




En general, podemos considerar que la parte de inicialización establece las condiciones iniciales del bucle, la parte de condición establece la condición de salida y la parte de incremento modifica las condiciones iniciales para establecer las de la siguiente iteración del bucle, o para llegar a la condición de salida.




Ex.




int x = 0;




for (int i = 0; i < 100; i = i + 1){




    x = x + 1;




}

---

## Teoría C++ 32: Definición de funciones
- **URL:** https://fun.codelearn.es/theory#course_34_teor_a_c_32_definici_n_de_funciones
- **Guardado:** 2026-12-17 12:36:21 UTC

Perdidos en el Espacio > Recalibrar los sistemas > Teoría C++ 31: Funciones




Funciones



Las funciones son un conjunto de instrucciones que realizan una tarea específica. En general toman ciertos valores de entrada, llamados parámetros, y proporcionan un valor de salida o de regreso.



Prototipos



En C++ es obligatorio el uso de los prototipos. Un prototipo es una declaración de una función. Consiste en una presentación de la función, exactamente con la misma estructura que la definición, pero sin cuerpo y que termina con un punto y coma (;). La estructura de un prototipo es:




[extern | static] <tipo_valor_retorno> [<modificadores>] <identificador>(<lista_parámetros>);




En general, el propotip de una función se compone de las siguientes secciones:




- Opcionalmente, una palabra que especifica el tipo de almacenamiento, puede ser extern o static. Si no se especifica ninguna, por defecto será extern. Las funciones externo son accesibles desde cualquier punto del programa, aunque se encuentren en otros ficheros fuente del mismo programa. En cambio las funciones static sólo son accesibles desde el archivo fuente donde se definen.




- El tipo de valor de retorno, que puede ser void si no necesitamos valor de retorno.




- Modificadores opcionales.




- El identificador de la función. Es costumbre, poner nombres que indiquen lo más claramente posible, qué es lo que hace la función y que permitan interpretar que hace el programa sólo leyéndolos.




- Una lista de declaraciones de parámetros entre paréntesis. Los parámetros de una función son los valores de entrada, y se comportan exactamente igual que variables. Una lista de parámetros es un conjunto de declaraciones de parámetros separados por comas. Puede tratarse de una lista vacía.




Por ejemplo, el propotip de una función que calcula el máximo de dos números enteros podría ser:




int maxim(int a, int b);




Un prototipo sirve para indicar al compilador los tipos de retorno y los tipos de los parámetros de una función, de tal manera que comprueba si son del tipo correcto cada vez que se utiliza esta función dentro del programa.




En el prototipo, los nombres de los parámetros son opcionales y, si se incluyen, suele ser como documentación. El ejemplo del prototipo anterior sería válido igualmente si escribiéramos como:




int maxim(int, int);




Esto sólo indica que en algún lugar del programa se definirá una función "maxim" que admite dos parámetros de tipo int y que devolverá un valor de tipo int.




Normalmente los prototipos de las funciones se declaran dentro del fichero del programa, o bien se incluyen desde un archivo externo, llamado fichero de cabecera.

---

## Teoría C++ 33: Estructura de un programa en C++
- **URL:** https://fun.codelearn.es/theory#course_34_teor_a_c_33_estructura_de_un_programa_en_c
- **Guardado:** 2026-12-17 12:36:21 UTC

Perdidos en el Espacio > Recalibrar los sistemas > Teoría C++ 32: Definición de funciones




Definición de funciones



De igual forma que con las variables, las funciones se deben declarar (por lo que usaremos los prototipos), pero también se deben definir.




La sintaxis de una definción de función es:




[extern | static] [modificadores] ()
{
[sentencias]
}




La sintaxis es idéntica a la del prototipo excepto porque se elimina el punto y coma del final y, además, añadimos el cuerpo de la función que representa el código que será ejecutado cuando se llama a la función. El cuerpo de la función se debe cerrar entre las llaves ({}).




La definición de la función se hace más adelante (o más abajo, según se mire) de la declaración del prototipo. Lo más habitual es hacerlo después de la función main.




Por ejemplo, la definición de la función que hemos definido en el prototipo anterior sería:




 




int maxim(int a, int b){




    if (a > b){




        return a;




    }else{




        return b;




    }




}




Una función muy especial es la función main. Se trata de la función de entrada y debe existir siempre, pues será la que tome el control cuando se ejecute el programa.




De momento sólo usaremos la función como int main() o como int main(void), con un entero como valor de retorno y sin parámetros de entrada. En caso de que el programa termine sin novedades ni errores, la función deberá devolver un valor 0; cualquier otro valor de retorno que usamos se interpretará como que algo ha pasado (lo que llamamos un código de error).

---

## Teoría C++ 34: Conversión de número a cadena y de cadena a número
- **URL:** https://fun.codelearn.es/theory#course_34_teor_a_c_34_conversi_n_de_n_mero_a_cadena_y_de_cadena_a_n_me
- **Guardado:** 2026-12-17 12:36:21 UTC

Perdidos en el Espacio > Recalibrar los sistemas > Teoría C++ 33: Estructura de un programa en C++




Estructura de un programa en C++



Aunque todavía nos falta ver varios elementos que pueden incluir un programa en C++, la estructura de un programa C++ que incluya todo lo que ya conocemos podría ser:




[prototipos de funciones]




función main




[definiciones de funciones]




En nuestro caso, continuando con el ejemplo anterior de la función maxim, podríamos configurar un programa que hiciera uso de esta función:




int maxim(int a, int b); <- Propotipo de función




int main(){   <- Función principal




    maxim(2, 3);




    return 0;




}




int maxim(int a, int b){  <- Definiciones de funciones




    if(a > b){




        return a;




    }else{




        return b;




    }




}

---

## Teoría C++ 35: Subcadenas e índices
- **URL:** https://fun.codelearn.es/theory#course_34_teor_a_c_35_subcadenas_e_ndices
- **Guardado:** 2026-12-17 12:36:21 UTC

Perdidos en el Espacio > Saltando al Hiperespacio > Teoría C++ 34: Conversión de número a cadena y de cadena a número




Conversión de números a cadenas y de cadenas en números




Existen varias funciones para realizar este proceso de conversión:




stoi --> string to integer




stol --> string to long




stof --> string to float




stod --> string to double




to_string --> number to string




Algunos ejemplos de uso de estas funciones podrían ser:




int number = 123;




string text = to_string(number);




text = "456";




number = stoi(text);

---

## Teoría C++ 38: Punteros en C++
- **URL:** https://fun.codelearn.es/theory#course_34_teor_a_c_38_punteros_en_c
- **Guardado:** 2026-12-17 12:36:22 UTC

Perdidos en el Espacio > Saltando al Hiperespacio > Teoría C++ 35: Subcadenas e índices




Subcadenas e índices



Con el fin de obtener un fragmento de una cadena (una subcadena) podemos usar el método substr, proporcionando el índice inicial (incluido) y el número de caracteres que queremos obtener de la cadena:




#include <iostream>




using namespace std;




int main() {




    string s = “hola cómo estás”;




    cout << s.substr(0, 4);




    return 0;




}




El resultado que se vería por pantalla sería:





hola




Con el fin de obtener la posición de la primera aparición de un carácter en una cadena podemos usar el método find:




#include <iostream>




using namespace std;




int main() {




    string s = “hola cómo estás”;




    cout << s.find(‘c’);




    return 0;




}




Y, en este caso, el resultado que se vería por pantalla sería:




5

---

## Teoría C++ 39: Más sobre punteros en C++
- **URL:** https://fun.codelearn.es/theory#course_34_teor_a_c_39_m_s_sobre_punteros_en_c
- **Guardado:** 2026-12-17 12:36:22 UTC

Perdidos en el Espacio > Saltando al Hiperespacio > Teoría C++ 38: Punteros en C++




Punteros en C++



Los punteros en C++ (también conocidos como apuntadores) son, quizás, uno de los temas que más confusión provocan al programar en C++.




Los PUNTEROS sirven para señalar objetos y, también, para manipularlos. Están profundamente relacionados con cómo se almacenan los datos en un ordenador.




La memoria de un ordenador está compuesta por bits, que se agrupan en grupos de 8 llamados BYTES. Cada byte de memoria de un ordenador tiene una dirección llamada DIRECCIÓN DE MEMORIA.




Un puntero es un tipo especial de objeto que contiene la dirección de memoria de un objeto. Por tanto, a partir de un puntero, podemos acceder al elemento que se encuentra en la dirección de memoria que este contiene.




Existen punteros para cada tipo de datos con que trabaja C++ y, por tanto, cuando declaramos un puntero, debe ser del mismo tipo que el del objeto al que apunta.




En el siguiente ejemplo vemos una variable n de tipo entero, apuntada por un puntero p de tipo entero:




int n; //Creamos una variable de tipo entero




int* p = &n; //Creamos un puntero a la posición de memoria de n




*p = 20; //Asignamos un valor a esta posición de memoria




delete p; //Después de trabajar con punteros es necesario liberar la memoria

---

## Teoría C++ 40: Parámetros por referencia
- **URL:** https://fun.codelearn.es/theory#course_34_teor_a_c_40_par_metros_por_referencia
- **Guardado:** 2026-12-17 12:36:22 UTC

Perdidos en el Espacio > Saltando al Hiperespacio > Teoría C++ 39: Más sobre punteros en C++




Detalles en crear y utilizar punteros en C++




El tipo de datos del puntero debe coincidir con el de la variable cuya posición apunta a memoria. En el ejemplo de la página anterior vemos que tanto la variable como el puntero son enteros.


Siempre que queramos usar el puntero debemos anteponer el asterisco (*) para indicar que usaremos el valor de la posición de memoria apuntada.


En caso de no utilizar el asterisco, el comportamiento será imprevisible. Estaremos haciendo uso de la dirección de memoria pero no del valor almacenado en la misma.


Después de haber usado un puntero, especialmente si trabajamos con arrays o matrices, es MUY recomendable liberar la memoria usada con la función delete.


Un puntero puede ser de cualquier tipo de datos, incluso los tipos de datos complejos.




Los punteros y el ampersand (&)



El ampersand (&) es un operador de C++ y a menudo se utiliza para los punteros. Este operador nos permite obtener la dirección de memoria de una variable cualquiera, lo cual es lo que usan los punteros para referenciar los valores.




int n = 20;




int* p = &n; // Ahora p contiene la dirección de memoria de la variable n



Los punteros y el asterisco (*)



El asterisco (*) es el operador por excelencia de los punteros. Su utilidad radica en que si el valor de un apuntador corresponde a una dirección de memoria, el asterisco nos permite resolverla y acceder al valor que se almacena. Dicho de otro modo, el puntero es una dirección de memoria (un número) y el asterisco es lo que hace la magia de obtener el valor que ocupa esta posición de memoria.




char* p = NULL; // Declaramos un puntero




char letra; //Declaramos una variable de tipo carácter




p = &letra; //Asignamos la dirección del carácter al puntero




*p = 'x'; // Modificamos la variable mediante el puntero




cout << letra; // Muestra el carácter por pantalla

---

## Teoría C++ 41: Correspondencia entre Arrays y Punteros
- **URL:** https://fun.codelearn.es/theory#course_34_teor_a_c_41_correspondencia_entre_arrays_y_punteros
- **Guardado:** 2026-12-17 12:36:22 UTC

Perdidos en el Espacio > Saltando al Hiperespacio > Teoría C++ 40: Parámetros por referencia




Parámetros por referencia



Usualmente en enviar un parámetro a una función todo lo que se haga con él dentro de la función NO tiene efecto fuera de esta.




Por ejemplo, si a una función se le envía una variable cuyo valor es 10 y en el interior de la función le sumamos cinco, después de la ejecución de la función el valor de la variable seguirá siendo 10 en vez de 15.




Para solucionar esto, si queremos que el valor cambie definitivamente, usamos punteros para pasar no el valor del parámetro sino una referencia a esta (lo que se llama, paso de parámetros por referencia).




Veamos el siguiente ejemplo:




#include <iostream>




using namespace std;




int funcion(int valor){




    valor = valor + 10; // Se le suma 10




    return valor;




}




int funcionPunteros(int * valor){




    *valor = *valor + 10; //Se le suma 10 al valor en memoria




    return *valor;




}




int main (){




    int numero = 10;




    cout << "Antes de la funcion " << numero << "\n"; // 10




    funcion(numero); // Se pasa por valor




    cout << "Después de la funcion " << numero << "\n"; // 10




cout << "Antes de la funcionPunteros " << numero << "\n"; // 10




funcionPunteros(&numero); // Se envía la dirección de memoria




cout << "Después de la funcionPunteros " << numero << "\n"; // 20




return 0;




}




Como podemos comprobar en ejecutar este código, al llamar a "funcion" sólo enviamos el valor y, por tanto, éste no se modifica fuera del ámbito de la función. En cambio cuando llamamos a la función "funcionPunteros" estamos manipulando el contenido de la posición de memoria del parámetro recibido (por eso usamos el *) y, por tanto, el valor de la variable se modifica.

---

## Teoría C++ 42: Recursividad
- **URL:** https://fun.codelearn.es/theory#course_34_teor_a_c_42_recursividad
- **Guardado:** 2026-12-17 12:36:22 UTC

Perdidos en el Espacio > Saltando al Hiperespacio > Teoría C++ 41: Correspondencia entre Arrays y Punteros




Correspondencia entre arrays y punteros



En muchos aspectos, existe una equivalencia entre arrays y punteros. De hecho, cuando declaramos un array estamos haciendo varias cosas a la vez:





Declaramos un puntero del mismo tipo que los elementos del array.


Reservamos memoria para todos los elementos del array. Los elementos de un array se almacenan internamente en la memoria del ordenador en posiciones consecutivas.


Se inicializa el puntero de modo que apunte al primer elemento del array.





La diferencia entre un array y un puntero son dos:





El identificador de un array se comporta como un puntero constante, es decir, no podemos hacer que apunte a otra dirección de memoria.


El compilador asocia, de manera automática, una zona de memoria para los elementos del array, lo que no hace para los elementos apuntados por un puntero corriente.





int vector [10];




int * puntero;




puntero = vector // Equivale a puntero = &vector[0], es decir, como




// la dirección del primer elemento del vector (1)




(*puntero)++; // Equivale a vector[0]++ (2)




puntero++; // Equivale a asignar a puntero el valor &vector[1] (3)




 



¿Qué hace cada una de estas instrucciones?



A (1) se asigna a puntero la dirección del array, o más exactamente, la dirección del primer elemento del array vector.




A (2) se incrementa el contenido de la memoria apuntada por puntero, que es vector[0].




A (3) se incrementa el puntero, esto significa que apuntará a la posición de memoria del siguiente elemento int, y no a la siguiente posición de memoria (pues es un puntero de entero).




 



Array Dinámico



Mediante punteros podemos crear arrays dinámicos, es decir, un array tamaño se define durante la ejecución del código y no antes, el cual nos permite definirla según las necesidades del usuario.




Supongamos que queremos crear un programa con el que podamos guardar los títulos y los autores de diferentes libros sin perder ninguno de ellos. El usuario es el encargado de suministrar la información de cada libro. En este caso, será el usuario quien nos dirá cuántos libros quiere almacenar:




 




#include <iostream>




#include <string>




using namespace std;




int main(){




     string* titulos = NULL; //Puntero para el array de libros




     string* autores = NULL: //Puntero para el array de autores




     int tamano;




     string entrada;




     cout << "¿Cuántos libros vuelos introducir?" << endl;




    getline(cin, entrada);




    tamano = stoi(entrada);




    titulos = new string[tamano]; //Declaran un array de la  donada




    autores = new string[tamano];




    cout << "Por favor, ingresa la información de los libros\n" << endl;




    for ( int i = 0; i < tamano; i++){




        cout << "Número de libro: " << i + 1 << "\n" << endl;




        cout << "Título: " << endl;




        getline(cin, titulos[i]);




        cout << "Autor: " << endl;




        getline(cin, autores[i]);




    }




    delete[] titulos;




    delete[] autores;




    titulos = NULL;




    autores = NULL;




    return 0;




}




Como podemos ver, hemos definido dos punteros: uno para todos los autores y otro para todos los títulos. Haciendo de uso de estos podemos definir la cantidad de libros a ingresar por medio del usuario, es decir, lo hemos hecho de manera dinámica, en tiempo de ejecución.

---


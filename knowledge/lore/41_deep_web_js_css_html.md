# Lore de la aventura: Deep Web (JS/CSS/HTML) (id=41)

## ¿Qué es HTML?
- **URL:** https://fun.codelearn.es/theory#course_41_qu_es_html
- **Guardado:** 2026-12-17 12:36:32 UTC

¡Los secretos del Shell! > El espíritu en el Shell > Shell scripts avanzados III: Funciones y estructura case
            
            
              
                
  
  
  
  
  
    
  Más shell scripts (V)
Estructura case
En casi todos los lenguajes de programación encontramos una estructura que nos permite realizar diferentes acciones según el valor de una determinada variable.
En el caso del shell esta estructura es case, la cual tiene la siguiente sintaxis:
case $variable in
    pattern1)
        instructions
        ;;
    pattern2)
        instructions
        ;;
esac
El patrón con el que comprobamos al usar case es similar al que utiliza el shell (* para referirnos a cualquier cadena, ? para cualquier carácter, [ ] para rangos, \ para escapar valores especiales y ‘ ‘ para escapar cadenas completas), además de la barra vertical (l) para usarla como OR.
Para ver su funcionamiento estudiaremos un ejemplo en el que usaremos el comando cal, que nos permite visualizar calendarios. Usado sin ninguna opción nos muestra el mes actual, mientras que si lo acompañamos por un número (cal 2020) nos muestra el calendario de ese año. Si le pasamos dos números (cal 11 2020) nos muestra el calendario de ese mes y año.
Este comando no entiende nombres de meses (enero, febrero, etc.) y, al ejecutar cal 10 la salida será el calendario del año 10, no del mes 10 del año actual (que es más probable que fuera nuestra expectativa). El script que realizaremos permitirá obtener un nuevo comando (ncal) que tenga estas funcionalidades.
#!/bin/bash

# Analizamos los parámetros

case $# in

    0)  set ‘date’ # si no hay parámetros mostramos la fecha actual

        m=$2 # y usamos el mes actual para el calendario del mes presente

        y=$6 # y para el año presente

        ;;

    1)  m=$1 # Si solo hay un parámetro

        set ‘date’ # mostramos el calendario para este mes

        y=$6 # y para el año presente

        ;;

    2)  m=$1 # Si hay dos parámetros

        y=$2 # mostramos el calendario para el mes y año dados

        ;;

esac

# Seleccionamos el mes correspondiente

case $m in

    jan*|Jan*|ene*|Ene*|gen*|Gen* ) m=1 ;;

    feb*|Feb* ) m=2 ;;

    mar*|Mar* ) m=3 ;;

    apr*|Apr*|abr*|Abr* ) m=4 ;;

    may*|May*|mai*|Mai* ) m=5 ;;

    jun*|Jun* ) m=6 ;;

    jul*|Jul* ) m=7 ;;

    aug*|Aug*|ago*|Ago* ) m=8 ;;

    sep*|Sep*|set*|Set* ) m=9 ;;

    oct*|Oct* ) m=10 ;;

    nov*|Nov* ) m=11 ;;

    dec*|Dec*|dic*|Dic*|des*|Des* ) m=12 ;;

    [1-9]|10|11|12 );; # Se ha introducido un mes numérico

    * ) y=$m; m=” “; # Solo se introdujo el año

esac

# Finalmente usamos el comando cal con nuestras adiciones

cal $m $y
Ahora podríamos probar este script de estas tres maneras:
codelearn@codelearn:~$ ncal
codelearn@codelearn:~$ ncal 2018
codelearn@codelearn:~$ ncal sep 2018
 
Funciones
El shell nos provee (como otros lenguajes) de la posibilidad de usar funciones. 
Como ya sabemos, una función es un conjunto de instrucciones encerradas en un bloque de código, que realizan una tarea determinada, y a las cuales damos un nombre. Deben ser definidas antes de poder llamarlas (utilizarlas).
La plantilla para definir una función es la siguiente:
# Declaración de la función
functionname (){
    sentences
}
Aunque también existe la siguiente declaración alternativa:
# Declaración de la función
function functionname (){
    sentences
}
Una vez definida la función ya la podemos usar:
functionname # invocación de la función
En caso de que una función necesite parámetros para llevar a cabo su tarea, estos se almacenan por orden y pueden ser consultados como $1, $2, $*, etc. Por ejemplo, podríamos escribir el siguiente script de nombre test.sh para probarlo:
#!/bin/bash

function test () {

    echo "Parameters received: $1 and $2"

}

test 25 12 # llamada a la función
Al ejecutar este programa obtendríamos:
codelearn@codelearn:~$ ./test.shParameters received: 25 and 12
Las funciones solo pueden devolver valores enteros. Concretamente devuelven valores entre 0 y 255.
La sentencia para devolver un valor es return.
El valor que devuelve una función puede ser accedido por un script usando la variable $?.
Por ejemplo, podríamos escribir el siguiente script de nombre test2.sh para probarlo:
#!/bin/bash

function test () {

    echo "Parameters received: $1 and $2"   

    return 100

}

test 25 12 # llamada a la función

echo "The function return value is: $?"
Al ejecutar este programa obtendríamos:
codelearn@codelearn:~$ ./test2.shParameters received: 25 and 12The function return value is: 100
Un último detalle a tener en cuenta cuando se trabaja con funciones es que estas, normalmente, acceden a variables globales (es decir, variables que se han creado FUERA de la función pero con el mismo nombre que una variable usada dentro de la función). Para poder usar variables locales se debe usar la instrucción de shell local.
Por ejemplo, podríamos escribir el siguiente script de nombre test3.sh para probarlo:
#!/bin/bash

function test () {

    local variable="I am a local variable"

    echo "Who are you? $variable"

}

variable="I am a global variable"

test # llamada a la función

echo "Who are you? $variable"
Al ejecutar este programa obtendríamos:
codelearn@codelearn:~$ ./test3.shWho are you? I am a local variableWho are you? I am a global variable
A continuación se muestra un ejemplo de script de nombre calc.sh que tiene por objetivo construir una calculadora para el shell usando todo lo que se ha explicado:
res=0

rem=0

add (){

    local i

    case $# in

    0) res=0 ;;

    *) res=$1

        shift

        for i in $*; do

            let res+=$i

        done

        ;;

    esac

}

 

mul (){

    local i

    case $# in

        0) res=0

        ;;

        *) res=$1

            shift

            for i in $*; do

                let res*=$i

            done

        ;;

    esac

}

 

div (){

    local i

    case $# in

        2)

            case $2 in

                0) echo “Error: división por cero”

                    res=0; rem=0

                    return 1

                    ;;

                *) let res=$1/$2

                    let rem=$1%$2

                    ;;

            esac

            ;;

        *) res=0; rem=0

            ;;

    esac

}

 

add 3 255 123 123 30 29 4

mul $res 2 2

div $res 0

echo $res; echo $rem

---

## HTML básico
- **URL:** https://fun.codelearn.es/theory#course_41_html_b_sico
- **Guardado:** 2026-12-17 12:36:32 UTC

Deep Web > WWW.HTML.CODE > HTML básico




HTML Básico



Los documentos HTML se conforman como documentos de texto plano (sin ningún tipo de formateo especial), en los que todo el formato del texto se especifica mediante marcas de texto, llamadas etiquetas (o tags en inglés), que delimitan los contenidos a los que afecta la etiqueta (disponemos de etiquetas de inicio y de final de marcado).




Las etiquetas en HTML se forman con los siguientes componentes:





Corchetes angulares




En HTML los caracteres < y > se conocen como corchetes angulares.






Elemento HTML



El código HTML que se encuentra entre corchetes angulares.






Etiqueta de apertura



La primera etiqueta (o de apertura) HTML usada para iniciar un elemento HTML.






Etiqueta de cierre



La segunda etiqueta (o de cierre) HTML usada para cerrar un elemento HTML. Las etiquetas de cierre llevan una barra inclinada (/) dentro suyo.









Con la excepción de unos pocos elementos HTML, la mayor parte de elementos consisten en una etiqueta de apertura y una de cierre.

---

## Etiquetas HTML
- **URL:** https://fun.codelearn.es/theory#course_41_etiquetas_html
- **Guardado:** 2026-12-17 12:36:32 UTC

Deep Web > WWW.HTML.CODE > HTML básico
            
            
              
                
  
  
  
  
  
    
  HTML Básico
Los documentos HTML se conforman como documentos de texto plano (sin ningún tipo de formateo especial), en los que todo el formato del texto se especifica mediante marcas de texto, llamadas etiquetas (o tags en inglés), que delimitan los contenidos a los que afecta la etiqueta (disponemos de etiquetas de inicio y de final de marcado).
Las etiquetas en HTML se forman con los siguientes componentes:

Corchetes angulares

En HTML los caracteres < y > se conocen como corchetes angulares.


Elemento HTML

El código HTML que se encuentra entre corchetes angulares.


Etiqueta de apertura

La primera etiqueta (o de apertura) HTML usada para iniciar un elemento HTML.


Etiqueta de cierre

La segunda etiqueta (o de cierre) HTML usada para cerrar un elemento HTML. Las etiquetas de cierre llevan una barra inclinada (/) dentro suyo.



Con la excepción de unos pocos elementos HTML, la mayor parte de elementos consisten en una etiqueta de apertura y una de cierre.

---

## Atributos de las Etiquetas
- **URL:** https://fun.codelearn.es/theory#course_41_atributos_de_las_etiquetas
- **Guardado:** 2026-12-17 12:36:32 UTC

Deep Web > WWW.HTML.CODE > Etiquetas HTML




Etiquetas HTML



Las etiquetas o tags son marcas de texto que empiezan por el carácter <, seguido del nombre de la etiqueta, los atributos adicionales y terminan con el carácter >.




Así pues, la forma de una etiqueta de inicio queda:




< tag >




La forma para una etiqueta de cierre comienza con el carácter <, seguido del carácter /, seguido del nombre de la etiqueta y terminan con el carácter >:




</ tag >




Las etiquetas NO son sensibles a mayúsculas / minúsculas (son lo que llamamos, CASE INSENSITIVE).




Algunos ejemplos de etiquetas HTML son:




<title>Name of the document</title>




<p>An example of tag.</p>




<b>Bold<i>Italics</i>Bold</b>

---

## Estructura de los documentos HTML
- **URL:** https://fun.codelearn.es/theory#course_41_estructura_de_los_documentos_html
- **Guardado:** 2026-12-17 12:36:32 UTC

Deep Web > WWW.HTML.CODE > Atributos de las Etiquetas
            
            
              
                
  
  
  
  
  
    
  Atributos de las etiquetas
Los atributos de las etiquetas sirven para especificar parámetros adicionales en la etiqueta.
Los atributos incluyen en la etiqueta de inicio de la siguiente manera:
< tag attribute1 attribute2 ... >
La forma de estos atributos será:

El nombre del atributo o bien,
El nombre del atributo, seguido de =, seguido del valor que se le quiere asignar (generalmente entre comillas).

Por ejemplo:
<a href="http://www.codelearn.com">Link</a>
<img src="image1.jpg" border=0 alt="name" />
Cabe destacar que HTML permite omitir en algunos casos la etiqueta de final si la etiqueta no debe envolver ningún texto al que afecte, como es el caso del elemento img.
Otro punto a destacar es que si el navegador no entiende alguna etiqueta, la ignorará y hará lo mismo con todo el texto afectado por esta.

---

## Comentarios
- **URL:** https://fun.codelearn.es/theory#course_41_comentarios
- **Guardado:** 2026-12-17 12:36:32 UTC

Deep Web > WWW.HTML.CODE > Estructura de los documentos HTML
            
            
              
                
  
  
  
  
  
    
  Estructura de los documentos HTML
Todos los documentos HTML siguen aproximadamente la misma estructura.
Todo el documento debe ir contenido en una etiqueta HTML, dividiéndose en dos partes:

La cabecera, contenida en una etiqueta HEAD, contiene algunas definiciones sobre el documento: su título, marcas extra de formateo, palabras clave, etc.
El cuerpo del documento (donde se encuentra la información del documento), que está envuelto por una etiqueta body.

Un primer ejemplo sería:
<html>
    <head>
        <title>The title of the document</title>
    </head>
    <body>
        Text of the document.
    </body>
</html>
Si abrimos un documento con este contenido en un navegador, apreciaremos que lo que contienen las etiquetas TITLE no se visualizará en el documento, sino que el navegador las utiliza en la barra de título de la ventana (o de la solapa).

---

## Bloques de Texto
- **URL:** https://fun.codelearn.es/theory#course_41_bloques_de_texto
- **Guardado:** 2026-12-17 12:36:32 UTC

Deep Web > WWW.HTML.CODE > Comentarios
            
            
              
                
  
  
  
  
  
    
  Comentarios
En HTML podemos introducir comentarios en la página con las marcas <! - y ->.
El navegador ignora el contenido que se encuentre entre estas dos marcas y no lo muestra al usuario.
 
<html>
    <head>
        <title>Example</title>
    </head>
    <body>
        <p>This text appears as usual.</p>
        <!-- This is a comment.
        Since this is a comment, this will not appear on the page and the HTML tags will have no value.
        -->
        This is outside the comment.
    </body>
</html>

---

## Párrafos
- **URL:** https://fun.codelearn.es/theory#course_41_p_rrafos
- **Guardado:** 2026-12-17 12:36:32 UTC

Deep Web > WWW.HTML.CODE > Bloques de Texto




Bloques de Texto



Disponemos de varios tipos de bloque de texto en HTML:





Párrafos


Saltos de línea


Texto citado


Divisiones


Texto preformatado


Centrados





A continuación vamos a hablar en detalle de qué podemos hacer con cada uno de estos elementos.

---

## Saltos de Línea
- **URL:** https://fun.codelearn.es/theory#course_41_saltos_de_l_nea
- **Guardado:** 2026-12-17 12:36:32 UTC

Deep Web > WWW.HTML.CODE > Párrafos
            
            
              
                
  
  
  
  
  
    
  Párrafos
HTML dispone de la etiqueta <p> para separar párrafos de texto.
Teniendo en cuenta que HTML ignora los saltos de línea introducidos en el fichero original y de que, para HTML, todo el texto es continuo, necesitamos algún mecanismo para indicar principio y final de párrafo.
Este mecanismo viene dado por las marcas <p> y </ p>.
La etiqueta <p> admite, además, un atributo: ALIGN. Este indica la alineación del texto en el párrafo, pudiendo tomar los siguiente valores:

LEFT, alineación a la izquierda (es el activo por defecto).
RIGHT, alineación a la derecha.
CENTER, centrado del texto.

La marca de final del párrafo, </ p>, está definida en el estándar HTML como opcional, pudiendo omitirse. En este caso, el navegador inferirá que una nueva aparición de <p> indica el final del párrafo anterior.
Algunos ejemplos de párrafo podrían ser:
<p>This is a paragraph.</p>
<p align=left>This is a paragraph with the text aligned to the left.</p>
<p align=center>This is a centerd paragraph.</p>

---

## Textos Citados
- **URL:** https://fun.codelearn.es/theory#course_41_textos_citados
- **Guardado:** 2026-12-17 12:36:32 UTC

Deep Web > WWW.HTML.CODE > Saltos de Línea
            
            
              
                
  
  
  
  
  
    
  Saltos de Línea
Es importante entender que el formato del código en un archivo HTML no afecta a la posición de los elementos en el navegador.
Por ejemplo, si queremos incrementar el espacio entre un párrafo y una imagen en nuestra página web, no lo conseguiremos añadiendo simplemente más espacios entre el elemento párrafo y el elemento imagen en HTML. Esto es así porque el navegador ignora los espacios en blanco presentes en el archivo HTML.
Por otro lado, usar espacios en blanco en los ficheros HTML sigue siendo importante para que nuestro código sea fácil de leer y seguir. Por ejemplo, el siguiente código es difícil de leer y entender:
<html><head><title>Example</title></head>
<body><h1>Hello!</h1><p>This is a paragraph.</p></body></html>
En cambio, el mismo código haciendo uso de los espacios en blanco nos facilita la lectura:
<html>
    <head>
        <title>Example</title>
    </head>
    <body>
        <h1>Hello!</h1>
        <p>This is a paragraph.</p>
    </body>
</html>
Como se puede ver, modificar el espacio entre el código en el archivo HTML no afecta a la posición del elemento en el navegador.
Si estamos interesados en modificar el espacio entre elementos en el navegador podemos usar el elemento break (<br>). La etiqueta <br> nos indica un salto de línea. Se trata de una etiqueta de auto-cierre, por lo tanto podemos usarla como etiqueta de apertura, sin etiqueta de cierre.
La etiqueta BR no modifica los parámetros especificados para el párrafo en el que nos encontramos en este momento.
 
<html>
    <head>
        <title>Example</title>
    </head>
    <body>
        <h1>Hello!</h1>
        <p>This is a paragraph.</p>
        <br>
        <p>Another paragraph separated from the first.</p>
    </body>
</html>

---

## División del Texto en Bloques
- **URL:** https://fun.codelearn.es/theory#course_41_divisi_n_del_texto_en_bloques
- **Guardado:** 2026-12-17 12:36:33 UTC

Deep Web > WWW.HTML.CODE > Textos Citados




Textos Citados



Disponemos de un elemento HTML, <blockquote>, que permite representar párrafos citados literalmente de otro texto. Generalmente se representan indentados tanto a la derecha como a la izquierda y con un salto de párrafo antes y después del párrafo citado.




 




<html>




    <head>




        <title>Example</title>




    </head>




    <body>




        <p>This is a text in a paragraph.</p>




        <blockquote>This is a quoted text.</blockquote>




    </body>




</html>

---

## Texto Preformatado
- **URL:** https://fun.codelearn.es/theory#course_41_texto_preformatado
- **Guardado:** 2026-12-17 12:36:33 UTC

Deep Web > WWW.HTML.CODE > División del Texto en Bloques
            
            
              
                
  
  
  
  
  
    
  División del texto en bloques
El elemento <div> permite dividir el texto en bloques. Esto puede resultar útil para dar un estilo común a una serie de elementos de nuestra página web.
Las divisiones del texto en bloques admiten los mismos atributos que <p>, es decir, podemos definir la alineación del texto para cada bloque <div>.
Las alineaciones soportadas por <div>, mediante el atributo ALIGN, son las siguientes:

LEFT, alineación a la izquierda (es el activo por defecto).
RIGHT, alineación a la derecha.
CENTER, centrado del texto.
JUSTIFY, justificado del texto.

 
<html>
    <head>
        <title>Example</title>
    </head>
    <body>
        <div>Text with the default alignment value.</div>
        <div align=right>Text with the right alignment value.</div>
        <div align=center>Text with the center alignment value.</div>
    </body>
</html>

---

## Marcadores Lógicos
- **URL:** https://fun.codelearn.es/theory#course_41_marcadores_l_gicos
- **Guardado:** 2026-12-17 12:36:33 UTC

Deep Web > WWW.HTML.CODE > Texto Preformatado
            
            
              
                
  
  
  
  
  
    
  Texto Preformatado
El texto insertado entre las etiquetas <pre> y </ pre> será visualizado por el navegador respetando el formato de saltos de línea y espacios con los que se haya introducido.
El navegador, por norma general, mostrará este texto con una fuente de espaciado fijo similar al de la máquina de escribir.
En el siguiente ejemplo se presentan algunas etiquetas aplicables a los textos:
 
<html>
    <head>
        <title>Example</title>
    </head>
    <body>
        <p align=left>
En un lugar de la Mancha, de cuyo nombre no quiero acordarme, no ha mucho tiempo que vivía un hidalgo de los de lanza en astillero, adarga antigua, rocín flaco y galgo corredor. Una olla de algo más vaca que carnero, salpicón las más noches, duelos y quebrantos los sábados, lentejas los viernes, algún palomino de añadidura los domingos, consumían las tres partes de su hacienda.
        </p>
        <div align=center>
En un lugar de la Mancha, de cuyo nombre no quiero acordarme, no ha mucho tiempo que vivía un hidalgo de los de lanza en astillero, adarga antigua, rocín flaco y galgo corredor. Una olla de algo más vaca que carnero, salpicón las más noches, duelos y quebrantos los sábados, lentejas los viernes, algún palomino de añadidura los domingos, consumían las tres partes de su hacienda.
        </p>
        <pre>
En un lugar de la Mancha, 
de cuyo nombre no quiero acordarme, 
no ha mucho tiempo que vivía un hidalgo 
de los de lanza en astillero, adarga 
antigua, rocín flaco y galgo corredor. 
Una olla de algo más vaca que carnero, 
salpicón las más noches, duelos y quebrantos
 los sábados, lentejas los viernes, algún palomino 
de añadidura los domingos, consumían las tres 
partes de su hacienda.
        </pre>
    </body>
</html>

---

## Entidades de Carácter
- **URL:** https://fun.codelearn.es/theory#course_41_entidades_de_car_cter
- **Guardado:** 2026-12-17 12:36:33 UTC

Deep Web > WWW.HTML.CODE > Marcadores Lógicos
            
            
              
                
  
  
  
  
  
    
  Marcadores Lógicos
HTML dispone de un grupo de etiquetas que permiten dar formato al texto, no en función de cómo queremos que se represente sino en función de la semántica de este bloque de texto, permitiendo así al navegador representar el texto en la pantalla de la forma que éste estime más conveniente.
Estas etiquetas son:

<cite>: cita literal de texto o documento.
<address>: dirección.
<samp>: ejemplo de código o resultado.
<code>: código de programa.
<kbd>: datos que se deben teclear.
<var>: definición de variables.
<dfn>: definición de texto o palabra.

Estas etiquetas serán formateadas de forma diferente según el navegador y la configuración que tengamos.
 
<html>
    <head>Example</head>
    <body>
        <p><cite>The C Programming Language</cite>, Ritchie, Dennis; Kernighan, Ritchie. AT&T Bell Labs.</p>
        <p>Our address is:
            <address>
            10, Downing Street.
             London.
            </address>
        </p>
        <p>Files that end up with the <samp>jpg</samp> extension correspond to images.</p>
        <p>
        <code>printf("Hello World\n");</code>
        <p>Once logged you must type <kbd>start</kbd> to start up...</p>
        <p>We will define the variable <kbd>neig</kbd> to store...</p>
        <p>A <dfn>Distributed-CSP</dfn> is a problem of ...</p>
        <p><cite>&#169; 2003, CODELEARN</cite></p>
    </body>
</html>

---

## Encabezados
- **URL:** https://fun.codelearn.es/theory#course_41_encabezados
- **Guardado:** 2026-12-17 12:36:33 UTC

Deep Web > WWW.HTML.CODE > Entidades de Carácter
            
            
              
                
  
  
  
  
  
    
  Entidades de Carácter
HTML proporciona unos marcadores especiales, llamados entidades de carácter, que permiten introducir caracteres especiales (como por ejemplo el símbolo de Copyright), tíldes y otros, para aquellos casos en que nuestro teclado o nuestro editor de texto no lo soporten.
Una entidad de carácter es una referencia a un carácter y se escribe con la sintaxis:
&name;
Es decir, empieza por el símbolo & (en inglés lo llamamos ampersand), seguido del nombre del carácter y, finalmente, un punto y coma. Un ejemplo podría ser:
&alpha; -> Esto generaría el símbolo asociado a la letra griega alfa en nuestra página web.
También es posible definir la entidad como:
&number;
Es decir, comenzando por el símbolo &, seguido del código Unicode del carácter (en notación decimal o en notación hexadecimal precedida por la letra "x") y terminando con un punto y coma. Un ejemplo podría ser:
&#945;-> esto genera también el símbolo asociado a la letra griega alfa.
o el mismo código en hexadecimal,
&#x3b1;Algunos códigos habituales que utilizaremos son:

Carácter
Entidad de Carácter
Entidad Numerica
Descripción

"
&quot;
&#x22;
Comillas

&
&amp;
&#x26;
Ampersand

'
&apos;
&#x27;
Apóstrofe

<
&lt;
&#x3C;
Menor

>
&gt;
&#x3E;
Mayor

 
&nbsp;
&#xA0;
Espacio en blanco

©
&copy;
&#xA9;
Copyright

€
&euro;
&#x20AC;

Euro

---

## Estilos de Letra
- **URL:** https://fun.codelearn.es/theory#course_41_estilos_de_letra
- **Guardado:** 2026-12-17 12:36:33 UTC

Deep Web > WWW.HTML.CODE > Encabezados
            
            
              
                
  
  
  
  
  
    
  Encabezados
Disponemos de un elemento <hx> que podemos utilizar para definir qué partes de nuestro texto deben ser consideradas como encabezados (de sección, de capítulo, etc.).
La etiqueta asigna mayor tamaño de texto a los caracteres (en función de x, como veremos en los ejemplos). Además, utiliza un tipo de letra en negrita para el encabezado e incluye un salto de párrafo después de esta.
El tamaño del encabezado (o el nivel de esta o también llamado el índice de importancia) puede variar entre 1 y 6, es decir, existen 6 posibles etiquetas: H1, H2, H3, H4, H5 y H6.
 
<html>
    <head>
        <title>Example</title>
    </head>
    <body>
        <h1>Title 1</h1>
        <h2>Title 2</h2>
        <h3>Title 3</h3>
        <h4>Title 4</h4>
        <h5>Title 5</h5>
        <h6>Title 6</h6>
        <p>Text in paragraph</p>
    </body>
</html>

---

## Enlaces
- **URL:** https://fun.codelearn.es/theory#course_41_enlaces
- **Guardado:** 2026-12-17 12:36:33 UTC

Deep Web > WWW.HTML.CODE > Estilos de Letra




Estilos de Letra



HTML nos proporciona un conjunto de etiquetas que permiten definir diferentes estilos de letra para el texto contenido entre las etiquetas.




Las etiquetas disponibles son:





B (negrita)


I (cursiva)


U (subrallado)


STRIKE (tachado)


SUP (superíndice)


SUB (subíndice)


BLINK (destello)


TT (teletipo)


BIG (grande)


SMALL (pequeño)





Además de estos tipos físicos de letra, disponemos también de algunos tipos lógicos de letra, que los navegadores pueden preferir representar de otra forma:





EM (enfatizado)


STRONG (destacado)


CODE (código de programa)


CITE (cita)


KBD (entrada de teclado)


SAMP (ejemplos)


VAR (variables de programa)





Algunos de estos estilos suponen asimismo un estilo de párrafo, como hemos visto anteriormente.




Es importante recordar que HTML permite mezclar diferentes estilos, como por ejemplo negrita y cursiva, etc.




 




<html>




    <head>




        <title>Example</title>




    </head>




    <body>




        <p><b>Bold</b><br>




        <i>Italics</i><br>




        <b><i>Bold and Italics</i></b><br>




        <u>Underline</u><br>




        <strike>Strikethrough</strike><br>




        A<sup>Superindex</sup><br>




        B<sub>Subindex</sub><br>




        <blink>Blinking</blink><br>




        <tt>Typewriter</tt><br>




        <big>Large text</big><br>




        <small>Small text</small><br>




    </body>




</html>

---

## Enlaces y Destinos
- **URL:** https://fun.codelearn.es/theory#course_41_enlaces_y_destinos
- **Guardado:** 2026-12-17 12:36:33 UTC

Deep Web > WWW.HTML.CODE > Enlaces
            
            
              
                
  
  
  
  
  
    
  Enlaces
Una de las características más destacadas y de mayor influencia en el éxito de la web ha sido su carácter hipertextual, es decir, la posibilidad de que podamos enlazar documentos que pueden residir en diferentes servidores de forma intuitiva y transparente.
Cabe destacar que los enlaces no sólo llevan a páginas web, sino también a imágenes, audio, vídeo, etc.
Disponemos, para realizar los enlaces, de una etiqueta <a> que, con su conjunto de atributos (NAME, HREF y TARGET), nos permiten un total control a la hora de crear enlaces a los documentos.
Disponemos de cuatro tipos de enlace principales:

Enlaces dentro de la misma página.
Enlaces a otras páginas de nuestro sistema.
Enlaces a páginas de otros sistemas.
Enlaces a documentos consultados a través de otros protocolos (correo electrónico, etc.).

Para crear un enlace utilizamos la etiqueta <a> con el atributo HREF.
Como valor de este atributo pondremos el destino del enlace:
<a href="destination">Text or image</a>
El contenido de la etiqueta será considerado como especial por parte del navegador pues se visualizará de forma diferente al resto del texto (generalmente de color azul y subrayado). Al pulsar sobre él, saltaremos al destino indicado por el valor del atributo HREF, que debe ser una URL.

---

## Listas
- **URL:** https://fun.codelearn.es/theory#course_41_listas
- **Guardado:** 2026-12-17 12:36:33 UTC

Deep Web > WWW.HTML.CODE > Enlaces y Destinos
            
            
              
                
  
  
  
  
  
    
  Enlaces y Destinos
Un destino es una dirección URL que nos indica un servicio que tenemos que obtener o un recurso al que deseamos acceder.
El formato de las URL es el siguiente:
service://user:password@server:port/resource
Existen varios servicios que podemos indicar a la URL y que serán aceptados por la mayoría de navegadores:

http: indica el servicio de transferencia de páginas web y es el usado habitualmente.
https: indica el servicio HTTP seguro y cifrado.
ftp: indica que debemos usar el protocolo de transferencia de archivos, FTP. Si no indicamos usuario y contraseña, se intentará la transferencia anónima. En caso de que esta no fuera aceptada, nos pedirá un usuario y contraseña.
mailto: indica que se debe enviar un correo electrónico a la dirección especificada.
news: acceso al servicio de News USENET.

 
Enlaces y Destinos en la propia página
Una de las posibilidades que ofrece HTML consiste en saltar a destinos dentro de una página. Para hacerlo tenemos que definir en la página los destinos con nombres, anchors o anclas. Para realizar esta definición, disponemos del atributo ID de la etiqueta <a>.
Por ejemplo, dada el siguiente párrafo:
<h2 id = "anchor"> hello </h2>
Podríamos crear el ancla siguiente:
<a href="http://www.example.com/manual.html#anchor"> Link </a>
Si el enlace el hiciéramos dentro de la misma página, podríamos abreviar la dirección con:
<a href="#anchor"> Link </a>

---

## Imágenes
- **URL:** https://fun.codelearn.es/theory#course_41_im_genes
- **Guardado:** 2026-12-17 12:36:33 UTC

Deep Web > WWW.HTML.CODE > Listas




Listas



HTML nos permite definir listas y enumeraciones de tres tipos principales:





Listas no ordenadas


Listas ordenadas


Listas de definiciones




 


Listas no ordenadas



Para introducir listas no ordenadas disponemos de la etiqueta <ul> que nos indica el inicio de la lista, de </ul> que nos indica el final de la lista y <li> que nos indica cada uno de los elementos de la lista .




Disponemos, además, de un atributo TYPE que es el marcador que se debe usar para señalar los diferentes elementos: DISCO, CIRCLE, SQUARE.




Hay que introducimos todos los elementos de la lista entre <li> y </ li>.




 



Listas ordenadas (numeradas)



El funcionamiento de las listas ordenadas es muy similar al de las listas no ordenadas.




Para este tipo de lista disponemos de la etiqueta <ol> que nos indica el inicio de la lista, de la etiqueta </​​ol> que nos indica el final de la lista y de <li> que nos indica cada uno de los elementos de la misma.




Disponemos, además, de un atributo TYPE que nos permite seleccionar el marcador que conviene usar para enumerar los diferentes elementos:




TYPE=1 Números (la elegida por defecto)




TYPE=A Letras mayúsculas




TYPE=a Letras minúsculas




TYPE=I Numeración romana en mayúscula




TYPE=i Numeración romana en minúscula




El atributo TYPE también puede usarse en los elementos individuales.




También es posible usar el atributo START que nos indica en qué punto debe empezar la numeración de la línea.




Hay que introducir todos los elementos de la lista entre <li> y </ li>.




 



Listas de definiciones



Una lista de definiciones es una lista no numerada que nos permite dar una descripción o definición de cada elemento.




Las listas descriptivas están formadas con las etiquetas: <dl> y </dl> para definir la lista, <dt> para indicar el término que se debe definir y <dd> para indicar la definición.




Disponemos para <dl> de un atributo, COMPACT, que le comunica al navegador que muestre la lista de la forma más compacta posible, incluyendo el término y su definción en la misma línea.




 




<html>




    <head>




        <title>Example</title>




    </head>




    <body>




        <ul>




            <li>First element




            <li>Second element




            <li>Third element




        </ul>




       <ol>




            <li>First element




            <li>Second element




            <li type=A>Third element




       </ol>




        <dl compact>




            <dt>ASCII<dd>7-bit character set. It only allows 127 characters.




            <dt>EPS<dd>Encapsulated PostScript Format.




            <dt>PNG<dd>Portable Network high-efficiency graphical format.




         </dl>




    </body>




</html>

---

## ¿Qué es CSS?
- **URL:** https://fun.codelearn.es/theory#course_41_qu_es_css
- **Guardado:** 2026-12-17 12:36:33 UTC

Deep Web > WWW.HTML.CODE > Imágenes
            
            
              
                
  
  
  
  
  
    
  Imágenes
Para poder incluir imágenes y gráficos en nuestras páginas disponemos de una única etiqueta: <img>.
<img> dispone de varios atributos que nos permiten especificar qué archivo de imagen queremos utilizar, las medidas de ésta, etc.
El atributo que nos permite especificar qué imagen debemos mostrar es SRC. Con esta etiqueta podemos especificar una URL de archivo de imagen (que será lo que el navegador solicitará al servidor para mostrar).
Las imágenes que referenciamos con el atributo SRC pueden estar en cualquier directorio del servidor, en otros servidores, etc. El valor que pasamos a SRC debe ser una URL.
Disponemos además, de un atributo ALT que nos permite asignar un texto alternativo a la imagen para que, en el caso de que el navegador no pueda mostrar la imagen, muestre como alternativa este texto al usuario.
Disponemos también de un par de atributos que nos permiten especificar las medidas de la imagen, anchura y altura: WIDTH Y HEIGHT. En caso de no especificarlos, el navegador mostrará la imagen con el tamaño que tenga el archivo original. En caso de que los especifiquemos, el navegador redimensionará la imagen adecuadamente. El valor puede estar en píxeles (por ejemplo, height="100px") o en porcentaje (por ejemplo, width="100%").
Usar los atributos de medida de imagen permite al navegador dejar reservado el espacio que ocupará la imagen y mostrar el resto de la página mientras descarga esta.
Un uso habitual de las imágenes es como "botón" para enlaces, en cuyo caso, el navegador generalmente le añadirá un borde para diferenciarlo del resto. Podemos evitar este efecto añadiendo un atributo adicional, BORDER, que nos permite especificar el grosor de este borde o eliminarlo poniéndolo a cero.
<html>
    <head>
        <title>Example</title>
    </head>
    <body>
        <img src="https://codelearn.com/wp-content/uploads/sites/4/2013/06/codelearnlogo.gif" width="50%" height="100%" alt="The Codelearn logo"/>
        <img src="Nologo.gif" alt="Image does not exist"/>
    </body>
</html>

---

## CSS y HTML
- **URL:** https://fun.codelearn.es/theory#course_41_css_y_html
- **Guardado:** 2026-12-17 12:36:33 UTC

Deep Web > El Alud de Información > ¿Qué es CSS?




CSS



Hasta ahora, hemos aprendido los fundamentos de HTML, incluyendo la estructura básica requerida para configurar un archivo HTML, así como los elementos HTML más comunes a usar en nuestras páginas web.




Desafortunadamente los elementos HTML que hemos usado hasta ahora para añadir contenido a nuestra página web han resultado en unas páginas bastante insípidas en visualizarlas. Por ejemplo, parece que todos los contenidos tienen el mismo color, la misma fuente y no proporcionan ningún control sobre el tamaño del texto (exceptuando los seis tipos diferentes de cabecera).




CSS, o Cascading Style Sheet (Hoja de Estilos en Cascada), es un lenguaje que permite a los desarrolladores web dar estilo al contenido de HTML de la página web.




Si lo que queremos es modificar el color, tipo de fuente, tamaño del texto, poner sombras, imágenes, la posición de los elementos, etc. el CSS es nuestro lenguaje.




Un ejemplo de código CSS:




<link href="style.css" type="text/css" rel="stylesheet">

---

## Los ficheros CSS
- **URL:** https://fun.codelearn.es/theory#course_41_los_ficheros_css
- **Guardado:** 2026-12-17 12:36:34 UTC

Deep Web > El Alud de Información > CSS y HTML
            
            
              
                
  
  
  
  
  
    
  CSS y HTML
Aunque CSS es un lenguaje diferente de HTML, es posible escribir código CSS directamente en un archivo HTML. Esto es posible gracias al elemento <style>.
El elemento <style> permite escribir código CSS entre sus etiquetas de apertura y cierre.
Para usar el elemento <style>, este debe colocarse dentro del elemento <head>.
<head>
    <style>
    ...
    </style>
</head>
Una vez colocado podemos empezar a escribir nuestro código CSS.
<head>
    <style>
    h2 {
        font-family: Arial;
    }
    </style>
</head>
Aunque el elemento <style> permite escribir código CSS en nuestros archivos HTML, esta mezcla hace que el código resultante a menudo sea confuso y difícil de leer y mantener.
Es habitual que los desarrolladores web añadan fuerza estilos propios con CSS a las páginas web.
Cuando todo el código CSS se encuentra colocado en un elemento <style> en un archivo HTML, nos arriesgamos a:

Crear un archivo HTML largo, lo que lo hace difícil de leer y mantener (por nosotros y por los demás desarrolladores).
No mantener una clara distinción entre la estructura de la página (HTML) y sus estilos (CSS).

Afortunadamente existe una alternativa a incluir el código en el propio archivo HTML: UN FICHERO CSS.

---

## CSS Estilos
- **URL:** https://fun.codelearn.es/theory#course_41_css_estilos
- **Guardado:** 2026-12-17 12:36:34 UTC

Deep Web > El Alud de Información > CSS Estilos




CSS - Estilos



Ya hemos comentado que podemos poner estilos a los elementos HTML mediante CSS, ¿pero como se hace realmente?




Para poner un estilo usando CSS, en primer lugar debemos seleccionar este elemento en el archivo CSS. Por ejemplo, para poner estilo a un elemento <p>, la sintaxis para seleccionarlo usando CSS sería:




p {




 




}




En el ejemplo anterior, todos los elementos párrafo se seleccionan usando el selector CSS. El selector (en este caso) es p.




Tenga en cuenta que el selector CSS esencialmente se corresponde a la etiqueta HTML de ese elemento, pero sin las llaves angulares.




NOTA: El selector p del ejemplo anterior seleccionará todos los elementos <p> de la página web. Más adelante aprenderemos cómo seleccionar elementos más específicos.

---

## Reglas CSS
- **URL:** https://fun.codelearn.es/theory#course_41_reglas_css
- **Guardado:** 2026-12-17 12:36:34 UTC

Deep Web > El Alud de Información > CSS Estilos
            
            
              
                
  
  
  
  
  
    
  CSS - Estilos
Ya hemos comentado que podemos poner estilos a los elementos HTML mediante CSS, ¿pero como se hace realmente?
Para poner un estilo usando CSS, en primer lugar debemos seleccionar este elemento en el archivo CSS. Por ejemplo, para poner estilo a un elemento <p>, la sintaxis para seleccionarlo usando CSS sería:
p {
 
}
En el ejemplo anterior, todos los elementos párrafo se seleccionan usando el selector CSS. El selector (en este caso) es p.
Tenga en cuenta que el selector CSS esencialmente se corresponde a la etiqueta HTML de ese elemento, pero sin las llaves angulares.
NOTA: El selector p del ejemplo anterior seleccionará todos los elementos <p> de la página web. Más adelante aprenderemos cómo seleccionar elementos más específicos.

---

## Selecciones Múltiples
- **URL:** https://fun.codelearn.es/theory#course_41_selecciones_m_ltiples
- **Guardado:** 2026-12-17 12:36:34 UTC

Deep Web > El Alud de Información > Reglas CSS
            
            
              
                
  
  
  
  
  
    
  CSS - Reglas CSS
No basta con seleccionar sólo el elemento HTML. Para darle estilo, hay que especificar dos cosas en el interior del cuerpo del selector:

Propiedad - la propiedad a la que queremos dar estilo del elemento (i. e. tamaño, color, etc.).
Valor - el valor de la propiedad (i. e. 18px por el tamaño, Blue para el color, etc.).

h1 {
    color: Blue;
}
En el ejemplo anterior hemos seleccionado el elemento <h1>. Dentro del cuerpo del selector, establecemos la propiedad color de las cabeceras (<h1>) al valor Blue.
A partir de ahora, cualquier cabecera <h1> aparecerá de color azul cuando se vea en el navegador.
La línea color: Blue; se conoce como declaración CSS. Una declaración CSS consiste en una propiedad y un valor. Ten en cuenta que todas las declaraciones terminan en;.
Todo el fragmento de código del ejemplo anterior se conoce como regla CSS. Una regla CSS consiste en el selector y todas las declaraciones que h haya dentro del selector.

---

## Selector Universal
- **URL:** https://fun.codelearn.es/theory#course_41_selector_universal
- **Guardado:** 2026-12-17 12:36:34 UTC

Deep Web > El Alud de Información > Selecciones Múltiples




CSS - Selecciones múltiples



Mediante CSS sería muy ineficiente que estuviéramos obligados a dar estilo a la misma propiedad manualmente para diferentes elementos.




Por ejemplo, ¿qué haríamos si tuviéramos que cambiar el color de 10 elementos diferentes?




Afortunadamente podemos seleccionar múltiples elementos de una sola vez de tal manera que compartan el mismo estilo para una propiedad.




h1, h2, p {




    color: Green;




}




En el ejemplo anterior la cabecera <h1>, la cabecera <h2> y los párrafos se han estilado de tal manera que aparecen de color Green, mediante el selector múltiple de elementos.




Un selector múltiple de elementos nos puede ahorrar tiempo cuando queremos dar estilo a la misma propiedad por varios elementos.

---

## Buenas Prácticas
- **URL:** https://fun.codelearn.es/theory#course_41_buenas_pr_cticas
- **Guardado:** 2026-12-17 12:36:34 UTC

Deep Web > El Alud de Información > Selector Universal




CSS - Selector Universal



Existe un selector especial que puede seleccionar insantàniament todos los elementos de una página web: el selector universal.




* {




    font-family: Arial;




}




En el ejemplo anterior, el selector universal, *, se usa para seleccionar todos los elementos de la página y ajustarlos con el tipo de letra Arial.




¿Por qué es tan especial el selector universal?




Cuando todos los elementos de una página web necesiten el mismo estilo, a menudo es más eficiente dar este estilo mediante el selector universal. Después podremos modificar (o eliminar) este estilo para elementos específicos que no lo requieran.

---

## CSS Colores (I)
- **URL:** https://fun.codelearn.es/theory#course_41_css_colores_i
- **Guardado:** 2026-12-17 12:36:34 UTC

Deep Web > El Alud de Información > Comentarios
            
            
              
                
  
  
  
  
  
    
  Comentarios
Tal y como ocurría con los archivos HTML, también podemos añadir comentarios a nuestros ficheros CSS. Los comentarios CSS comienzan con /* y terminan con */, por ejemplo:
/* This is a comments in CSS */
Incluir comentarios en nuestro código es útil por varias razones:

Nos ayudan (a nosotros ya los demás) a entender nuestro código si decidimos revisar más adelante.
Nos permiten experimentar con nuevo código, sin tener que borrar el antiguo.

/* Style for the paragraphs */
p {
    color: Blue;
}
En el ejemplo anterior, se usa un comentario para definir el estilo CSS para los párrafos.
/*
h1 {
    color: Red;
}
*/
En este otro ejemplo, se ha comentado la regla CSS. Esta práctica resulta útil cuando queremos experimentar con nuevo código sin tener que borrar el antiguo.

---

## CSS Colores (II)
- **URL:** https://fun.codelearn.es/theory#course_41_css_colores_ii
- **Guardado:** 2026-12-17 12:36:34 UTC

Deep Web > El Alud de Información > CSS Colores (I)




CSS - Colores



Antes de discutir los detalles de color, es importante hacer dos distinciones sobre el color. El color puede afectar a los siguientes aspectos de diseño:





El color del primer plano.


El color de fondo.





El color de primer plano es el color con el que aparece un elemento. Por ejemplo, cuando damos estilo a una cabecera para que aparezca en verde, hemos dado estilo el color de primer plano de la cabecera.




Por el contrario, cuando damos estilo a una cabecera de tal forma que el fondo aparezca de color amarillo, hemos dado estilo el color de fondo de la cabecera.




En CSS estos dos aspectos de diseño se pueden estilar con las siguientes dos propiedades:





color - esta propiedad da estilo al color de primer plano de un elemento.


background-color - esta propiedad da estilo al color de fondo de un elemento.





h1 {




    color: Red;




    background-color: Blue;




}




En este ejemplo, el texto de la cabecera se muestra en rojo, y el color de fondo será de color azul.

---

## CSS Colores (III)
- **URL:** https://fun.codelearn.es/theory#course_41_css_colores_iii
- **Guardado:** 2026-12-17 12:36:34 UTC

Deep Web > El Alud de Información > CSS Colores (II)




CSS - Colores (II)



En ejemplos anteriores hemos usado los colores Red, Blue o Cyan. En CSS estos colores se denominan colores con nombre. Existen 147 colores con nombre.




Afortunadamente no es necesario que nos aprendamos de memoria todos los colores, pues son fáciles de encontrar por Internet.




Aunque los colores con nombre proporcionan 147 opciones diferentes, es una cantidad pequeña si tenemos en cuenta la flexibilidad de CSS. Para aprovechar las ventajas de la gama de colores que soporta CSS, tenemos la opción de usar los colores RGB.




Los colores RGB (Red, Green, Blue) ofrecen la opción de 16.777.216 colores posibles.




Los colores RGB funcionan mezclando diversas cantidades de rojo (R), verde (G) y azul (B). Cada color (R, G o B) puede tomar un valor entre 0 y 255.




Para usar un color RGB, podemos utilizar el valor rgb() cuando damos estilo a un color.




h1 {




    color: rgb(123, 20, 233);




    background-color: rgb(99, 21, 127);




}




En este ejemplo, el valor del color se ha ajustado a rgb (). Los tres números entre los paréntesis representan los valores R, G y B, en este orden. Fíjense que también puede usar los rgb () para definir los colores de fondo.

---

## CSS Colores (IV)
- **URL:** https://fun.codelearn.es/theory#course_41_css_colores_iv
- **Guardado:** 2026-12-17 12:36:34 UTC

Deep Web > El Alud de Información > CSS Colores (III)
            
            
              
                
  
  
  
  
  
    
  CSS - Colores (III)
Existe todavía otro mecanismo para especificar un color en CSS: los códigos de color hexadecimales. Ofrecen la misma cantidad de opciones que los colores RGB pero tienen una forma específica de definirse.
Cuando hablamos de un color RGB, los valores que usamos están en base 10. Los códigos de color hexadecimales pero, usan base 16:
h1 {
    color: #09AA34;
}
Cuando leemos de izquierda a derecha, cada grupo de dos caracteres responde al valor de rojo, verde y azul respectivamente. En el ejemplo anterior pues, 09 se refiere al color rojo, AA se refiere al color verde y 34 se refiere al valor azul. Todos los códigos de color hexadecimal deben empezar con el carácter #.
NOTA: Cuando un código de color hexadecimal se compone enteramente del mismo carácter, se puede abreviar de la siguiente manera:
h1 {
    color: #FFFFFF;
    color: #FFF; /* Este es el mismo color que el anterior. */
}
h1 {
    color: #AA33BB;
    color: #A3B; /* Este es el mismo color que el anterior. */
}

---

## CSS Colores (V)
- **URL:** https://fun.codelearn.es/theory#course_41_css_colores_v
- **Guardado:** 2026-12-17 12:36:34 UTC

Deep Web > El Alud de Información > CSS Colores (IV)
            
            
              
                
  
  
  
  
  
    
  CSS - Colores (IV)
La versión actual de CSS, CSS3, introduce un nuevo mecanismo para poder especificar colores usando los COLORES HSL.
HSL significa Tono, Saturación y Luminosidad (Hue, Saturation and Lightness):

Tono: el término técnico que describe lo que nosotros entendemos como "color". En HSL, el tono se representa en una ronda y puede tomar valores entre 0 y 360.
Saturación: la cantidad de gris de un color determinado. En HSL, la saturación se especifica usando un porcentaje entre 0% y 100%. Un porcentaje de 0% significa un tono de gris, y un 100% la saturación completa. Un color muy saturado tiene un color muy vivo e intenso, mientras que un color menos saturado parece más descolorido y gris.
Luminosidad: la cantidad de blanco en un color determinado. De manera similar a la saturación, la luminosidad se especifica usando un porcentaje entre 0% y 100%. Un porcentaje de 0% representa el negro, mientras que un 100% representa el blanco, y el 50% es normal.

Podemos usar los colores HSL en nuestro CSS de la siguiente manera:
h1 {
    color: hsl(182, 20%, 50%);
}
Fíjate que el uso de HSL es similar al de RGB.

---

## HTML Dinámico
- **URL:** https://fun.codelearn.es/theory#course_41_html_din_mico
- **Guardado:** 2026-12-17 12:36:34 UTC

Deep Web > El Alud de Información > CSS Colores (V)




CSS - Colores (V)



Hemos visto que los códigos de color RGB y hexadecimal son dos métodos diferentes de representar lo mismo: color. Aún así, hay una característica que RGB soporta y Hexadecimal no: la opacidad.




La opacidad es una medida de cuán transparente es un color. Para modificar la opacidad de un color RGB, CSS ofrece el valor rgba(). El carácter extra "a" del valor rgba() se conoce como valor alfa. Este valor alfa representa la opacidad de un color. Este puede ser un valor entre 0 y 1, inclusive.




h1 {




    color: rgba(123, 88, 9, 0.5);




}




En este ejemplo, el valor alfa se ha ajustado a 0.5. Esto indica que el color de la cabecera tendrá el 50% de su opacidad normal.




NOTA: El valor alfa se puede usar también con los colores HSL, usando hsla().




h1 {




    color: hsla(239, 45%, 22%, 0.4);




}




Los coloresRGB, los códigos de colores hexadecimales y los colores HSL ofrecen a los desarrolladores web una cantidad extraordinaria de opciones de optimización de colores.

---

## JavaScript
- **URL:** https://fun.codelearn.es/theory#course_41_javascript
- **Guardado:** 2026-12-17 12:36:34 UTC

Deep Web > ¿Y nuestros amigos? > HTML Dinámico
            
            
              
                
  
  
  
  
  
    
  HTML Dinámico
El HTML dinámico (DHTML o dinámico HTML) no es un estándar definido por el W3C (World Wide Web Consortium, un consorcio internacional que trabaja para desarrollar y promocionar estándares para la web), sino que es un término de marketing que utilizan algunas empresas para referirse al conjunto de nuevas tecnologías web.
Este conjunto comprende:

HTML
Hohas de Estilo (CSS)
JavaScript

Se suele calificar como HTML Dinámico (DHTML) a este conjunto de tecnologías, especialmente en aquellos casos en que operan conjuntamente para enriquecer la experiencia web del usuario.
Esta conjunción de tecnologías permite, entre otras cosas, ofrecer al usuario interfaces gráficas mucho más ricas y complejas, controlar formularios de forma más eficiente (por ejemplo, el código JavaScript se ejecuta en el cliente, con la consecuente punto bueno de rendimiento de los servidores web), etc.
Uno de los puntos clave del DHTML es el DOM (Document Object Model), que defina una jerarquía de elementos accesibles mediante JavaScript (esta jerarquía de hecho tiene forma de árbol) que representan todos y cada uno de los elementos del documento HTML. El árbol usado en DOM es el siguiente:

---

## El primer programa sencillo
- **URL:** https://fun.codelearn.es/theory#course_41_el_primer_programa_sencillo
- **Guardado:** 2026-12-17 12:36:35 UTC

Deep Web > ¿Y nuestros amigos? > El primer programa sencillo




El primer programa sencillo



Vamos a ver nuestro primer programa. Como JavaScript es un lenguaje que veremos, generalmente, vinculado a una página web, el siguiente código de ejemplo estará almacenado en un archivo HTML que deberemos visualizar en un navegador:




<html>




    <head>




        <script language="Javascript">




           function salute(){




               alert("Hello world!");




           }




       </script>




    </head>




    <body>




        <form>




            <input type="button" name="button" value="Click" onClick="salute();" />




        </form>




    </body>




</html>




Este JavaScript muestra en la pantalla un botón. Al pulsar-lo, se abre una ventana con un mensaje.




Los elementos que aparecen en el código anterior son:





Etiqueta <SCRIPT>: Esta etiqueta puede aparecer en el punto del documento que NOSOTROS queramos (no es obligatorio que aparezca en la cabecera). Los navegadores que no ofrezcan soporte de JavaScript ignorarán el contenido de esta etiqueta. Nuestro código JavaScript debe encontrarse envuelto por una etiqueta <script>.


Código JavaScript: En el interior de la etiqueta SCRIPT encontramos el código JavaScript. En este caso, una única función, aunque podríamos tener más:





           function salute(){




               alert("Hello world!");




            }




      Define una función llamada salute(). Como podemos observar el único código que contiene esta función es una llamada a la función alert(). Esta función lo que hace es abrir una nueva "caja" en el navegador en el que se mostrará como contenido aquello que hayamos pasado en el momento de hacer la llamada.





Gestión de evento: El siguiente bloque de código JavaScript se encuentra dentro de la definción en HTML del formulario.





           <form>




               <input type="button" name="button" value="Click" onClick="salute();" />




           </form>




       En este caso, el código JavaScript declara un gestor de eventos, concretamente del evento onClick para el objeto botón. Un evento es una ocurrencia de algún hecho (en este caso, un click de botón por parte del usuario). Al producirse el evento JavaScript, ejecutará el código que le indicamos al gestor de eventos onClick. Este código es una llamada a la función salute ().




Una forma conveniente de usar la etiqueta SCRIPT es situarla en el encabezado de la página, ya que así se mejora la legibilidad del código HTML.

---

## Tipos de Datos
- **URL:** https://fun.codelearn.es/theory#course_41_tipos_de_datos
- **Guardado:** 2026-12-17 12:36:35 UTC

Deep Web > ¿Y nuestros amigos? > Tipos de Datos




Tipos de Datos



JavaScript dispone de los siguientes tipos de datos:

Enteros

1, 2, 3, ...

Reales

 0.1, 1.23, -5.3, ...

Booleanos

 true        false

Cadenas de Texto

 "This is a text"

 




JavaScript también proporciona soporte para vectores (listas):




 




estaciones = ["Autumn", "Winter", "Spring", "Summer"];

---

## Events (I)
- **URL:** https://fun.codelearn.es/theory#course_41_events_i
- **Guardado:** 2026-12-17 12:36:35 UTC

Deep Web > ¿Y nuestros amigos? > Tipos de Datos
            
            
              
                
  
  
  
  
  
    
  Tipos de Datos
JavaScript dispone de los siguientes tipos de datos:

Enteros

1, 2, 3, ...

Reales

 0.1, 1.23, -5.3, ...

Booleanos

 true        false

Cadenas de Texto

 "This is a text"

 
JavaScript también proporciona soporte para vectores (listas):
 
estaciones = ["Autumn", "Winter", "Spring", "Summer"];

---

## DOM (I)
- **URL:** https://fun.codelearn.es/theory#course_41_dom_i
- **Guardado:** 2026-12-17 12:36:35 UTC

Deep Web > ¿Y nuestros amigos? > Events (I)
            
            
              
                
  
  
  
  
  
    
  Eventos (I)
Uno de los puntos más importantes de JavaScript es su interacción con el navegador.
Para ello incorpora una serie de eventos que se disparan al momento en que el usuario realiza alguna acción en la página web.

Event

Description

 onLoad
Termina la carga de una página. Disponible para: <BODY>

 onUnLoad
Sale de una página. Disponible para: <BODY>

 onMouseOver
Pasar el ratón por encima de un elemento. Disponible para: <A> y <AREA>

 onMouseOut
El ratón deja de estar encima de un elemento.

 onSubmit
Envía un formulario. Disponible para: <FORM>

 onClick
Pulsar un elemento. Disponible para: <INPUT>

 onBlur
Perder el cursor. Disponible para: <INPUT> y <TEXTAREA>

 onChange
Cambiar el contenido del elemento. Disponible para: <INPUT> y <TEXTAREA>

 onFocus
Conseguir el cursor. Disponible para: <INPUT> y <TEXTAREA>

 onSelect
Seleccionar un texto. Disponible para: <INPUT TYPE = "text"> y <TEXTAREA>

---


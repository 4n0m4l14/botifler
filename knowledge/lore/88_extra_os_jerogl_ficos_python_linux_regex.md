# Lore de la aventura: Extraños jeroglíficos (Python/Linux/Regex) (id=88)

## RegEx 1: ¿Qué son las expresiones regulares?
- **URL:** https://fun.codelearn.es/theory#course_88_regex_1_qu_son_las_expresiones_regulares
- **Guardado:** 2026-12-17 12:36:13 UTC

Extraños jeroglíficos > RegEx Basico > RegEx 1: ¿Qué son las expresiones regulares?




¿Qué son las expresiones regulares?



Las expresiones regulares (también conocidas como RegEx) se utilizan para cosas como la coincidencia de patrones, la manipulación de texto y el análisis de datos. ¿Y qué significa esto exactamente?




Las expresiones regulares son extremadamente útiles para extraer información de texto como código, archivos de registro, hojas de cálculo o incluso documentos. Y aunque hay mucha teoría detrás de los lenguajes formales, las siguientes fichas de teoría y ejemplos explorarán los usos más prácticos de las expresiones regulares para que puedas usarlas lo más rápido posible.




Aquí hay un ejemplo (esta no será una expresión regular eficiente, pues es solo un ejemplo de algo que puede hacerse):







No explicaremos exactamente lo que estamos haciendo en este ejemplo, solo demostraremos el poder de algo que podemos hacer con expresiones regulares. Tenemos esta lista de tres direcciones de correo electrónico que también incluyen el nombre de la persona. Solo queremos los correos electrónicos y no queremos el resto de la información. ¡Con las expresiones regulares podemos apuntar exactamente a lo que estamos buscando!




Como puede ver con esa sintaxis "extraña", hemos podido apuntar solo a la dirección de correo electrónico.




Regex está disponible en muchos lenguajes de programación modernos como Perl, PHP, Python, Ruby, JavaScript, así como en muchas otras utilidades similares como grep, que es un programa de software de la línea de comandos en sistemas basados en Unix Linux.




Intentaremos, cuando sea posible, ser neutrales en cuanto al motor para que la sintaxis de expresiones regulares que aprendamos en esta aventura se pueda aplicar en todas partes.




El enlace a continuación podría ser útil si se desea consultar en Wikipedia todos los diferentes tipos de motores de expresiones regulares que existen.




https://en.wikipedia.org/wiki/Comparison_of_regular_expression_engines

---

## RegEx 2: Terminología de Regex y visualizadores
- **URL:** https://fun.codelearn.es/theory#course_88_regex_2_terminolog_a_de_regex_y_visualizadores
- **Guardado:** 2026-12-17 12:36:14 UTC

Extraños jeroglíficos > RegEx Basico > RegEx 1: ¿Qué son las expresiones regulares?
            
            
              
                
  
  
  
  
  
    
  ¿Qué son las expresiones regulares?
Las expresiones regulares (también conocidas como RegEx) se utilizan para cosas como la coincidencia de patrones, la manipulación de texto y el análisis de datos. ¿Y qué significa esto exactamente?
Las expresiones regulares son extremadamente útiles para extraer información de texto como código, archivos de registro, hojas de cálculo o incluso documentos. Y aunque hay mucha teoría detrás de los lenguajes formales, las siguientes fichas de teoría y ejemplos explorarán los usos más prácticos de las expresiones regulares para que puedas usarlas lo más rápido posible.
Aquí hay un ejemplo (esta no será una expresión regular eficiente, pues es solo un ejemplo de algo que puede hacerse):

No explicaremos exactamente lo que estamos haciendo en este ejemplo, solo demostraremos el poder de algo que podemos hacer con expresiones regulares. Tenemos esta lista de tres direcciones de correo electrónico que también incluyen el nombre de la persona. Solo queremos los correos electrónicos y no queremos el resto de la información. ¡Con las expresiones regulares podemos apuntar exactamente a lo que estamos buscando!
Como puede ver con esa sintaxis "extraña", hemos podido apuntar solo a la dirección de correo electrónico.
Regex está disponible en muchos lenguajes de programación modernos como Perl, PHP, Python, Ruby, JavaScript, así como en muchas otras utilidades similares como grep, que es un programa de software de la línea de comandos en sistemas basados en Unix Linux.
Intentaremos, cuando sea posible, ser neutrales en cuanto al motor para que la sintaxis de expresiones regulares que aprendamos en esta aventura se pueda aplicar en todas partes.
El enlace a continuación podría ser útil si se desea consultar en Wikipedia todos los diferentes tipos de motores de expresiones regulares que existen.
https://en.wikipedia.org/wiki/Comparison_of_regular_expression_engines

---

## RegEx 3: Coincidencias literales
- **URL:** https://fun.codelearn.es/theory#course_88_regex_3_coincidencias_literales
- **Guardado:** 2026-12-17 12:36:14 UTC

Extraños jeroglíficos > RegEx Basico > RegEx 2: Terminología de Regex y visualizadores




Terminología de regex



Solo para evitar cualquier confusión que pueda surgir de esto, en las proximas fichas nos referimos a las expresiones regulares como regex. Esta es la forma más común de referirse a expresiones regulares y las dos cosas significan exactamente lo mismo.




También hay un tercer modo que significa exactamente lo mismo: regexp, pero se usa menos.




 



Visualizadores de expresiones regulares (software útil)



Es posible que hayáis notado en el ejemplo anterior que estamos usando un programa para visualizar el resultado de una expresión regular. Este programa se llama RegExRX y está disponible solo para usuarios de MacOS en el siguiente enlace:




http://www.mactechnologies.com/index.php?page=downloads#regexrx




También hay un visualizador de expresiones regulares para usuarios de Microsoft Windows: RegexBuddy, disponible en el siguiente enlace:




https://www.regexbuddy.com/




El único problema es que ambas opciones no son gratuitas.




Si no queréis gastar dinero y queréis una opción gratuita, no os preocupéis, hay toneladas de programas de visualización de expresiones regulares en línea. Por ejemplo,




http://regex101.com




es genial e incluye diferentes estilos o motores para que puedas seleccionar cuál es el que quieres usar.

---

## RegEx 4: Clases de carácter (parte 1)
- **URL:** https://fun.codelearn.es/theory#course_88_regex_4_clases_de_car_cter_parte_1
- **Guardado:** 2026-12-17 12:36:14 UTC

Extraños jeroglíficos > RegEx Basico > RegEx 2: Terminología de Regex y visualizadores
            
            
              
                
  
  
  
  
  
    
  Terminología de regex
Solo para evitar cualquier confusión que pueda surgir de esto, en las proximas fichas nos referimos a las expresiones regulares como regex. Esta es la forma más común de referirse a expresiones regulares y las dos cosas significan exactamente lo mismo.
También hay un tercer modo que significa exactamente lo mismo: regexp, pero se usa menos.
 
Visualizadores de expresiones regulares (software útil)
Es posible que hayáis notado en el ejemplo anterior que estamos usando un programa para visualizar el resultado de una expresión regular. Este programa se llama RegExRX y está disponible solo para usuarios de MacOS en el siguiente enlace:
http://www.mactechnologies.com/index.php?page=downloads#regexrx
También hay un visualizador de expresiones regulares para usuarios de Microsoft Windows: RegexBuddy, disponible en el siguiente enlace:
https://www.regexbuddy.com/
El único problema es que ambas opciones no son gratuitas.
Si no queréis gastar dinero y queréis una opción gratuita, no os preocupéis, hay toneladas de programas de visualización de expresiones regulares en línea. Por ejemplo,
http://regex101.com 
es genial e incluye diferentes estilos o motores para que puedas seleccionar cuál es el que quieres usar.

---

## RegEx 5: Clases de caracteres (parte 2)
- **URL:** https://fun.codelearn.es/theory#course_88_regex_5_clases_de_caracteres_parte_2
- **Guardado:** 2026-12-17 12:36:14 UTC

Extraños jeroglíficos > RegEx Basico > RegEx 4: Clases de carácter (parte 1)
            
            
              
                
  
  
  
  
  
    
  Clases de carácter (parte 1)
Básicamente, las clases de caracteres intentan hacer coincidir caracteres individuales entre corchetes.
Para demostrarlo, intentemos hacer coincidir todas las vocales:

Como se puede ver, todas las vocales ahora coinciden individualmente.
Para hacerlo más interesante, también podemos usar rangos. Por tanto, en lugar de escribir todos los caracteres como ABC ... podemos hacer coincidir una serie de caracteres, digamos de la a la z, utilizando el guión (-):

Todos los caracteres han coincidido. Este sistema también distingue entre mayúsculas y minúsculas, por lo tanto, si añadimos ABCD ..., por ejemplo el source text, no coincidirá. Pero si escribimos una mayúscula A en el patrón de búsqueda, ahora también coincidirán las mayúsculas.

O también podemos utilizar un rango:

Por tanto, ahora tenemos dos rangos diferentes, no importa el orden.
Podemos añadir dígitos y también usar intervalos de dígitos:

Ahora, todos los caracteres mayúsculas, minúsculas y dígitos aparecen en esta coincidencia.
Otra cosa que podemos hacer es negar las coincidencias. Por ejemplo, supongamos que queremos que coincida todo lo que no sea minúscula de la a la z. La negación se representa con el carácter de quilates (^):

Como se puede ver, ahora sólo coinciden las mayúsculas y los números en la pantalla porque son cosas que no son minúsculas.
Un quilate fuera de los corchetes tiene un significado totalmente diferente.

Sólo se ha seleccionado la A mayúscula. ¿Qué está pasando? Hablaremos de ello más adelante en esta aventura.
Pero, por ahora, sólo hay que saber que una clase de caracteres coincide con caracteres individuales.
Otra cosa que hay que hacer notar es el guión bajo (_). ¿Qué pasa si realmente queremos hacer coincidir un guión? ... porque no podemos poner un guión en el patrón de búsqueda porqué significa algo especial ...
Hay dos maneras de hacerlo. En primer lugar, podemos escribir el guión precedido por la barra invertida (backslash), que lo convierte en un guión literal.

La barra invertida elimina su significado especial (a eso lo llamamos "escapar"). Más adelante veremos estas barras invertidas utilizadas para diferentes cosas. Pero, hoy por hoy, si queremos un guión literal, podemos hacer un guión invertido tal como hemos hecho o hay otra manera: si utilizamos un guión como último carácter de una clase de caracteres, también significa un guión literal:

---

## RegEx 6: Alternancias
- **URL:** https://fun.codelearn.es/theory#course_88_regex_6_alternancias
- **Guardado:** 2026-12-17 12:36:14 UTC

Extraños jeroglíficos > RegEx Basico > RegEx 5: Clases de caracteres (parte 2)




Clases de caracteres (parte 2)



Algo que hay que aclarar con las clases de caracteres es que no tenemos que hacer coincidir sólo con letras y números, podemos coincidir con cualquier tipo de carácter:







Además, también podemos utilizar un quilate al final (¡Recuerda! ¡Tiene un significado diferente al principio! como hemos visto con el carácter de guión (-)).







Podemos buscar coincidencia a cualquier cosa.




Y, finalmente, otro truco que nos puede ser útil: podemos utilizar rangos basados en la tabla ASCII: seleccionaremos desde el espacio (valor ascii 32) hasta tilda (valor ascii 126):







Por tanto, no sólo buscamos coincidencia con las letras y los números, sino que coincidimos con cualquier carácter.

---

## RegEx 7: Metacaracteres
- **URL:** https://fun.codelearn.es/theory#course_88_regex_7_metacaracteres
- **Guardado:** 2026-12-17 12:36:14 UTC

Extraños jeroglíficos > RegEx Basico > RegEx 7: Metacaracteres




Metacarácteres



Los metacarácteres son interesantes porque algunos de ellos requieren la barra invertida delante para darles un significado especial, mientras que otros metacarácteres requieren la barra invertida para darles el significado literal. Como suena confuso, vamos a dar algunos ejemplos para mostrar de qué hablamos.




Vamos a escribir el metacarácter del punto. ¿Qué significa este metacarácter? Si escribimos un punto en el texto de origen, este coincidirá, pero si escribimos cualquier otra cosa ... ¡también coincide! ¿Qué está pasando?







Esto ocurre debido a que este metacarácter representa cualquier cosa excepto los saltos de línea.




Si quisiéramos hacerlo coincidir con un punto literal de este texto, deberíamos escapar el .







Y habríamos conseguido la coincidencia.




Los metacarácteres también son como atajos para determinadas clases de caracteres. ¿Recordáis las clases de caracteres [a-zA-Z0-9_]? Hay un atajo: \w







Sale exactamente la misma coincidencia. Estos metacarácteres ahorran mucha escritura y resultan muy útiles si queremos hacer la negación:







[^a-zA-Z0-9_] equivale a \W.




Si sólo quisiéramos todos los dígitos ([0-9]), el atajo para ello sería \d:







Y, por supuesto, la negación ([^0-9]) sería \D.




Si quisiéramos hacer coincidir espacios, tabulaciones o saltos de línea, podríamos utilizar





\  -> para espacios


\t -> para tabuladores


\n -> para saltos de línea








Si quisiéramos cualquier tipo de espacio, ya sea un tabulador o un salto de línea, podemos utilizar el metacarácter \s:







Si queremos hacer la inversa (cualquier cosa que no sea un espacio, ni un tabulador, ni un salto de línea, etc.), podemos utilizar \S




¿Qué pasa si quisieramos coincidir con la llave literal? Aplicamos la misma idea de escapar.







¡Y ahora tenemos llaves literales coincidentes!




Hay un montón de otras metacarácteres, pero con estos tenemos suficiente por el momento.

---

## RegEx 8: Cuantificadores
- **URL:** https://fun.codelearn.es/theory#course_88_regex_8_cuantificadores
- **Guardado:** 2026-12-17 12:36:14 UTC

Extraños jeroglíficos > RegEx Basico > RegEx 8: Cuantificadores




Cuantificadores



Hasta ahora sólo hemos visto coincidencias pequeñas y coincidencias de caracteres individuales, pero, regex tiene la capacidad de hacer coincidir varias cosas a la vez y esto se logra mediante cuantificadores.




Los dos cuantificadores que introduciremos son:





el cuantificador estrella * = 0 o más veces


el cuantificador suma + = 1 o más veces





Entonces, ¿cómo se aplican estas cosas? Veamos un ejemplo:




Lo que queremos hacer en lugar de coincidir con los caracteres individuales es hacer coincidir las palabras. Entonces, ¿cómo se consigue esto? Bueno, con cuantificadores.







Comenzamos utilizando una clase de caracteres, [a-z], y se han destacado todos los caracteres diferentes, pero, como decíamos, queremos palabras completas, por lo que hemos añadido uno de estos cuantificadores, [a-z]+. Ahora se han seleccionado todas las palabras diferentes. Lo que está pasando aquí es que, cualquier cosa de la a la z, una o más veces (también podríamos utilizar el * en esta situación), está coincidiendo. Estamos haciendo coincidir trozos en lugar de caracteres individuales. También lo podemos hacer contra los números:







Podemos utilizar + y * con metacaracters, no sólo con clases de caracteres:







El mismo efecto que el ejemplo anterior.




Los cuantificadores son muy útiles. Pero algo que hay que tener en cuenta los cuantificadores es que se consideran codiciosos por defecto. Esto significa que intentan "consumir" lo máximo posible. La mejor manera de explicarlo es con el ejemplo. Supongamos que queremos crear un regex que coincida con cada etiqueta html inicial y final de párrafo (todo lo que hay en el medio). ¿Cómo lo hacemos?







pero hay muchas cosas en medio ... ¿Cómo lo representamos? Podríamos intentar hacer una clase de caracteres y adivinar qué caracteres hay, o podríamos utilizar metacarácter introducido anteriormente que no coincida con un salto de línea (punto) complementándolo con el cuantificador estrella, por ejemplo, y que coincida con cualquier cosa cero o más veces:







¡No es exactamente lo que buscábamos! ¿Qué está pasando aquí?




Queremos que coincida desde la etiqueta de párrafo inicial hasta una etiqueta de párrafo de cierre, no con la totalidad. Esto se debe a que, por defecto, los cuantificadores son golosos por naturaleza, por lo que intentan consumir el máximo posible. Se está diciendo: empezando por el principio, coger todo hasta la última ocurrencia que probablemente encontramos de esta etiqueta de cierre. Bueno, quizás a veces queremos eso, pero no en esta situación particular. Por ello, utilizar este tipo de comodín (punto) nos puede proporcionar a veces una coincidencia que no necesariamente queremos.




Por tanto, lo que tenemos que hacer aquí es modificar este cuantificador con otro cuantificador: el signo de interrogación.




El signo de interrogación se utiliza para hacer algo que no sea apetecible.







Cuando lo hacemos, podemos ver que tenemos coincidencias de párrafo individuales de apertura y de cierre. Por lo tanto, lo que ocurre aquí es que se está haciendo coincidir lo menos posible, contra lo que hacía antes, que era coincidir el máximo.




Podemos utilizar este signo de interrogación por sí mismo. Supongamos que tenemos un sitio web como texto fuente:







Vemos que coincide con el primero, pero no con el segundo. Podríamos escribir una alternancia:







para que coincida con los dos, pero lo podemos hacer más flexible, añadiendo la s y añadiendo el signo de interrogación por sí mismo:







Lo que hace este signo de interrogación es hacer opcional el carácter individual que lo acompaña. Por tanto, ahora estamos consiguiendo las dos coincidencias.
Si quisiéramos hacer un signo de interrogación literal porque, de nuevo, se trata de un tipo de carácter especial, deberíamos añadir la barra invertida (\?).

---

## RegEx 9: Iteración
- **URL:** https://fun.codelearn.es/theory#course_88_regex_9_iteraci_n
- **Guardado:** 2026-12-17 12:36:14 UTC

Extraños jeroglíficos > RegEx Basico > RegEx 8: Cuantificadores
            
            
              
                
  
  
  
  
  
    
  Cuantificadores
Hasta ahora sólo hemos visto coincidencias pequeñas y coincidencias de caracteres individuales, pero, regex tiene la capacidad de hacer coincidir varias cosas a la vez y esto se logra mediante cuantificadores.
Los dos cuantificadores que introduciremos son:

el cuantificador estrella * = 0 o más veces
el cuantificador suma + = 1 o más veces

Entonces, ¿cómo se aplican estas cosas? Veamos un ejemplo:
Lo que queremos hacer en lugar de coincidir con los caracteres individuales es hacer coincidir las palabras. Entonces, ¿cómo se consigue esto? Bueno, con cuantificadores.

Comenzamos utilizando una clase de caracteres, [a-z], y se han destacado todos los caracteres diferentes, pero, como decíamos, queremos palabras completas, por lo que hemos añadido uno de estos cuantificadores, [a-z]+. Ahora se han seleccionado todas las palabras diferentes. Lo que está pasando aquí es que, cualquier cosa de la a la z, una o más veces (también podríamos utilizar el * en esta situación), está coincidiendo. Estamos haciendo coincidir trozos en lugar de caracteres individuales. También lo podemos hacer contra los números:

Podemos utilizar + y * con metacaracters, no sólo con clases de caracteres:

El mismo efecto que el ejemplo anterior.
Los cuantificadores son muy útiles. Pero algo que hay que tener en cuenta los cuantificadores es que se consideran codiciosos por defecto. Esto significa que intentan "consumir" lo máximo posible. La mejor manera de explicarlo es con el ejemplo. Supongamos que queremos crear un regex que coincida con cada etiqueta html inicial y final de párrafo (todo lo que hay en el medio). ¿Cómo lo hacemos?

pero hay muchas cosas en medio ... ¿Cómo lo representamos? Podríamos intentar hacer una clase de caracteres y adivinar qué caracteres hay, o podríamos utilizar metacarácter introducido anteriormente que no coincida con un salto de línea (punto) complementándolo con el cuantificador estrella, por ejemplo, y que coincida con cualquier cosa cero o más veces:

¡No es exactamente lo que buscábamos! ¿Qué está pasando aquí?
Queremos que coincida desde la etiqueta de párrafo inicial hasta una etiqueta de párrafo de cierre, no con la totalidad. Esto se debe a que, por defecto, los cuantificadores son golosos por naturaleza, por lo que intentan consumir el máximo posible. Se está diciendo: empezando por el principio, coger todo hasta la última ocurrencia que probablemente encontramos de esta etiqueta de cierre. Bueno, quizás a veces queremos eso, pero no en esta situación particular. Por ello, utilizar este tipo de comodín (punto) nos puede proporcionar a veces una coincidencia que no necesariamente queremos.
Por tanto, lo que tenemos que hacer aquí es modificar este cuantificador con otro cuantificador: el signo de interrogación.
El signo de interrogación se utiliza para hacer algo que no sea apetecible.

Cuando lo hacemos, podemos ver que tenemos coincidencias de párrafo individuales de apertura y de cierre. Por lo tanto, lo que ocurre aquí es que se está haciendo coincidir lo menos posible, contra lo que hacía antes, que era coincidir el máximo.
Podemos utilizar este signo de interrogación por sí mismo. Supongamos que tenemos un sitio web como texto fuente:

Vemos que coincide con el primero, pero no con el segundo. Podríamos escribir una alternancia:

para que coincida con los dos, pero lo podemos hacer más flexible, añadiendo la s y añadiendo el signo de interrogación por sí mismo:

Lo que hace este signo de interrogación es hacer opcional el carácter individual que lo acompaña. Por tanto, ahora estamos consiguiendo las dos coincidencias.Si quisiéramos hacer un signo de interrogación literal porque, de nuevo, se trata de un tipo de carácter especial, deberíamos añadir la barra invertida (\?).

---

## RegEx 10: Grupos de captura
- **URL:** https://fun.codelearn.es/theory#course_88_regex_10_grupos_de_captura
- **Guardado:** 2026-12-17 12:36:14 UTC

Extraños jeroglíficos > RegEx Basico > RegEx 9: Iteración




Iteración



La iteración funciona como los cuantificadores, pero lo que buscamos coincide con una cantidad determinada de veces.




Digamos que queremos coincidir con cuatro cuatros. Podríamos utilizar las herramientas que ya hemos aprendido:







Lo que significa cuatro una o más veces, o literalmente podríamos escribir cuatro cuatros. Intentemos hacerlo mediante la iteración. La iteración utiliza la llave. Podríamos escribir:







Coincide con el cuatro, cuatro veces. Bastante sencillo. Si queremos coincidir con un intervalo, lo podríamos hacer, por ejemplo







El cuatro coincidirá, de dos a cuatro veces. Notarás que la iteración parece ser golosa porque hace coincidir los cuatro cuatros predeterminado. Agregando el cuantificador del signo de interrogación, estamos predeterminando ahora como no goloso.







Intentando con un número más largo:







Sin el cuantificador 4{2,4} cogerá cuatro cuatros y luego, para la siguiente coincidencia, cogerá dos.




Esto es casi todo con la iteración. Veamos otro ejemplo:







Si se tratara de una 6 iteración, no funcionaría porque es una palabra de cinco letras.







Si lo intentamos con otros números:







Cogería los tres primeros, o dos pares de dos.




Hay una manera de crear un intervalo que es infinito, por lo que podemos hacer algo como hacer coincidir un carácter infinitas veces.




[a-zA-z0-9 _]{1,} es equivalente a [a-zA-z0-9 _]+ (y, al mismo tiempo, [a-zA-z0-9 _]{0,} equivale en [a-zA -Z0-9 _]*).




Pero imaginemos que sólo queremos coger uno o dos caracteres de Hello. Podríamos utilizar:

---

## RegEx 11: Mirando alrededor (lookarounds)
- **URL:** https://fun.codelearn.es/theory#course_88_regex_11_mirando_alrededor_lookarounds
- **Guardado:** 2026-12-17 12:36:14 UTC

Extraños jeroglíficos > RegEx Basico > RegEx 10: Grupos de captura
            
            
              
                
  
  
  
  
  
    
  Grupos de captura
Veamos qué son los grupos de captura a través de un ejemplo.

Se trata de una coincidencia muy sencilla. Un grupo de captura coge un segmento y lo guarda en la memoria y, además, tiene el efecto añadido de asignarle una variable. Esta variable comienzo por 1 y aumenta a 9. Todo lo que decimos aquí es que, ahora mismo, se ha capturado este texto y lo ha guardado en una variable, y esta variable es la número 1. Podemos referenciar (invocar) el contenido de esta variable en el contexto de esta expresión regular simplemente haciendo \1 (o el número de variable que corresponda).

Todo lo que estamos diciendo es que acabamos de hacer catcat de una manera diferente, utilizando el grupo de captura y la variable 1. Hasta aquí es fácil.
Lo que resulta útil es cuando empezamos a hacer cosas en programas y podremos seleccionar diferentes segmentos y después manipularlos.
Incluso podemos hacer una búsqueda y sustituir lo que nos interese mediante expresiones regulares (algo en lo que no estamos entrando en esta aventura).
También podemos utilizar cuantificadores y iteraciones contra estos grupos de captura.

Simplemente repite este segmento una y otra.

Lo que haremos será proporcionar un ejemplo de cómo podemos hacer coincidir específicamente algo. Supongamos que tenemos una lista de URL y que sólo queremos los dominios. No queremos las rutas y no nos importa lo demás. Si usamos lo que hemos aprendido hasta ahora sobre los grupos de captura, podemos escribir algo así.

Por lo tanto, si estuviéramos utilizando un lenguaje de programación, podríamos coger el grupo de captura (la variable) y utilizarlo, descartando el resto.
También es posible tener grupos que no capturan. Los grupos que no capturan son casi la misma idea de que un grupo de capura, pero no quedan registrados en la memoria. Veámoslo con un ejemplo:

Se ha creado un grupo de captura, un segmento, pero no se guarda ninguna variable con el contenido de Hello. Esto nos puede resultar útil porque sólo hay disponibles nueve grupos de captura (variables), pero todavía es más útil poder crear segmentos de grupo contra los que podemos lanzar cuantificadores.

Hay que recordar, sobre todo, la sintaxis: tenemos que poner el signo de interrogación dos puntos delante, y eso hará que sea un grupo de no captura.

---

## RegEx 12: Límites de palabras (word boundaries)
- **URL:** https://fun.codelearn.es/theory#course_88_regex_12_l_mites_de_palabras_word_boundaries
- **Guardado:** 2026-12-17 12:36:14 UTC

Extraños jeroglíficos > RegEx Basico > RegEx 11: Mirando alrededor (lookarounds)




Mirando alrededor (lookarounds)



Hay dos tipos diferentes de lookarounds: mirada adelante (lookahead) y mirada atrás (lookbehind), y cada una tiene una versión positiva y una negativa, y se llaman afirmaciones de anchura cero (zero-width assertion). Esto quiere decir que afectan el resultado de la coincidencia, pero no se incluyen en el resultado. Veamos algunos ejemplos para dar sentido a todo esto.




Supongamos que tenemos un texto de muestra y queremos hacer coincidir la palabra cool, pero sólo si hay un espacio y un cat más adelante. Haremos una lookahead positivo.




Si escribimos directamente la palabra cool, se seleccionarán todos los cool.







No es lo que queríamos. Probamos una lookahead positivo. Empezamos por un de grupo que no captura:







Encuentra la palabra cool y, después, mira hacia delante y dice: ¿existe \ cat? Si es posible encontrarlo, tenemos una coincidencia.




Para un lookahead negativo, todo lo que tenemos que hacer es cambiar el = por una exclamación (!):







En este caso estamos diciendo: buscar la palabra cool y, a continuación, observar adelante y, si la expresión no existe, hacer coincidencia.




Ahora es el momento de lookbehind. Supongamos que, en el escenario anterior, queríamos seleccionar la palabra cat, pero sólo si tiene delante la palabra cool y un espacio en blanco. La misma idea, pero, esta vez, se trata de un (?<=cool \)







Y la negación de esto es hace, de nuevo, cambiando el signo de igual por una exclamación:







Y eso es casi todo sobre los lookarounds.




Algo que hay que recordar los lookarounds negativos es que el patrón que buscamos debe ser de ancho fijo, lo que significa que debe ser la cantidad exacta de caracteres, no podemos utilizar cuantificadores. Por lo tanto, esto generaría un error:



(?<!cool\ *)cat



Se producirá un error que nos dirá "invalid expression lookbehind assertion is not fixed width."




Esto no lo tiene en cuenta los lookarounds positivos, pues pueden utilizar cuantificadores o cualquier cosa que queramos.



cool(?=-+)

---

## RegEx 13: Anclajes
- **URL:** https://fun.codelearn.es/theory#course_88_regex_13_anclajes
- **Guardado:** 2026-12-17 12:36:14 UTC

Extraños jeroglíficos > RegEx Basico > RegEx 12: Límites de palabras (word boundaries)




Límites de palabras (word boundaries)



Un límite de palabra es otro tipo de metacarácter y se representa por \b, y puede aparecer antes o después del patrón a buscar.




Este metacarácter intenta hacer coincidir casos en los que un carácter de palabra pasa a una no-palabra. ¿Y qué significa esto? Por ejemplo, dado el siguiente texto fuente:







Si buscamos el patrón woo, tenemos dos coincidencias.




El metacarácter \b trata de hacer coincidir el patrón solo si aparece por sí mismo, no en el contexto de un texto más largo:







Así pues, la expresión regular woo\b funciona de la siguiente manera:





woo → Busca exactamente la cadena "woo".


\b → Representa un límite de palabra (word boundary), es decir, asegura que "woo" esté al final de una palabra. ¡Atención! En este caso, "woo" puede aparecer dentro de otra palabra siempre que lo que venga después sea un límite de palabra.

---

## RegEx 14: Modificadores
- **URL:** https://fun.codelearn.es/theory#course_88_regex_14_modificadores
- **Guardado:** 2026-12-17 12:36:14 UTC

Extraños jeroglíficos > RegEx Basico > RegEx 13: Anclajes
            
            
              
                
  
  
  
  
  
    
  Anclajes
Los anclajes son patrones que coinciden en el inicio o el final de una cadena.
Utilizaremos el carácter de quilates (^) pero no en una clase de caracteres. En este contexto, significa algo totalmente diferente. Significa el inicio de una cadena.
También está el signo dólar ($) que significa el final de la cadena.
Veámoslo en un ejemplo. Supongamos que tenemos un texto de origen y que queremos hacer coincidir con el this de la primera frase (no ambas):

Podemos utilizar un quilate. Este quilate es el ancla.
Si quisiéramos la primera palabra del texto (fuera la que fuera), hubiéramos podido utilizar.

Y esta podría ser cualquier palabra.
Si quisiéramos hacer algo así para el final, podríamos escribir algo así:

Y ya lo tendríamos!

---

## RegEx 15: Ejemplo 1: Números de teléfono
- **URL:** https://fun.codelearn.es/theory#course_88_regex_15_ejemplo_1_n_meros_de_tel_fono
- **Guardado:** 2026-12-17 12:36:14 UTC

Extraños jeroglíficos > RegEx Basico > RegEx 14: Modificadores




Modificadores



Los modificadores cambian el comportamiento de los patrones regex y hay dos métodos para invocarlos:





Método en línea (Inline)


Método final del patrón (End of the pattern)





El segundo método se basa en el lenguaje de programación o aplicación, por lo que nos centraremos en el método en línea.




Los modificadores que aprenderemos son m, i, s y x. ¿Qué significan? Veámoslo uno a uno:




(?m) está relacionado con los anclajes y trata el regex como un modo de varias líneas. Imaginemos que queremos hacer coincidir la primera palabra de cada línea de un conjunto de cadenas:







Utilizando ^\w+ sólo hemos coincidido con la primera línea. Podríamos coincidir utilizando la regla regular siguiente:







Ahora lo hemos conseguido. Y también funciona para el anclaje del final:







Otro modificador que podemos utilizar es el modificador que no distingue entre mayúsculas y minúsculas, (?i)







Aún coincidirá con las mayúsculas, aunque ahora también incluirá las minúsculas.




Como sabemos, podemos utilizar el punto para hacer coincidir cualquier carácter que no sea una salto de línea:







Coincide con cualquier carácter que no sea una nueva línea una o más veces. Pero si usamos el modificador (?s), también coincidirá con líneas nuevas y lo cogerá todo







Por lo tanto, deberíamos tener mucha precaución a la hora de utilizar este modificador.




El último modificador que veremos es el modificador (?x), que es el modo de espacio libre con comentarios activados.




Este hace que las regex sean bastante legibles y altamente mantenibles.







Lo único que hay que recordar en este modo es que ahora hemos de escapar de los espacios.




Por último, pero no menos importante, podemos utilizar todos los modificadores que queramos juntos y no importa el orden. Podemos invocar todos a la vez




(?mix) equivale a (?ximo)

---

## RegEx 16: Ejemplo 2: datos CSV
- **URL:** https://fun.codelearn.es/theory#course_88_regex_16_ejemplo_2_datos_csv
- **Guardado:** 2026-12-17 12:36:15 UTC

Extraños jeroglíficos > RegEx Basico > RegEx 15: Ejemplo 1: Números de teléfono




Ejemplo 1: Números de teléfono



En este primer ejemplo, haremos coincidir algunos números de teléfono.




Supongamos que tenemos una lista con números de teléfono de los Estados Unidos y de Canadá como la siguiente.



123-456-5555
(123) 222-1234
123 555 5555
123.777.7979
+91 (123) 455-6000



Algo importante que hay que recordar sobre la creación de patrones para cosas como esta o para cualquier otra es que no debemos pensar que estas soluciones sean únicas. Las regex son bastante fluidas. Debemos reaccionar a los datos que se nos proporcionan. Por tanto, no hay ningún patrón regex que sea una solución mágica y valga para todo.




Empezemos con la expresión regular para resolver este ejemplo. Es un poco complicado porque hay todo tipo de cosas diferentes que son interesantes en el texto de origen. Por ejemplo, el +91 para llamadas internacionales es un buen punto para empezar, ya que es el ejemplo más singular o la ocurrencia más única de estos caracteres. Lo que haremos es empezar poniendo algunos modificadores: (?mx). Con esto, tenemos el modo multilínea y el modo de espacio libre. Ahora la anclaremos al principio con un grupo que no sea de captura. Debemos escapar el signo +, porque tiene un significado especial (es cuantificador) y tiene dígitos (uno o dos):







A continuación, podemos ver que después hay un espacio. Como se puede ver en los ejemplos, todo este grupo que no es de captura debe hacerse opcional mediante el signo de interrogación:







Ahora es hora de tratar los paréntesis. La mejor parte del modo libre (?x) es que podemos crear una nueva línea, aumentando la legibilidad.




Tenemos un paréntesis, ocurrencias de 3 dígitos y luego hay otro paréntesis. Pero debemos recordar que estos paréntesis son opcionales.







Lo que vendrá después es detectar diferentes ocurrencias: podrían ser puntos, podrían ser espacios, podrían ser guiones. Por lo tanto, creamos una clase de caracteres:







Como sólo pasará una vez, no es necesario que pongamos un cuantificador. A continuación, hay dígitos (tres dígitos, más concretamente):







Tenemos nuevaments puntos, espacios y guiones, por lo que podemos reutilizar la regla anterior:







Y, finalmente, sólo hay otro dígito cuatro veces.







Por lo tanto, hemos conseguido cumplir perfectamente todos estos ejemplos. La regex completa final es



(?mx)
^(?:\+\d{1,2}\ )?
\(?\d{3}\)?
[\ \.-]
\d{3}
[\ \.-]
\d{4}



Veamos cómo quedaría esta expresión regular en una línea:



(?mx)
^(?:\+\d{1,2}\ )?\(?\d{3}\)?[\ \.-]\d{3}[\ \.-]\d{4}



De ahí que las regex tienen mala fama porque, si lo veis, son muy difíciles de descifrar (¡incluso para nosotros!).




Por lo tanto, desglosarlo en componentes realmente ayuda a ver todos los pequeños trozos y su funcionamiento.




Y es así como debemos afrontar proyectos como éste: sólo hay que tratar una cosa a la vez y construirlo con todas las reglas que hemos aprendido.

---

## RegEx 17: Ejemplo 3: datos provenientes del comando "ls"
- **URL:** https://fun.codelearn.es/theory#course_88_regex_17_ejemplo_3_datos_provenientes_del_comando_ls
- **Guardado:** 2026-12-17 12:36:15 UTC

Extraños jeroglíficos > RegEx Basico > RegEx 17: Ejemplo 3: datos provenientes del comando "ls"




Ejemplo 3: datos provenientes del comando "ls"



Vamos a elaborar un proyecto que seleccione la información de los permisos y el nombre del archivo / directorio (que es la primera y la última columna de los datos), a partir de una ejecución del comando ls -la (recordemos que ls muestra el contenido de un directorio).




El texto de origen tendrá el siguiente aspecto:



total 440
drwxr-xr-x+  61 codelearn  staff    1952 25 gen 08:20 .
drwxr-xr-x    7 root       admin     224 28 mai  2019 ..
-r--------    1 codelearn  staff       8 12 jun  2018 .CFUserTextEncoding
-rw-r--r--@   1 codelearn  staff   14340 22 gen 15:47 .DS_Store
drwxr-xr-x    6 codelearn  staff     192 13 mar  2020 .IdentityService
drwx------   26 codelearn  staff     832 26 gen 09:17 .Trash
drwxr-xr-x    4 codelearn  staff     128 22 gen  2016 .adobe
drwxr-xr-x    3 codelearn  staff      96 13 mar  2020 .android
drwxr-xr-x   15 codelearn  staff     480  7 des 15:35 .atom
-rw-------    1 codelearn  staff   10165  7 des 11:48 .bash_history
-rw-r--r--    1 codelearn  staff      25 23 oct  2019 .bash_profile
drwx------    9 codelearn  staff     288 26 gen 11:30 .bash_sessions
drwx------    4 codelearn  staff     128 15 feb  2016 .cache
drwxr-xr-x    3 codelearn  staff      96  3 jun  2019 .cocoapods
drwx------   10 codelearn  staff     320 13 mar  2020 .config
drwx------    3 codelearn  staff      96  5 set  2016 .cups
-rw-r--r--    1 codelearn  staff      78 24 jul  2020 .gitconfig
drwxr-xr-x    6 codelearn  staff     192  7 des  2016 .gradle
drwxr-xr-x    3 codelearn  staff      96 15 feb  2016 .jssc



Empezaremos poniendo algunos modificadores: (?mx). Con esto, tenemos el modo multilínea y el modo de espacio libre. El modificador (?m) cambia el funcionamiento del ancla, de modo que, en lugar del comienzo y del final de la cadena, vale para cada línea individual.




Empezamos con un ancla seguida de cualquier cosa que no sea un espacio, porque no sabemos qué caracteres se representarán (pero seguro que no son espacios), una o varias veces.







Hacemos ahora una alteración y volvemos a decir cualquier cosa que no sea un espacio hasta el final.







¡Y ya lo tenemos!

---

## RegEx 18: Ejemplo 4: tablas HTML
- **URL:** https://fun.codelearn.es/theory#course_88_regex_18_ejemplo_4_tablas_html
- **Guardado:** 2026-12-17 12:36:15 UTC

Extraños jeroglíficos > RegEx Basico > RegEx 17: Ejemplo 3: datos provenientes del comando "ls"
            
            
              
                
  
  
  
  
  
    
  Ejemplo 3: datos provenientes del comando "ls"
Vamos a elaborar un proyecto que seleccione la información de los permisos y el nombre del archivo / directorio (que es la primera y la última columna de los datos), a partir de una ejecución del comando ls -la (recordemos que ls muestra el contenido de un directorio).
El texto de origen tendrá el siguiente aspecto:
total 440drwxr-xr-x+  61 codelearn  staff    1952 25 gen 08:20 .drwxr-xr-x    7 root       admin     224 28 mai  2019 ..-r--------    1 codelearn  staff       8 12 jun  2018 .CFUserTextEncoding-rw-r--r--@   1 codelearn  staff   14340 22 gen 15:47 .DS_Storedrwxr-xr-x    6 codelearn  staff     192 13 mar  2020 .IdentityServicedrwx------   26 codelearn  staff     832 26 gen 09:17 .Trashdrwxr-xr-x    4 codelearn  staff     128 22 gen  2016 .adobedrwxr-xr-x    3 codelearn  staff      96 13 mar  2020 .androiddrwxr-xr-x   15 codelearn  staff     480  7 des 15:35 .atom-rw-------    1 codelearn  staff   10165  7 des 11:48 .bash_history-rw-r--r--    1 codelearn  staff      25 23 oct  2019 .bash_profiledrwx------    9 codelearn  staff     288 26 gen 11:30 .bash_sessionsdrwx------    4 codelearn  staff     128 15 feb  2016 .cachedrwxr-xr-x    3 codelearn  staff      96  3 jun  2019 .cocoapodsdrwx------   10 codelearn  staff     320 13 mar  2020 .configdrwx------    3 codelearn  staff      96  5 set  2016 .cups-rw-r--r--    1 codelearn  staff      78 24 jul  2020 .gitconfigdrwxr-xr-x    6 codelearn  staff     192  7 des  2016 .gradledrwxr-xr-x    3 codelearn  staff      96 15 feb  2016 .jssc
Empezaremos poniendo algunos modificadores: (?mx). Con esto, tenemos el modo multilínea y el modo de espacio libre. El modificador (?m) cambia el funcionamiento del ancla, de modo que, en lugar del comienzo y del final de la cadena, vale para cada línea individual.
Empezamos con un ancla seguida de cualquier cosa que no sea un espacio, porque no sabemos qué caracteres se representarán (pero seguro que no son espacios), una o varias veces.

Hacemos ahora una alteración y volvemos a decir cualquier cosa que no sea un espacio hasta el final.

¡Y ya lo tenemos!

---

## RegEx 19: ¿Por qué utilizamos el grep?
- **URL:** https://fun.codelearn.es/theory#course_88_regex_19_por_qu_utilizamos_el_grep
- **Guardado:** 2026-12-17 12:36:15 UTC

Extraños jeroglíficos > RegEx Basico > RegEx 18: Ejemplo 4: tablas HTML
            
            
              
                
  
  
  
  
  
    
  Ejemplo 4: tablas HTML
En este ejemplo tenemos un código HTML y, como se puede ver, es una tabl. Tiene tres columnas y tres filas y algunos datos que hacen referencia al nombre, apellidos y edad. Queremos coger los datos y no queremos coger las etiquetas. ¿Cómo lo hacemos? Vamos a empezar.
El texto de origen tendrá el siguiente aspecto:
<table style=“width:100%”>    <tr>        <th>First name</th>        <th>Last name</th>        <th>Age</th>    </tr>    <tr>        <td>Babar</td>        <td>The Green</td>        <td>180</td>    </tr>    <tr>        <td>Fairy</td>        <td>Ot the Good Ideas</td>        <td>20</td>    </tr></table>
Primero utilizaremos el modificador freespace (?x) para hacerlo todo más legible.
A continuación, haremos coincidir todo lo que no sea una llave angular:

Todo lo que no sea una llave angular una o más veces no parece demasiado útil hasta ahora, pero usaremos un lookbehind positivo para reunirloHa funcionado! Entonces qué ha pasado? Seguimos haciendo coincidir todo lo que no sea una llave angular una o más veces, pero también debe ser cierto que, mirando atrás, debe haber un <td>. todo.

¡Ha funcionado! Entonces, ¿qué ha pasado? Seguimos haciendo coincidir todo lo que no sea una llave angular una o más veces, pero también debe ser cierto que, mirando atrás, debe haber un <td>.

---

## RegEx 20: Buscar una cadena
- **URL:** https://fun.codelearn.es/theory#course_88_regex_20_buscar_una_cadena
- **Guardado:** 2026-12-17 12:36:15 UTC

Extraños jeroglíficos > RegEx a Linux > RegEx 19: ¿Por qué utilizamos el grep?




¿Para qué usamos grep?



Grep es una herramienta de línea de comandos que se puede usar en entornos Linux para buscar cadenas de texto.




Se puede usar grep para buscar en un fichero una cierta palabra o combinación de palabras o se puede canalizar la salida de otros comandos Linux a grep, de modo que grep pueda mostrarle sólo la salida que necesita ver.




Veamos su uso mediante un ejemplo habitual.




Digamos que queremos comprobar el contenido de un directorio para ver si existe una carpeta llamada Documents. Habitualmente, esto se puede realizar mediante el uso del comando “ls” pero, para hacer todo este proceso de chequeo de los contenidos del directorio aún más rápido, se puede canalizar mediante una pipe la salida del comando ls al comando grep.




 




El uso del comando grep nos ha ahorrado tiempo al aislar rápidamente la palabra que buscábamos del resto de la salida innecesaria que producía el comando ls.




Si la carpeta Documents no existiera, grep no devolvería ningua salida. Por lo tanto, si grep no devuelve nada, significa que no se pudo encontrar la palabra que se buscaba.




 




Evidentemente, también se puede utilizar el comando grep directamente sobre un archivo para buscar una palabra o expresión específica, sin tener que utilizar pipes :)




Supongamos que tenemos un archivo llamado notas.txt y queremos buscar la palabra "examen" dentro de este archivo. Podemos utilizar el comando grep de la siguiente manera



grep examen notas.txt



En este caso, grep buscará directamente dentro del archivo notas.txt y mostrará todas las líneas que contengan la palabra "examen". Esto es útil cuando sabemos exactamente en qué archivo queremos realizar la búsqueda, sin necesidad de canalizar la salida de otro comando.




Si no hay ninguna línea en el archivo que contenga la palabra "examen", grep tampoco devolverá ningún resultado, indicando que no se ha encontrado ninguna coincidencia en el archivo.

---

## RegEx 21: Buscar varias cadenas
- **URL:** https://fun.codelearn.es/theory#course_88_regex_21_buscar_varias_cadenas
- **Guardado:** 2026-12-17 12:36:15 UTC

Extraños jeroglíficos > RegEx a Linux > RegEx 20: Buscar una cadena
            
            
              
                
  
  
  
  
  
    
  Buscar una cadena
Si se necesita buscar una cadena de texto, en lugar de una sola palabra, se tendrá que "envolver" la cadena entre comillas. Por ejemplo, ¿qué pasaría si tuviéramos que buscar el directorio “My Documents” en lugar del directorio “Documents” de una sola palabra?
 
Grep aceptará tanto comillas simples como dobles, así que se pueden "envolver" las cadenas de texto con cualquiera de las dos.
Aunque grep se utiliza a menudo para buscar la salida canalizada desde otras herramientas de línea de comandos, también puede utilizarse para buscar documentos directamente. A continuación, se muestra un ejemplo en el que buscamos una cadena de texto en un documento de texto.

---

## RegEx 22: Diferencia entre grep egrep fgrep pgrep zgrep
- **URL:** https://fun.codelearn.es/theory#course_88_regex_22_diferencia_entre_grep_egrep_fgrep_pgrep_zgrep
- **Guardado:** 2026-12-17 12:36:15 UTC

Extraños jeroglíficos > RegEx a Linux > RegEx 21: Buscar varias cadenas
            
            
              
                
  
  
  
  
  
    
  Buscar varias cadenas
También se puede usar grep para encontrar múltiples palabras o cadenas. Se puede especificar múltiples patrones usando el parámetro -e.
Vamos a intentar buscar en un documento de texto dos cadenas diferentes:
 
Hay que hacer notar que sólo es necesario usar comillas alrededor de las cadenas que contienen espacios.

---

## RegEx 23: Diferencia entre find y grep
- **URL:** https://fun.codelearn.es/theory#course_88_regex_23_diferencia_entre_find_y_grep
- **Guardado:** 2026-12-17 12:36:15 UTC

Extraños jeroglíficos > RegEx a Linux > RegEx 22: Diferencia entre grep egrep fgrep pgrep zgrep




Diferencia entre grep egrep fgrep pgrep zgrep



Históricamente, varias opciones de grep se incluyeron en diferentes distribuciones de Linux. En los sistemas Linux modernos, podemos encontrar estas opciones disponibles en el comando grep básico, pero es común ver que las distribuciones también soportan los otros comandos.




En la página principal del manual de grep podemos encontrar los que incluye nuestra distribución:







Por ejemplo, egrep és una opción de grep que interpretará un patrón como una expresión regular extendida.




 




egrep es equivalent a grep -E.




Hay dos versiones diferentes de la sintaxis de las expresiones regulares: la "básica'' y la "extendida''. En algunas implementaciones (como en la del grep de GNU), no hay ninguna diferencia entre las dos en cuanto a la funcionalidad disponible con cada una. En otras implementaciones, las expresiones regulares básicas son menos potentes. Habitualmente, en las expresiones regulares básicas, los metacarácteres ?, +, {, |, ( y ) pierden su significado especial y, en su lugar, hay que emplear las versiones protegidas por la barra inclinada inversa \?, \+, \{, \|, \( y \).




Hay un montón de cosas diferentes que pueden hacerse con esto, pero a continuación se muestra un ejemplo del uso de una expresión regular con grep.




Por ejemplo, supongamos que queremos buscar en un documento de texto aquellas cadenas que contengan dos letras ‘p’ consecutivas:







o







 




fgrep es el equivalente a grep -F.




Esta versión de grep interpretará un patrón como una lista de cadenas fijas, e intentará hacer coincidir cualquiera de ellas. Es útil cuando se necesita buscar caracteres con funciones especiales en las expresiones regulares. Esto significa que no se tienen que escapar los caracteres especiales como lo haríamos con el grep regular.







 




 




pgrep es un comando para buscar el nombre de un proceso en ejecución en nuestro sistema y devolver sus respectivos ID de proceso. Por ejemplo, podemos usarlo para encontrar el ID del proceso del demonio bash:







Esto es similar en función a sólo canalizar la salida del comando ‘ps’ a grep.







Podríamos usar esta información para cerrar un proceso en ejecución o para resolver problemas con los servicios que se ejecutan en nuestro sistema.




 




zgrep se utiliza para buscar un patrón en los archivos comprimidos. Nos permite buscar los archivos dentro de un archivo comprimido sin tener que descomprimirlo primero, lo que básicamente nos ahorra uno o dos pasos extra.




 







zgrep también funciona con ficheros tar, pero sólo nos dirá si ha podido encontrar una coincidencia o no.

---

## RegEx 24: Búsqueda recursiva
- **URL:** https://fun.codelearn.es/theory#course_88_regex_24_b_squeda_recursiva
- **Guardado:** 2026-12-17 12:36:15 UTC

Extraños jeroglíficos > RegEx a Linux > RegEx 23: Diferencia entre find y grep
            
            
              
                
  
  
  
  
  
    
  Diferencia entre find y grep
Es importante recordar que find y grep son dos comandos con dos funciones muy diferentes, aunque ambos se usan para “encontrar” algo que el usuario especifica.
La principal diferencia es que find se usa para buscar archivos y directorios usando filtros, mientras que grep sirve para buscar un patrón dentro de un archivo o proceso(s) de búsqueda
find es un comando para buscar archivo(s) y carpeta(s) usando filtros como: tamaño, tiempo de acceso, tiempo de modificación. El comando de búsqueda enumera todos los archivos dentro de un directorio y sus subdirectorios que coinciden con un conjunto de filtros. Este comando se usa más comúnmente para buscar todos los archivos que tienen un nombre determinado.
En cambio grep puede resultar muy útil, por ejemplo, para encontrar un archivo cuando lo usas para buscar en la salida del comando ls (como mostramos en los primeros ejemplos del capítulo).
Sin embargo, si se necesita buscar en profundidad (también dicho recursivamente) en la estructura de directorios de nuestro equipo el nombre de un archivo (o parte del nombre del archivo si usa un comodín, es decir, el asterisco), es mejor usar el comando find.
El uso del comando find sigue el siguiente patrón:
$ find /path/to/search -name name-of-file
 
La salida anterior muestra que el comando find ha podido localizar con éxito el archivo que buscamos.

---

## RegEx 25: Captura de espacio o tabulación
- **URL:** https://fun.codelearn.es/theory#course_88_regex_25_captura_de_espacio_o_tabulaci_n
- **Guardado:** 2026-12-17 12:36:15 UTC

Extraños jeroglíficos > RegEx a Linux > RegEx 24: Búsqueda recursiva
            
            
              
                
  
  
  
  
  
    
  Búsqueda recursiva
El comando grep dispone de la opción -r para buscar recursivamente un patrón especificado en todos los archivos de un directorio y sus subdirectorios.
$ grep -r pattern /directory/to/search
Si no especifica un directorio, grep sólo buscará en nuestro directorio de trabajo actual.

En este ejemplo podemos ver que grep solo ha encontrado dos archivos que coincidan con nuestro patrón, y ha devuelto los nombres de archivo y el directorio en el que se encuentran.

---

## RegEx 26: Usando expresiones regulares
- **URL:** https://fun.codelearn.es/theory#course_88_regex_26_usando_expresiones_regulares
- **Guardado:** 2026-12-17 12:36:15 UTC

Extraños jeroglíficos > RegEx a Linux > RegEx 25: Captura de espacio o tabulación




Captura de espacio o tabulación



Como mencionamos anteriormente en nuestra explicación de cómo buscar una cadena, se puede envolver el texto a buscar dentro de las comillas si el texto contiene espacios.




És posible escribir uno o varios espacios dentro de las comillas para que el grep busque ese carácter.







Hay varias maneras diferentes de buscar tabulaciones con grep, pero la mayoría de los métodos son experimentales o pueden ser inconsistentes en las diferentes distribuciones. La forma más fácil es simplemente buscar el carácter de tabulación en sí, que se puede producir pulsando ctrl+v en el teclado, seguido de tabulación.




NOTA: Normalmente, al pulsar tab en una ventana de terminal se le indica al terminal que se desea autocompletar un comando, pero si se pulsa la combinación ctrl+v de antemano, el tabulador se escribirá como se espera normalmente en un editor de texto.







Conocer este pequeño truco es especialmente útil cuando se revisan los ficheros de configuración en Linux, ya que los tabuladores se usan frecuentemente para separar los comandos de sus valores.

---

## RegEx 27: Grep en archivos gz sin descomprimir
- **URL:** https://fun.codelearn.es/theory#course_88_regex_27_grep_en_archivos_gz_sin_descomprimir
- **Guardado:** 2026-12-17 12:36:15 UTC

Extraños jeroglíficos > RegEx a Linux > RegEx 26: Usando expresiones regulares
            
            
              
                
  
  
  
  
  
    
  Usando expresiones regulares
La funcionalidad de grep se amplía aún más mediante el uso de expresiones regulares, lo que le proporciona al comando una mayor flexibilidad en sus búsquedas.
Como ya sabemos, existen varias opciones a la hora de componer las expresiones regulares. A continuación, repasaremos algunas de las más comunes a medida que vamos viendo algunos ejemplos.
Los corchetes [] se utilizan para hacer coincidir cualquiera de un conjunto de caracteres.

Este comando devolverá cualquier línea en la que se encuentren los textos ‘Codelearn 1’, ‘Codelearn 2’ o ‘Codelearn 3’.
[-] Los corchetes con guion se pueden utilizar para especificar un rango de caracteres, ya sea numérico o alfabético.

Obtenemos la misma salida que antes, pero el comando es mucho más fácil de escribir, especialmente si tenemos un rango mayor de números o letras.
^ el quilate se utiliza para buscar un patrón que sólo se produce al principio de una línea.
 
[^] los corchetes con quilate se utilizan para excluir caracteres de un patrón de búsqueda.
 
$ el signo de dólar se utiliza para buscar un patrón que sólo ocurre al final de una línea.
 
. el punto se usa para coincidir con cualquier carácter, por lo que es un comodín, pero sólo para un único carácter.

---

## RegEx 28: Grep direcciones de correo electrónico desde un archivo
- **URL:** https://fun.codelearn.es/theory#course_88_regex_28_grep_direcciones_de_correo_electr_nico_desde_un_arc
- **Guardado:** 2026-12-17 12:36:15 UTC

Extraños jeroglíficos > RegEx a Linux > RegEx 27: Grep en archivos gz sin descomprimir
            
            
              
                
  
  
  
  
  
    
  Grep en ficheros gz sin descomprimir
Como hemos mostrado anteriormente, el comando zgrep puede utilizarse para buscar en los archivos comprimidos sin tener que descomprimirlos primero.
$ zgrep word-to-search /path/to/file.gz
También puede utilizar el comando zcat para mostrar el contenido de un archivo gz, y luego canalizar esa salida a grep para aislar las líneas que contienen la cadena de búsqueda (lo cual resulta más potente que zgrep):
$ zcat file.gz | grep word-to-search

---

## RegEx 30: Grep Direcciones IP
- **URL:** https://fun.codelearn.es/theory#course_88_regex_30_grep_direcciones_ip
- **Guardado:** 2026-12-17 12:36:15 UTC

Extraños jeroglíficos > RegEx a Linux > RegEx 28: Grep direcciones de correo electrónico desde un archivo




Grep direcciones de correo electrónico desde un archivo




Podemos usar una expresión regular para extraer todas las direcciones de correo electrónico de un archivo de texto.




Supongamos que tenemos un archivo de nombre email.txt con el siguiente contenido.



Babar babar@codelearn.comFairy fairy@codeleaarn.comPirus pirus@codelearn.com



Podríamos usar el comando grep con la regex siguiente:



$ grep -o "[a-zA-Z0-0\.\?\_\?\-\?]*@[a-zA-Z0-0\.\?\_\?\-\?]" email.txt



La opción -o sólo extraerá la dirección de correo electrónico, en lugar de mostrar la línea completa que contiene la dirección de correo electrónico. Esto da como resultado una salida más limpia.







Como con la mayoría de las cosas en Linux, hay más de una manera de hacer esto. También se puede usar egrep y un conjunto diferente de expresiones. Pero el ejemplo anterior funciona muy bien y es una forma bastante sencilla de extraer las direcciones de correo electrónico e ignorar todo lo demás.

---

## RegEx 29: Condición ó (alternancia)
- **URL:** https://fun.codelearn.es/theory#course_88_regex_29_condici_n_alternancia
- **Guardado:** 2026-12-17 12:36:15 UTC

Extraños jeroglíficos > RegEx a Linux > RegEx 30: Grep Direcciones IP




Grep Direcciones IP




El uso de grep para obtener direcciones IP puede ser un poco complejo porque no podemos decirle a grep que busque 4 números separados por puntos (bueno, podríamos, pero ese comando también tiene el potencial de devolver direcciones IP inválidas).




El siguiente comando encontrará y aislará sólo las direcciones IPv4 válidas de un fichero de texto con el resultado de la ejecución del comando ifconfig:



$ grep -E -o "(25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.(25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.(25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.(25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)" ips.txt



 




Para evitar que se repita la información y que nuestra pantalla se inunde de datos, podemos canalizar los comandos grep a los comandos uniq y more.

---

## RegEx 31: Ignorar la sensibilidad a las mayúsculas y minúsculas
- **URL:** https://fun.codelearn.es/theory#course_88_regex_31_ignorar_la_sensibilidad_a_las_may_sculas_y_min_scul
- **Guardado:** 2026-12-17 12:36:15 UTC

Extraños jeroglíficos > RegEx a Linux > RegEx 29: Condición ó (alternancia)
            
            
              
                
  
  
  
  
  
    
  Condición o (alternancia)
Existen varias formas diferentes de usar una condición con grep, pero mostraremos la que requiere el mínimo de pulsaciones de teclas y es más fácil de recordar:
$ grep -E 'string1|string2' filename
o, técnicamente, utilizar egrep es aún más rápido:
$ egrep 'string1|string2' filename
 El carácter | permite buscar coincidencias con el primer patrón y, si no se encuentran, con el segundo patrón.

---

## RegEx 32: Coincidencia exacta
- **URL:** https://fun.codelearn.es/theory#course_88_regex_32_coincidencia_exacta
- **Guardado:** 2026-12-17 12:36:15 UTC

Extraños jeroglíficos > RegEx a Linux > RegEx 31: Ignorar la sensibilidad a las mayúsculas y minúsculas
            
            
              
                
  
  
  
  
  
    
  Ignorar la sensibilidad a las mayúsculas y minúsculas
Por defecto, grep distingue entre mayúsculas y minúsculas, lo que significa que tenemos que ser preciso en el uso de las mayúsculas en la cadena de búsqueda.
Podemos evitar esto diciéndole a grep que ignore las mayúsculas y minúsculas con el uso de la opción -i.
$ grep -i string filename

Pero, ¿qué pasa si queremos buscar una cadena en la que la primera letra puede ser en mayúsculas o en minúsculas, pero el resto de la cadena debe ser en minúsculas o mayúsculas? Ignorar las mayúsculas y minúsculas con la opción -i no funcionará en este caso, así que una forma sencilla de hacerlo sería con corchetes.
$ grep [Ss]tring filename
Este comando le dice a grep que sea sensible a las mayúsculas y minúsculas excepto en la primera letra.

---

## RegEx 33: Patrón de exclusión
- **URL:** https://fun.codelearn.es/theory#course_88_regex_33_patr_n_de_exclusi_n
- **Guardado:** 2026-12-17 12:36:16 UTC

Extraños jeroglíficos > RegEx a Linux > RegEx 32: Coincidencia exacta




Coincidencia exacta




En los ejemplos anteriores, siempre que buscamos en nuestro documento la cadena “apple”, grep también devuelve “pineapple” como parte de la salida.




Para evitar esto, y buscar estrictamente “apple”, se puede usar el siguiente comando:



$ grep "\<apple\>" fruits.txt



También puede usarse la opción -w, que le dirá a grep que la cadena debe coincidir con la línea entera. Obviamente, esto sólo funcionará en situaciones en las que no espere que el resto de la línea tenga ningún texto.

---

## RegEx 34: Otras opciones útiles
- **URL:** https://fun.codelearn.es/theory#course_88_regex_34_otras_opciones_tiles
- **Guardado:** 2026-12-17 12:36:16 UTC

Extraños jeroglíficos > RegEx a Linux > RegEx 33: Patrón de exclusión




Patrón de exclusión



Para ver el contenido de un archivo, pero excluyendo determinados patrones de la salida, podemos utilizar el comando grep junto a la opción -v.



$ grep -v string-to-exclude filename






Como se puede ver en la captura de pantalla, la cadena que excluimos ya no se muestra cuando ejecutamos el mismo comando pero pasando el resultado a grep con la opción -v.

---

## RegEx 36: Regex con Python
- **URL:** https://fun.codelearn.es/theory#course_88_regex_36_regex_con_python
- **Guardado:** 2026-12-17 12:36:16 UTC

Extraños jeroglíficos > RegEx a Linux > RegEx 34: Otras opciones útiles




Otras opciones útiles


Grep con número de línea



Para mostrar el número de una línea en la que se encuentra la cadena de búsqueda, podemos usar grep con la opción -n.



$ grep -n string filename






 



Mostrar las líneas antes y después



Si se necesita un poco más de contexto para la salida de la aplicación grep, se puede mostrar la línea anterior y la posterior de la cadena de búsqueda especificada con la opción -c:



$ grep -c X string filename



Se pueden especificar el número de líneas a mostrar sustituyendo el valor X. En el ejemplo solo se ha mostrado una línea.







 



Ordenar el resultado



A pesar que el comando grep no ordena directament la salida, es posible canalizar la salida de grep mediante una pipe hacia el comando sort para así obtener el resultado ordenado. Hay que recordar que el valor de ordenación por defecto del comando sort es el orden alfabético.



$ grep string filename | sort

---

## RegEx 37: Metacaracteres
- **URL:** https://fun.codelearn.es/theory#course_88_regex_37_metacaracteres
- **Guardado:** 2026-12-17 12:36:16 UTC

Extraños jeroglíficos > RegEx a Python > RegEx 36: Regex con Python
            
            
              
                
  
  
  
  
  
    
  Cuando manejamos texto en Python, una de las operaciones más comunes es la búsqueda de un texto en otro texto (o, para decirlo de otra manera, la busqueda de una  subcadena en una cadena), ya sea para obtener su posición en el texto o simplemente para comprobar si está presente.
Si la cadena que buscamos es fija, los métodos como find(), index() o similares que Python incorpora nos servirán la mayoría de las veces. Pero si buscamos una subcadena con cierta forma, este proceso se vuelve más complejo.
Por ejemplo, al buscar direcciones de correo electrónico o números de teléfono, al validar campos de entrada, o si una letra mayúscula aparece seguida de dos minúsculas y de 5 dígitos entre 1 y 3; en todos estos casos, será necesario recurrir a las Expresiones Regulares para solucionar el problema.
Las expresiones regulares son un potente lenguaje de descripción de texto y no existe un lenguaje moderno que no permita usarlas. 
Las reglas con las que se forman son bastante simples pero, como ya sabemos, aprender a combinarlas correctamente requiere de práctica.
El uso de las expresiones regulares en Python viene dado por el paquete re, que hay que importar a nuestro código al inicio de cualquier proyecto que requiera el uso de las expresiones regulares.

---

## RegEx 38: Clases predefinidas
- **URL:** https://fun.codelearn.es/theory#course_88_regex_38_clases_predefinidas
- **Guardado:** 2026-12-17 12:36:16 UTC

Extraños jeroglíficos > RegEx a Python > RegEx 37: Metacaracteres




Vamos a empezar haciendo un pequeño repaso a algunos aspectos básicos de las expresiones regulares:



Metacaracteres



Se conoce como metacaracteres a aquellos caracteres que, dependiendo del contexto, tienen un significado especial para las expresiones regulares.




Como ya sabemos, si deseamos hacer coincidir alguno de estos metacaracteres en nuestro patrón, debemos escaparlos colocándoles una contrabarra (\) delante para buscarlos explícitamente.




A continuación se listan los más importantes:





Anclas: Indican que lo que queremos encontrar se encuentra al principio o al final de la cadena. Combinándolas, podemos buscar algo que represente a la cadena entera:



^pattern: coincide con cualquier cadena que comience con pattern.


pattern$: coincide con cualquier cadena que termine con pattern.


pattern: coincide con la cadena exacta pattern.






Clases de caracteres: Se utilizan cuando se quiere buscar un caracter dentro de varias posibles opciones. Una clase se delimita entre corchetes y lista posibles opciones para el caracter que representa:



[abc]: coincide con a, b, o c


[387ab]: coincide con 3, 8, a o b


[rf]un: coincide con run o fun.


Para evitar errores, en caso de que queramos crear una clase de caracteres que contenga un corchete, debemos escribir una barra \ delante, para que el motor de expresiones regulares lo considere un caracter normal: la clase [ab\[] coincide con a, b y [









 



Rangos



Si queremos encontrar un número, podemos usar una clase como [0123456789], o podemos utilizar un rango.




Un rango es una clase de caracteres abreviada que se crea escribiendo el primer caracter del rango, un guión y el último caracter del rango. Múltiples rangos pueden definirse en la misma clase de caracteres.





[a-c]: equivale a [abc]


[0-9]: equivale a [0123456789]


[a-d5-8]: equivale a [abcd5678]





Es importante notar que si se quiere buscar un guión debe colocarse al principio o al final de la clase. Es decir, inmediatamente después del corchete izquierdo o inmediatamente antes del corchete derecho; o, en su defecto, escaparse. Si no se hace de esta forma, el motor de expresiones regulares intentará crear un rango y la expresión no funcionará como debe (o dará un error). Si queremos, por ejemplo, crear una clase que coincida con los caracteres a, 4 y -, debemos escribirla así:





[a4-]


[-a4]


[a\-4]




 


Rango negado



Así como podemos listar los caracteres posibles en cierta posición de la cadena, también podemos listar caracteres que no deben aparecer. Para lograrlo debemos negar la clase, colocando un quilate inmediatamente después del corchete izquierdo:





[^abc]: coincide con cualquier caracter distinto a a, b y c

---

## RegEx 39: Módulo re
- **URL:** https://fun.codelearn.es/theory#course_88_regex_39_m_dulo_re
- **Guardado:** 2026-12-17 12:36:16 UTC

Extraños jeroglíficos > RegEx a Python > RegEx 38: Clases predefinidas




Clases predefinidas



Existen algunas clases que se usan frecuentemente y por eso existen formas abreviadas para ellas.




En Python, así como en otros lenguajes, se soportan las clases predefinidas de Perl y de POSIX (equipos Unix y Linux). Algunos ejemplos de expresiones regulares son:





\d (en POSIX [[:digit:]]): equivale a [0-9]


\s (en POSIX [[:space:]]): caracteres de espacio en blanco (espacio, tabulador, nueva línea, etc)


\w (en POSIX [[:word:]]): letras minúsculas, mayúsculas, números y guión bajo (_)





Además existe una clase de caracteres que coincide con cualquier otro caracter. Ya sea letra, número, o un caracter especial. Esta clase es el punto:





. : coincide con cualquier caracter.





 



Cuantificadores



Son conjuntos de caracteres que multiplican el patrón que les precede.




Mientras que con las clases de caracteres podemos buscar un dígito, o una letra, con los cuantificadores podemos, por ejemplo, buscar cero o más letras, al menos 7 dígitos, o entre tres y cinco letras mayúsculas. Los cuantificadores son:





?: coincide con cero o una ocurrencia del patrón. Dicho de otra forma, hace que el patrón sea opcional


+: coincide con una o más ocurrencias del patrón


*: coincide con cero o más ocurrencias del patrón.


{x}: coincide con exactamente x ocurrencias del patrón


{x, y}: coincide con al menos x y no más de y ocurrencias. Si se omite x, el mínimo es cero, y si se omite y, no hay máximo. Esto permite especificar a los otros como casos particulares: ? es {0,1}, + es {1,} y * es {,} o {0,}.





Ejemplos:





.* : cualquier cadena, de cualquier largo (incluyendo una cadena vacía)


[a-z]{3,6}: entre 3 y 6 letras abecedarias minúsculas


\d{4,}: al menos 4 dígitos


.*hola!?: una cadena cualquiera, seguida de hola, y terminando con un ! opcional





 



Otros metacaracteres



Existen otros metacaracteres en el lenguaje de las expresiones regulares:





?: Además de servir como cuantificador, puede modificar el comportamiento de otro. De forma predeterminada, un cuantificador coincide con la mayor cadena posible. Cuando se le coloca un ?, se indica que se debe coincidir con la menor cadena posible. Esto es: dada la cadena bbbbb, b+ coincide con la cadena entera, mientras que b+? coincide solamente con b. Es decir, la menor cadena que cumple el patrón.


(): agrupan patrones. Sirven para que un pedazo de la cadena que coincida con el patrón sea capturado; o para delimitar el alcance de un cuantificador. Ejemplo: ab+ coincide con ab, abb, abbbbb, …, mientras que (ab)+ coincide con ab, abab, abab…


| : permite definir opciones para el patrón: perro|gato coincide con perro y con gato.

---

## RegEx 40: Métodos básicos (II)
- **URL:** https://fun.codelearn.es/theory#course_88_regex_40_m_todos_b_sicos_ii
- **Guardado:** 2026-12-17 12:36:16 UTC

Extraños jeroglíficos > RegEx a Python > RegEx 39: Módulo re
            
            
              
                
  
  
  
  
  
    
  Módulo re
Para utilizar Expresiones Regulares, Python provee el módulo re.
Importando este módulo podemos crear objetos de tipo pattern y generar objetos tipo matcher, que son los que contienen la información de la coincidencia del patrón en la cadena.
 
Métodos básicos (I)
re.search: busca un patrón en otra cadena.
Ejemplo:
import re

text = "In this string there is a magic word"
re.search('magic', text)
Como vemos, al realizar la búsqueda lo que nos encontramos es un objeto de tipo Match (encontrado), en lugar de un simple True o False.
<_sre.SRE_Match object at 0x10dc23cc8>
En cambio, si no se encontrara la palabra, no se devolvería nada (None):
import re

text = "In this string there is a magic word"
re.search('hello', text)
None
Por lo tanto, podemos utilizar la misma funcionalidad junto a un condicional sin ningún problema:
import re

text = "In this text there is a magic word"
word = "magic"

found = re.search(word,  text)

if found:
    print("Word has been found:", word)
else:
    print("Word has not been found:", word)
Sin embargo, volviendo al objeto devuelto de tipo Match, este nos ofrece algunas opciones interesantes.
Ejemplo:
# Posició on comença la conincidència
print(found.start())
# Posició on acaba la coincidència
print(found.end())
# Tupla amb posicions on comença i on acaba la coincidència
print(found.span())
# Cadena sobre la que s'ha realitzat la cerca
print(found.string)

Como vemos, en este objeto se esconde mucha más información de la que parece a primera vista. Después seguiremos hablando.

---

## RegEx 41: Patrones con varios valores
- **URL:** https://fun.codelearn.es/theory#course_88_regex_41_patrones_con_varios_valores
- **Guardado:** 2026-12-17 12:36:16 UTC

Extraños jeroglíficos > RegEx a Python > RegEx 40: Métodos básicos (II)
            
            
              
                
  
  
  
  
  
    
  Métodos básicos (II)
 
re.match: busca un patrón al principio de otra cadena.
Ejemplo:
import re

text = "Hello world"
re.match('Hello', text)
Resultado:
<_sre.SRE_Match object; span=(0, 4), match='Hola'>
 
 
re.split: divide una cadena a partir de un patrón.
Ejemplo:
import re

text = "Let's divide this string"
re.split(' ', text)
Resultado:
["Let's", 'divide', 'ths', 'string']
 
 
re.sub: sustituye todas las coincidencias en una cadena.
Ejemplo:
import re

text = "Hello friend"
re.sub('friend', 'enemy', text)
Resultado:
'Hello enemy'
 
 
re.findall: busca todas las coincidencias en una cadena.
Ejemplo:
import re

text = "hello bye hello hello"
re.findall('hello', text)
Resultado:
['hello', 'hello', 'hello']
Aquí se nos devuelve una lista, pero podríamos aplicar la función len() para saber el número de coincidencias:
Ejemplo:
len(re.findall('hello', text))
Resultado:
3

---

## RegEx 42: Clases de caracteres
- **URL:** https://fun.codelearn.es/theory#course_88_regex_42_clases_de_caracteres
- **Guardado:** 2026-12-17 12:36:16 UTC

Extraños jeroglíficos > RegEx a Python > RegEx 41: Patrones con varios valores




Patrones con varios valores



Como ya sabemos, si queremos comprobar varias posibilidades, podemos utilizar una pipe (|) a modo de OR.




Generalmente pondremos el listado de alternativas entre paréntesis ():




Ejemplo:



import re





text = "hola adios hello bye"

re.findall('hola|hello', text)




Resultado:



['hola', 'hello']



 



Patrones con sintaxis repetida



Otra posibilidad que se nos ofrece es la de buscar patrones más complicados (por ejemplo, con letras repetidas). Como podemos o no saber de antemano el número de repeticiones hay varias formas de definirlos.




Pero antes de continuar, y para aligerar todo el proceso, vamos a crear una función capaz de ejecutar varios patrones en una lista sobre un texto.




Ejemplo:



import re





def search(patterns, text):

    for pattern in patterns:

        print( re.findall(pattern, text) )





patterns = ['hllo', 'hello', 'heello']

text = "hllo hello heello heeeello heeeello"

search(patterns, text)




Resultado:



['hllo']
['hello']
['heello']



 



El metacarácter *



Lo utilizaremos para definir zero o más repeticiones de la letra a la izquierda del metacarácter.




Ejemplo:



import re





def search(patterns, text):

    for pattern in patterns:

        print( re.findall(pattern, text) )





text = "hllo hello heello heeeello heeeello"

patterns = ['he','he*','he*llo','hu*llo']

search(patterns, text)




Resultado:



['he', 'he', 'he', 'he']
['h', 'he', 'hee', 'heeee', 'heeee']
['hllo', 'hello', 'heello', 'heeeello', 'heeeello']
['hllo']



 



El metacarácter +



Lo utilizaremos para definir una o más repeticiones de la letra a la izquierda del metacarácter:




Ejemplo:



import re





def search(patterns, text):

    for pattern in patterns:

        print( re.findall(pattern, text) )





text = "hllo hello heello heeeello heeeello"

patterns = ['he*', 'he+']

search(patterns, text)




Resultado:



['h', 'he', 'hee', 'heeee', 'heeee']
['he', 'hee', 'heeee', 'heeee']



 



El metacarácter ?



Lo utilizaremos para definir una o ninguna repetición de la letra a la izquierda del metacarácter:




Ejemplo:



import re





def search(patterns, text):

    for pattern in patterns:

        print( re.findall(pattern, text) )





text = "hllo hello heello heeeello heeeello"

patterns = ['he*', 'he+', 'he?', 'he?llo']

search(patterns, text)




Resultado:



['h', 'he', 'hee', 'heeee', 'heeee']
['he', 'hee', 'heeee', 'heeee']
['h', 'he', 'he', 'he', 'he']
['hllo', 'hello']



 



Con número de repeticiones explícito {n}



Lo utilizaremos para definir 'n' repeticiones exactas de la letra a la izquierda del cuantificador.




Ejemplo:



import re





def search(patterns, text):

    for pattern in patterns:

        print( re.findall(pattern, text) )





text = "hllo hello heello heeeello heeeello"

patterns = ['he{0}llo', 'he{1}llo', 'he{2}llo']

search(patterns, text)




Resultado:



['hllo']
['hello']
['heello']



 



Con número de repeticiones en un rango {n, m}



Lo utilizaremos para definir un número de repeticiones variable entre 'n' y 'm' de la letra a la izquierda del cuantificador.




Ejemplo:



import re





def search(patterns, text):

    for pattern in patterns:

        print( re.findall(pattern, text) )





text = "hllo hello heello heeeello heeeello"

patterns = ['he{0,1}llo', 'he{1,2}llo', 'he{2,9}llo']

search(patterns, text)




 Resultado:



['hllo', 'hello']
['hello', 'heello']
['heello', 'heeeello', 'heeeello']

---


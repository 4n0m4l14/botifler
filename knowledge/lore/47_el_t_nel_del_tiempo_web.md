# Lore de la aventura: El Túnel del Tiempo (Web) (id=47)

## AppInventor Teoría 1: Interfaz
- **URL:** https://fun.codelearn.es/theory#course_47_appinventor_teor_a_1_interfaz
- **Guardado:** 2026-12-17 12:36:35 UTC

Deep Web > ¿Y nuestros amigos? > DOM (I)
            
            
              
                
  
  
  
  
  
    
  Document Object Model (DOM) (I)
La creación del Document Object Model (DOM) es una de las innovaciones que más han influido en el desarrollo de las páginas web dinámicas y de las aplicaciones web más complejas.
DOM permite a los programadores web acceder y manipular las páginas HTML como si fueran documentos.
Árbol de nodos
Una de las tareas más habituales en la programación de aplicaciones con JavaScript consiste en la manipulación de páginas web. De esta forma, es habitual obtener el valor almacenado por algún elemento, crear un nuevo elemento y añadirlo a la web de forma dinámica, aplicar una animación a un elemento, etc. Todas estas tareas son sencillas de realizar gracias a DOM.
Para poder hacer esto, DOM transforma los documentos HTML en un conjunto de elementos llamados NODOS que están interconectados y que representan los contenidos de las páginas web y las relaciones entre ellos. Por su aspecto, la unión de todos los nodos se llama "árbol de nodos".
Por ejemplo, la siguiente página web:
<HTML>
    <HEAD>
        <META http-equiv="Content-type" content="text/html; charset=iso-8859-1" />
        <TITLE>Simple Page</TITLE>
    </HEAD>
    <BODY>
        <P>This page is <STRONG>very simple</STRONG></P>
    </BODY>
</HTML>
Se transforma en el siguiente árbol de nodos:

---

## AppInventor Teoría 2: Elementos
- **URL:** https://fun.codelearn.es/theory#course_47_appinventor_teor_a_2_elementos
- **Guardado:** 2026-12-17 12:36:35 UTC

El Túnel del Tiempo > App Inventor Chapter 1 > AppInventor Teoría 1: Interfaz
            
            
              
                
  
  
  
  
  
    
  Interfície
¿Qué es AppInventor?
App Inventor (https://appinventor.mit.edu/) parte de la idea conjunta del Instituto tecnológico de Massachusetts (MIT) y de un equipo de Google Education. Se trata de una herramienta web de desarrollo para iniciarse en el mundo de la programación. Con esta podrás hacer aplicaciones para dispositivos móviles con sistema Android.
AppInventor es un lenguaje de programación basado en bloques orientados a objetos y basado en eventos.
Entorno de trabajo
En la pantalla de AppInventor es muy fácil distinguir varias áreas de trabajo:


Palette: En la paleta encontramos todos los componentes que podemos utilizar dentro de nuestra aplicación Android.
Barra de navegació: En la barra de navegación tenemos cuatro desplegables.

“Projects” es el primero y es desde aquí que podremos crear, guardar, exportar e importar proyectos de AppInventor. Las importaciones y exportaciones que hacemos desde nuestro ordenador serán en formato ".aia", un formato pensado para compartir tu proyecto sin tener que pasar por el proceso de creación de una ".apk" (que es más pesada).
“Connect” es el segundo desplegable y nos sirve para hacer pruebas de nuestra aplicación en otros dispositivos de una forma rápida y sencilla sin pasar por la creación e instalación de una ".apk". Hay tres maneras diferentes de hacer pruebas con nuestras aplicaciones.

Instalándonos la app de Google Play llamada ai2companion en nuestro dispositivo y poniendo el código que nos mostrará nuestro ordenador cuando elegimos la opción "Connect> AICompanion".
Descargándonos el emulador "ai2" y, una vez el emulador esté en marcha, cuando ponemos "Connect> Emulator" nos aparecerá una ventana con el contenido virtual de un dispositivo Android.
Mediante un cable USB con otro dispositivo que tenga la app "AI2Companion".




La ventana "Viewer" es la ventana donde colocaremos los elementos que vamos añadiendo a nuestra aplicación y podremos ver su aspecto después de modificar sus propiedades. Para añadir un elemento a nuestra aplicación lo haremos arrastrando el elemento desde la "Palette" hasta la ventana "Viewer".
La ventana de "Components" nos muestra todos los elementos que estamos utilizando para nuestra aplicación listados jerárquicamente. Si nos hemos equivocado y queremos que un elemento sea descendiente de otro, también podemos moverlo desde esta ventana "Components".
A la derecha de la barra de navegación nos salen unos desplegables referentes al usuario. Aquí podrás cambiar el idioma, reportar errores que encuentres, cambiar de usuario, etc.
Finalmente nos queda por explicar la ventana de "Properties" que nos muestra las propiedades del elemento que tengamos seleccionado. Para asegurarnos comprobaremos que en la ventana de "Components" tenemos seleccionado el elemento del cual queremos modificar sus propiedades.

---

## AppInventor Teoría 3: Elemento Label
- **URL:** https://fun.codelearn.es/theory#course_47_appinventor_teor_a_3_elemento_label
- **Guardado:** 2026-12-17 12:36:35 UTC

El Túnel del Tiempo > App Inventor Chapter 1 > AppInventor Teoría 2: Elementos




Elementos


Definición de elemento



Los elementos son la estructura básica de AppInventor que utilizaremos para construir nuestra aplicación.




Podemos encontrarlos en la "Palette" (1) de la interfaz de AppInventor. Para poder utilizarlos debemos elegir el elemento que nos convenga y arrastrarlo (2) desde la ventana "Palette" hasta la ventana "Viewer" (3). Cada elemento tiene una serie de propiedades básicas. Podemos acceder a estas propiedades pulsando sobre el elemento en la ventana "Components" (4) y veremos que el contenido de la ventana "Properties" (5) nos muestra las propiedades que podemos modificar del elemento.







Los elementos se organizan de forma jerárquica en nuestra aplicación, pero a veces es difícil de verlos en la ventana "Viewer" (3). En cambio en la ventana "Components" (4) podemos observar qué elementos son elementos contenidos dentro de otros.




Hay objetos que entran en acción cuando el usuario realiza una acción determinada, por tanto no son siempre visibles. Estos objetos se pueden ver en la parte inferior de la ventana "Viewer", en la sección de "Non-visible componentes" (6).

---

## AppInventor Teoría 4: Elemento Button
- **URL:** https://fun.codelearn.es/theory#course_47_appinventor_teor_a_4_elemento_button
- **Guardado:** 2026-12-17 12:36:35 UTC

El Túnel del Tiempo > App Inventor Chapter 1 > AppInventor Teoría 3: Elemento Label




Elemento Label



El label es un componente para mostrar texto. Podemos especificar el texto que habrá dentro con la propiedad "texto".





Propiedades




BackgroundColor: Te permite cambiar el color de fondo del "label".


FontBold: Te permite poner en negrita el texto dentro del "label".


FontItalic: Te permite poner en cursiva el texto dentro del "label".


FontSize: Te permite establecer un tamaño al texto dentro del "label".


FontTypeface: Te permite cambiar el estilo del texto dentro del "label".


Height: Te permite establecer una altura para el "label".


Width: Te permite establecer una anchura para el "label".


Text: Texto que el "label" mostrará en su interior.


TextAlignment: Te permite alinear el texto a la derecha, izquierda o en el centro.


TextColor: Te permite cambiar el color del texto del "label".


Visible: Te permite ocultar/mostrar el "label".

---

## AppInventor Teoría 5: Elemento Notifier
- **URL:** https://fun.codelearn.es/theory#course_47_appinventor_teor_a_5_elemento_notifier
- **Guardado:** 2026-12-17 12:36:35 UTC

El Túnel del Tiempo > App Inventor Chapter 1 > AppInventor Teoría 4: Elemento Button




Elemento Button



El botón es un componente que detecta clics. Al hacer clic en el botón podremos accionar diferentes funciones o programas. Se puede cambiar su apariencia y también se puede habilitar y deshabilitar.





Propiedades




BackgroundColor: Te permite cambiar el color de fondo del botón.


Enabled: Te permite activar o desactivar el botón dependiendo de si el "checkbox" está o no marcado.


FontBold: Te permite poner en negrita el texto dentro del botón.


FontItalic: Te permite poner en cursiva el texto dentro del botón.


FontSize: Te permite cambiar el tamaño de fuente dentro del botón.


FontTypeface: Te permite cambiar el estilo del texto dentro del botón.


Height: Te permite establecer una altura en el botón.


Image: Te permite seleccionar una imagen subida al "media" de AppInventor y ponerla como fondo del botón.


Shape: Te permite definir la forma geométrica que debe tener el botón, como por ejemplo con esquinas redondeadas, rectangulares u ovaladas.


ShowFeedBack: Activa una animación cuando haces clic en el botón, para que el usuario se de cuenta que lo ha hecho clic.


Text: Texto que el botón mostrará en su interior.


TextAlignment: Te permite alinear el texto a la derecha, izquierda o en el centro.


TextColor: Te permite cambiar el color del texto del botón.


Visible: Te permite ocultar / mostrar el botón.


Width: Te permite establecer una anchura en el botón.




Eventos




Click(): Indica que el usuario ha pulsado y dejado el botón.


GotFocus(): Indica que el usuario tiene el cursor sobre el botón y puede ser pulsado.


LongClick(): Mientras el usuario mantiene presionado el botón.


LostFocus(): Indica que el usuario ha sacado el cursor de sobre el botón y ya no puede ser pulsado.


TouchDown(): Indica que el usuario ha pulsado el botón (No es necesario que lo haya dejado).


TouchUp(): Indica que el usuario ha soltado el botón.

---

## AppInventor Teoría 6: Elemento Slider
- **URL:** https://fun.codelearn.es/theory#course_47_appinventor_teor_a_6_elemento_slider
- **Guardado:** 2026-12-17 12:36:36 UTC

El Túnel del Tiempo > App Inventor Chapter 1 > AppInventor Teoría 5: Elemento Notifier
            
            
              
                
  
  
  
  
  
    
  Elemento Notifier
La notificación muestra mensajes de alerta.

Propiedades

BackgroundColor: Te permite cambiar el color de fondo de la alerta.
NotifierLength (Solo en el apartado de Bloques): Especifica la duración, cuánto tiempo, quieres que se muestre la notificación.
TextColor: Te permite cambiar el color del texto de la alerta.

Eventos (Bloques)

AfterChoosing( texto escogido ): Evento que se ejecuta después de que el usuario elija una opción tras una alerta de tipo ShowChooseDialog ().
AfterTextInput ( text resposta ): Evento que se ejecuta después de que el usuario responda una alerta de tipo ShowTextDialog ().

Métodos (Blocks)

DismissProgressDialog(): Desactiva el cuadro de texto de diálogo que se ha mostrado anteriormente.
LogError( texto mensaje ): Escribe un mensaje de error en el sistema de registros de errores de Android.
LogInfo( texto mensaje ): Escribe un mensaje de información en el sistema de registros de errores de Android.
LogWarning( texto mensaje ): Escribe un mensaje de alerta en el sistema de registros de errores de Android.
ShowAlert( text noticia ): Muestra un cuadro de texto de diálogo al usuario.
ShowChooseDialog (texto mensaje, texto título, texto botón1Texto, texto botón2Text, booleano cancelable): Muestra un cuadro de texto de diálogo con dos botones. Si el booleano cancelable es true, aparece un botón para cancelar.
ShowMessageDialog (texto mensaje, texto título, texto botón1Texto): Muestra un cuadro de texto de diálogo con un solo botón que esconde el cuadro de texto.
ShowProgressDialog (texto mensaje, texto títuol): Nos muestra un cuadro de texto de diálogo con el mensaje y título opcionales. Este cuadro de texto no puede ser cancelado por el usuario, pero si que puede ser cancelado por AppInventor con el bloque DismissProgressDialog ().
ShowTextDialog (texto mensaje, texto título, booleano cancelable): Nos muestra un cuadro de texto de diálogo el que el usuario puede escribir dentro. Este cuadro de texto puede ser cancelado por el usuario.

---

## AppInventor Teoría 7: Elemento TextBox
- **URL:** https://fun.codelearn.es/theory#course_47_appinventor_teor_a_7_elemento_textbox
- **Guardado:** 2026-12-17 12:36:36 UTC

El Túnel del Tiempo > App Inventor Chapter 1 > AppInventor Teoría 6: Elemento Slider




Elemento Slider



El Slider es una barra progresiva que incorpora un botón que se puede arrastrar. Al mover este botón, Appinventor detecta la posición en que se deja y toma un valor diferente. El rango de valores del Slider va desde un mínimo (a la izquierda del todo), hasta un máximo (a la derecha del todo). Estos valores mínimos y máximos les impone el programador.






Propiedades




ColorLeft: Te permite cambiar el color del lado izquierdo del botón del Slider.


ColorRight: Te permite cambiar el color del lado derecho del botón del Slider.


MaxValue: Establece el valor máximo del rango del Slider.


MinValue: Establece el valor mínimo del rango del Slider.


ThumbPosition: Modifica la posición del botón del Slider. Debe estar en medio del MinValue y el MaxValue.


ThumbEnabled: Permite desactivar el Slider.


Visible: Muestra al usuario el Slider o no, dependiendo de si está activado o no.


Width: Te permite establecer la anchura del Slider.




Eventos




PositionChanged( number thumbPosition ): Indica la posición del botón del Slider cuando ha cambiado.

---

## AppInventor Teoría 8: Elemento Clock
- **URL:** https://fun.codelearn.es/theory#course_47_appinventor_teor_a_8_elemento_clock
- **Guardado:** 2026-12-17 12:36:36 UTC

El Túnel del Tiempo > App Inventor Chapter 1 > AppInventor Teoría 7: Elemento TextBox
            
            
              
                
  
  
  
  
  
    
  Elemento TextBox
El TextBox es un rectángulo de texto donde el usuario inserta texto dentro.

Propiedades

BackgroundColor: Permite cambiar el color de fondo del TextBox.
Enabled: Permite activar o desactivar el TextBox, dependiendo de si el "checkbox" está o no marcado.
FontBold: Permite poner en negrita el texto dentro del TextBox.
FontItalic: Permite poner en cursiva el texto dentro del TextBox.
FontSize: Permite establecer un tamaño para el texto dentro del TextBox.
FontTypeface: Permite cambiar el estilo del texto dentro del TextBox.
Height: Permite establecer una altura para el TextBox.
Hint: Texto que aparece previamente al TextBox para dar una pista de lo que hay que ir dentro. Este texto desaparece cuando el usuario rellena el TextBoxt con contenido. Volverá a aparecer si se borra el texto del TextBox.
MultiLine: Si se encuentra seleccionado, el TextBox admitirá varias líneas de texto.
NumbersOnly: Si se encuentra activado, el TextBox sólo aceptará números y no dejará poner ningún texto.
Text: Es el texto que aparece dentro del TextBox, el cual puede ser modificado por el programador en el modo diseñador o en el modo editor de bloques.
TextAlignment: Permite alinear el texto a la derecha, izquierda o en el centro.
TextColor: Permite cambiar el color del texto del TextBox.
Visible: Permite ocultar / mostrar el TextBox.
Width: Permite establecer un ancho para el TextBox.

Eventos

GotFocus(): Indica que el usuario ha seleccionado el TextBox clicando en él.
GotFocus(): Indica que el usuario ha deseleccionado el TextBox, haciendo clic fuera de él.

---

## AppInventor Teoría 9: Utilizando pantallas múltiples en una APP
- **URL:** https://fun.codelearn.es/theory#course_47_appinventor_teor_a_9_utilizando_pantallas_m_ltiples_en_una_a
- **Guardado:** 2026-12-17 12:36:36 UTC

El Túnel del Tiempo > App Inventor Chapter 1 > AppInventor Teoría 8: Elemento Clock




Elemento Clock



El reloj es un elemento no visible que nos proporciona el concepto de "tiempo", usando el reloj interno del dispositivo. Podemos usar un temporizador para intervalos de tiempo establecidos, realizar cálculos de tiempo, manipulaciones y conversiones.






Propiedades




TimerAlwaysFires: Si la propiedad está activada, el reloj se accionará inclusive si nuestra aplicación no se muestra por pantalla.


TimerEnabled: Si la propiedad está activada, acciona el reloj.


TimerInterval: Intervalo en que se ejecutará el evento (en milisegundos).




Eventos




Timer(): Se ha desactivado el timer.




Métodos




InstantInTime AddDays( InstantInTime instant, number days ): Devuelve un instante en el tiempo algunos días después del argumento.


InstantInTime AddDuration( InstantInTime instant, Durations duration ): Devuelve un instante en el tiempo después del tiempo especificado en el argumento. El tiempo que añadimos el podemos obtener del Reloj con el método Duration ().


InstantInTime AddHours( InstantInTime instant, number hours ): Devuelve un instante en el tiempo algunas horas después del argumento.


InstantInTime AddMinutes( InstantInTime instant, number minutes ): Devuelve un instante en el tiempo algunos minutos después del argumento.


InstantInTime AddMonths( InstantInTime instant, number months ): Devuelve un instante en el tiempo algunos meses después del argumento.


InstantInTime AddSeconds( InstantInTime instant, number seconds ): Devuelve un instante en el tiempo algunos segundos después del argumento.


InstantInTime AddWeeks( InstantInTime instant, number weeks ): Devuelve un instante en el tiempo algunas semanas después del argumento.


InstantInTime AddYears( InstantInTime instant, number years ): Devuelve un instante en el tiempo algunos años después del argumento.


number DurationToSeconds( Duration duration ): Hace la conversión de una duración en segundos.


number DurationToMinutes( Duration duration ): Hace la conversión de una duración en minutos.


number DurationToHours( Duration duration ): Hace la conversión de una duración en horas.


number DurationToDays( Duration duration ): Hace la conversión de una duración en días.


number DurationToWeeks( Duration duration ): Hace la conversión de una duración en semanas.


text FormatDate( InstantInTime instant, text pattern ): Devuelve un texto que representa la fecha con el patrón especificado en el argumento.


text FormatDateTime( InstantInTime instant, text pattern ): Devuelve un texto que representa la fecha y la hora del instante, especificando un patrón.


text FormatTime( InstantInTime instant ): Devuelve un texto representando la hora de un instante.


number GetMillis( InstantInTime instant ): Devuelve el instante de tiempo medido en milisegundos.


number Hour( InstantInTime instant ): Devuelve la hora del día (de 0 hasta 23) del instante.


InstantInTime MakeInstant( text form ): Devuelve en forma de instante un texto con formato MM/DD/YY hh: mm: ss o MM/DD/YY hh: mm. Un ejemplo de texto sería "06/22/2018 12:18".


InstantInTime MakeInstantFromMillis( number millis ): Devuelve en forma de instante un número representado en milisegundos.


number Minute( InstantInTime instant ): Devuelve los minutos de la hora (desde 0 hasta 59) del instante.


number Month( InstantInTime instant ): Devuelve el número de mes (del 1 al 12) del instante.


text MonthName( InstantInTime instant ): Devuelve el nombre del mes del instante.


InstantInTime Now( ): Devuelve un instante de la hora actual del reloj del dispositivo.


number Second( InstantInTime instant ): Devuelve los segundos del minuto (de 0 a 59) del instante.


number SystemTime(  ): Devuelve la hora del sistema del dispositivo.


number Weekday( InstantInTime instant ): Devuelve el día de la semana (representado como un número del 1 al 7) del instante.


text WeekdayName( InstantInTime instant ): Devuelve el día de la semana (en forma de texto) del instante.


number Year( InstantInTime instant ): Devuelve el año del instante.

---

## AppInventor Teoría 10: Funciones (Proceduras)
- **URL:** https://fun.codelearn.es/theory#course_47_appinventor_teor_a_10_funciones_proceduras
- **Guardado:** 2026-12-17 12:36:36 UTC

El Túnel del Tiempo > App Inventor Chapter 1 > AppInventor Teoría 9: Utilizando pantallas múltiples en una APP
            
            
              
                
  
  
  
  
  
    
  Utilizando pantallas múltiples en una APP
App Inventor, por defecto, se abre con una pantalla predeterminada: Screen1. Sin embargo, tenemos la opción de abrir pantallas adicionales, si nos hace falta.
Podemos tener tantas pantallas como queramos pero cuando cerramos una de las pantallas que hemos creado, volveremos a la pantalla de inicio.
Las pantallas pueden compartir información entre ellas, pasando y devolviendo valores cuando se abren y se cierran.
La creación de una aplicación con varias pantallas es muy similar a crear diferentes aplicaciones con los componentes separados entre ellos. Es decir, si ponemos un botón en la primera pantalla, no podremos acceder a este botón desde otra pantalla.
Para cambiar de pantalla debemos usar el bloque

y en caso de querer enviar información a la nueva pantalla, podemos usar el siguiente bloque

donde screenName debe ser un texto con el nombre de la pantalla que queremos abrir, y startValue es el valor que queremos enviar a la nueva pantalla.

---

## AppInventor Teoría 11: Trabajamos con texto
- **URL:** https://fun.codelearn.es/theory#course_47_appinventor_teor_a_11_trabajamos_con_texto
- **Guardado:** 2026-12-17 12:36:36 UTC

El Túnel del Tiempo > App Inventor Chapter 1 > AppInventor Teoría 10: Funciones (Proceduras)
            
            
              
                
  
  
  
  
  
    
  Funciones (Procedures)
Procedure do

Este bloque recoge una secuencia de bloques agrupándolos bajo un nombre, el nombre de la función.
Podremos acceder a esta secuencia de bloques siempre que llamamos la función. Podemos especificar los argumentos que nuestra función necesita con el engranaje azul que aparece en la parte superior izquierda del bloque. Si necesitamos más de un argumento debemos repetir este proceso.
Cuando creamos una función, AppInventor automáticamente reserva el nombre de la función que hemos creado sólo para esta secuencia. Así pues no podemos repetir el nombre de esta función. Este nombre se puede cambiar en cualquier momento, mientras estemos en modo desarrollador.
Cuando creamos una función, AppInventor automáticamente crea un bloque con la llamada de esta función. Utilizaremos este bloque para invocar la función:
Procedure result

Este bloque hace la misma función que el bloque de "Procedure do" pero esta llamada a la función genera un resultado que podremos utilizar después en nuestro programa principal o dentro de una definición de otra función.
Para llamar este bloque resultante lo haremos con este otro bloque. Este es necesario que lo juntemos a algun otro bloque donde se pueda almacenar o usar este valor.

---

## AppInventor Teoría 12: Trabajamos con listas
- **URL:** https://fun.codelearn.es/theory#course_47_appinventor_teor_a_12_trabajamos_con_listas
- **Guardado:** 2026-12-17 12:36:36 UTC

El Túnel del Tiempo > App Inventor Chapter 1 > AppInventor Teoría 12: Trabajamos con listas




Trabajamos con listas


Lists






Crea una lista vacía sin ningún elemento.







Crea una lista con los bloques que recibe. Si no ponemos ningún bloque en el anexo, crea una lista vacía, que se podrá llenar más adelante.







El primer anexo será una lista que ya se encontrará creada y el segundo anexo será un elemento que se quiera añadir al final de la lista.







Devuelve True si el elemento del primer anexo se encuentra dentro de la lista del segundo anexo. En caso contrario devuelve False.







Devuelve un entero con el número de elementos que hay en la lista anexada.







Devuelve True si la lista que anexamos no tiene ningún elemento. En caso de tener algún elemento devolverá False.







Devuelve un elemento de la lista que se anexa de forma aleatoria.







Devuelve la posición del elemento del primer anexo en la lista del segundo anexo. Si el elemento no está dentro de la lista devolverá 0.







Devuelve el elemento de la lista del primer anexo en la posición del segundo anexo.







Insertar el elemento que ponemos al último anexo, en la lista del primer anexo, en la posición indicada por el segundo anexo.







Reemplaza el elemento de la lista del primer anexo, situado en la posición indicada por el segundo anexo, por el elemento del último anexo.




 




Elimina el elemento de la lista del primer anexo, situado en la posición indicada por el segundo anexo.







Agregar los elementos de la segunda lista anexada, en la lista del primer anexo.







Devuelve una copia de la lista anexada.







Devuelve True si el objeto que anexamos es una lista. En caso contrario devuelve False.







Devuelve los valores de la lista anexada separados por comas.




Ejemplo: (ab c d) -> ("a", "b", "c", "d")







Devuelve una lista con los valores separados por comas del texto que se lo pasamos.




Ejemplo: ( "a", "b", "c", "d") -> (ab c d)

---

## AppInventor Teoría 13: Trabajamos con Archivos
- **URL:** https://fun.codelearn.es/theory#course_47_appinventor_teor_a_13_trabajamos_con_archivos
- **Guardado:** 2026-12-17 12:36:36 UTC

El Túnel del Tiempo > App Inventor Chapter 1 > AppInventor Teoría 12: Trabajamos con listas
            
            
              
                
  
  
  
  
  
    
  Trabajamos con listas
Lists

Crea una lista vacía sin ningún elemento.

Crea una lista con los bloques que recibe. Si no ponemos ningún bloque en el anexo, crea una lista vacía, que se podrá llenar más adelante.

El primer anexo será una lista que ya se encontrará creada y el segundo anexo será un elemento que se quiera añadir al final de la lista.

Devuelve True si el elemento del primer anexo se encuentra dentro de la lista del segundo anexo. En caso contrario devuelve False.

Devuelve un entero con el número de elementos que hay en la lista anexada.

Devuelve True si la lista que anexamos no tiene ningún elemento. En caso de tener algún elemento devolverá False.

Devuelve un elemento de la lista que se anexa de forma aleatoria.

Devuelve la posición del elemento del primer anexo en la lista del segundo anexo. Si el elemento no está dentro de la lista devolverá 0.

Devuelve el elemento de la lista del primer anexo en la posición del segundo anexo.

Insertar el elemento que ponemos al último anexo, en la lista del primer anexo, en la posición indicada por el segundo anexo.

Reemplaza el elemento de la lista del primer anexo, situado en la posición indicada por el segundo anexo, por el elemento del último anexo.
 
Elimina el elemento de la lista del primer anexo, situado en la posición indicada por el segundo anexo.

Agregar los elementos de la segunda lista anexada, en la lista del primer anexo.

Devuelve una copia de la lista anexada.

Devuelve True si el objeto que anexamos es una lista. En caso contrario devuelve False.

Devuelve los valores de la lista anexada separados por comas.
Ejemplo: (ab c d) -> ("a", "b", "c", "d")

Devuelve una lista con los valores separados por comas del texto que se lo pasamos.
Ejemplo: ( "a", "b", "c", "d") -> (ab c d)

---

## AppInventor Teoría 14: Elemento Image
- **URL:** https://fun.codelearn.es/theory#course_47_appinventor_teor_a_14_elemento_image
- **Guardado:** 2026-12-17 12:36:36 UTC

El Túnel del Tiempo > App Inventor Chapter 1 > AppInventor Teoría 14: Elemento Image




Elemento Image



Componentes para mostrar imágenes. La imagen a mostrar y otros aspectos de la apariencia de la imagen, se pueden especificar en el Diseñador o el Editor de Bloques.






Propiedades




Animation: Este es un método limitado de animación que puede adjuntar un pequeño número de tipos de movimiento a las imágenes. Los movimientos disponibles son ScrollRightSlow, ScrollRight, ScrollRightFast, ScrollLeftSlow, ScrollLeft, ScrollLeftFast y Stop.


Height


Picture


Visible: Especifica si el componente debería ser visible en la pantalla. El valor es true si el componente está viendo y false en caso contrario.


Width




Eventos (Blocks)




Ninguno




Métodos (Blocks)




NInguno

---

## AppInventor Teoría 15: Elemento Spinner
- **URL:** https://fun.codelearn.es/theory#course_47_appinventor_teor_a_15_elemento_spinner
- **Guardado:** 2026-12-17 12:36:36 UTC

El Túnel del Tiempo > App Inventor Chapter 1 > AppInventor Teoría 14: Elemento Image
            
            
              
                
  
  
  
  
  
    
  Elemento Image
Componentes para mostrar imágenes. La imagen a mostrar y otros aspectos de la apariencia de la imagen, se pueden especificar en el Diseñador o el Editor de Bloques.

Propiedades

Animation: Este es un método limitado de animación que puede adjuntar un pequeño número de tipos de movimiento a las imágenes. Los movimientos disponibles son ScrollRightSlow, ScrollRight, ScrollRightFast, ScrollLeftSlow, ScrollLeft, ScrollLeftFast y Stop.
Height
Picture
Visible: Especifica si el componente debería ser visible en la pantalla. El valor es true si el componente está viendo y false en caso contrario.
Width

Eventos (Blocks)

Ninguno

Métodos (Blocks)

NInguno

---

## Appinventor Teoría 16: Elemento TableArrangement
- **URL:** https://fun.codelearn.es/theory#course_47_appinventor_teor_a_16_elemento_tablearrangement
- **Guardado:** 2026-12-17 12:36:36 UTC

El Túnel del Tiempo > App Inventor Chapter 1 > AppInventor Teoría 15: Elemento Spinner




Elemento Spinner



Un componente Spinner que muestra una ventana emergente con una lista de elementos. Estos elementos se pueden establecer en el diseñador o el Editor de Bloques estableciendo la propiedad ElementsFromString en una concatenación de elementos separada por una coma (por ejemplo, opcion1, opcion2, opcion3) o estableciendo la propiedad Elementos a una lista desde el editor de bloques. Los Spinners se crean con el primer elemento ya seleccionado. De modo que seleccionarlo no genera un evento AfterPicking. En consecuencia, es útil hacer que el primer elemento Spinner sea algo como "Select from below ...".






Propiedades




Elements: Devuelve una lista de los elementos de texto a elegir.


ElementsFromString: Establece la lista del Spinner a partir de los elementos pasados en la cadena separada por comas.


Height


Prompt: Texto con el título actual de la ventana Spinner.


Selection: Devuelve el elemento actual seleccionado en el Spinner.


SelectionIndex: El índice del elemento seleccionado actualmente, a partir de 1. Si no hay ningún elemento seleccionado, el valor será 0.


Visible: Especifica si el componente debe ser visible en la pantalla. El valor es cierto si el componente se muestra y false si está escondido.


Width




Eventos (Blocks)




AfterSelecting( text choose ): Evento que se ejecuta después de que el usuario seleccione una opción de la lista desplegable.




Métodos (Blocks)




DisplayDropdown(): Muestra la lista desplegable para la selección, la misma acción que cuando el usuario hace clic en Spinner.

---

## Appinventor Teoría 17: Elemento CheckBox
- **URL:** https://fun.codelearn.es/theory#course_47_appinventor_teor_a_17_elemento_checkbox
- **Guardado:** 2026-12-17 12:36:36 UTC

El Túnel del Tiempo > App Inventor Chapter 1 > Appinventor Teoría 16: Elemento TableArrangement
            
            
              
                
  
  
  
  
  
    
  Elemento TableArrangement
Utilizaremos un componente de ordenación de tabla para mostrar un grupo de componentes de forma tabular.
Este componente es un elemento de formato en el que se colocan los componentes que se deben mostrar en forma de tabla.
En un arreglo de tabla, los componentes se disponen en una parrilla de filas y columnas, con no más de un componente visible en cada celda. Si varios componentes ocupan la misma celda, sólo el último será visible.
Dentro de cada fila, los componentes son verticalmente alineados en el centro.
El ancho de una columna está determinada por el componente más amplio de esta columna. Cuando se calcula el ancho de la columna, la anchura automática se utiliza para los componentes que tienen la propiedad Width establecida a Fill Parent. Sin embargo, cada componente siempre llena el ancho completo de la columna que ocupa.
La altura de una fila está determinada por el componente más alto de esta fila, la propiedad Height del que no está establecida en Fill Parent. Si una fila contiene sólo componentes por los que las propiedades de altura están configuradas a Fill Parent, la altura de la fila se calcula usando las alturas automáticas de los componentes.

Propiedades

Visible: Si es cierto, el componente y sus contenidos son visibles.
Rows (number-of-rows): El número de filas de la tabla.
Columns (number-of-columns): El número de columnas de la tabla.
Height: Altura de la disposición de la tabla (tamaño y).
Width: Anchura de la disposición de la tabla (tamaño x).

---

## Appinventor Teoría 18: Elemento SpeechRecognizer
- **URL:** https://fun.codelearn.es/theory#course_47_appinventor_teor_a_18_elemento_speechrecognizer
- **Guardado:** 2026-12-17 12:36:36 UTC

El Túnel del Tiempo > App Inventor Chapter 1 > Appinventor Teoría 17: Elemento CheckBox




Elemento CheckBox



Los componentes CheckBox (casilla de verificación) pueden detectar selecciones de usuario y pueden cambiar su estado booleano en respuesta.




Un CheckBox genera un evento cuando el usuario lo marca. Hay muchas propiedades que afectan su apariencia que se pueden configurar en el diseñador o el editor de bloques.






Propiedades




BackgroundColor: Color de fondo para el CheckBox.


Checked: Es true si la casilla está marcada, es false en caso contrario.


Enabled: Si se establece, el usuario puede marcar la casilla de verificación para provocar la acción.


Height: Altura del CheckBox (tamaño y).


Width: Anchura del CheckBox (tamaño x).


Text: Texto a mostrar para el CheckBox.


TextColor: Color para el texto del CheckBox.


Visible: Si se establece, el CheckBox es visible.




Eventos (Blocks)




Changed ( ): Evento que se ejecuta cuando el usuario marca o desmarca el checkbox.


GotFocus ( ): Evento que se ejecuta cuando el componente pasa a tener el foco.


LostFocus ( ):Evento que se ejecuta cuando el componente pierde el foco.

---

## Appinventor Teoría 19: Elemento TextToSpeech
- **URL:** https://fun.codelearn.es/theory#course_47_appinventor_teor_a_19_elemento_texttospeech
- **Guardado:** 2026-12-17 12:36:36 UTC

El Túnel del Tiempo > App Inventor Chapter 1 > Appinventor Teoría 18: Elemento SpeechRecognizer




Elemento SpeechRecognizer



Utilizamos un componente de reconocimiento de voz para escuchar el usuario hablar y convertir el sonido en texto mediante la función de reconocimiento de voz de Android.






Propiedades




Result: El último texto generado por el reconocedor.




Eventos (Blocks)




AfterGettingText ( text result ): Evento que se ejecuta después de que el reconocedor haya generado un texto. El argumento es el texto resultante que se ha generado.


BeforeGettingText ( ): Evento que se ejecuta justo antes de que el reconocedor se ponga en marcha.




Métodos (Blocks)




GetText (): Pide al usuario que hable y convierte el discurso a texto. Avisa al evento AfterGettingText cuando el resultado está disponible.

---


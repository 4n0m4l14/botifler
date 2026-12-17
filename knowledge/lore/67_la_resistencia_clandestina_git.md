# Lore de la aventura: La Resistencia Clandestina (Git) (id=67)

## Teoría Git 1: ¿Qué es Git?
- **URL:** https://fun.codelearn.es/theory#course_67_teor_a_git_1_qu_es_git
- **Guardado:** 2026-12-17 12:36:37 UTC

El Túnel del Tiempo > App Inventor Chapter 1 > Appinventor Teoría 19: Elemento TextToSpeech
            
            
              
                
  
  
  
  
  
    
  Elemento TextToSpeech
El componente TestToSpeech lee un texto dado en voz alta. Podemos configurar el tono y la velocidad de pronunciación.
También podemos configurar un idioma proporcionando un código de idioma. Esto cambia la pronunciación de palabras, no la lengua real hablada. Por ejemplo, configurar el idioma a  francés y de habla inglesa sonará como alguien que habla inglés (en) con un acento francés.
También puede especificar un país suministrando un código de país. Esto puede afectar a la pronunciación. Por ejemplo, el inglés británico (GBR) será diferente del inglés de EE.UU. (EE.UU.). No todos los códigos de país afectarán a todos los idiomas.
Las lenguas y países disponibles dependen del dispositivo en particular, y se pueden incluir en las propiedades disponibles de Languages y disponibles.

Propiedades

AvailableCountries: Lista de los códigos de países disponibles en este dispositivo para utilizarlos con TextToSpeech. Consulta la documentación de desarrolladores de Android sobre los idiomas admitidos para encontrar el significado de estas abreviaturas.
AvailableLanguages: Lista de los idiomas disponibles en este dispositivo para utilizarlos con TextToSpeech. Consulte la documentación de desarrolladores de Android sobre los idiomas admitidos para encontrar el significado de estas abreviaturas.
Country: Código de país a utilizar para la generación de voz. Esto puede afectar a la pronunciación. Por ejemplo, el inglés británico (GBR) será diferente del inglés de EE.UU. (EE.UU.). No todos los códigos de país afectarán a todos los idiomas.
Language: Establece el idioma para TextToSpeech. Esto cambia la forma en que se pronuncian las palabras, no el idioma real que se habla. Por ejemplo, configurar el idioma al texto a francés y de habla inglesa sonará como alguien que habla inglés con un acento francés.
Pitch: Establece el Pitch para TextToSpeech. Los valores deben estar entre 0 y 2, donde los valores más bajos bajan el tono de la voz sintetizada y lo aumentan los valores mayores.
Result
SpeechRate: Establece el SpeechRate para TextToSpeech. Los valores deben estar entre 0 y 2, donde los valores más bajos disminuyen la velocidad de lectura y los valores más altos lo aceleran.

Eventos (Blocks)

AfterSpeaking ( boolean result ): Evento que se genera después de leer el mensaje en voz alta.
BeforeSpeaking ( ): Evento que se genera cuando se llama Speak, antes de que se lea el mensaje.

Métodos (Blocks)

Speak ( text message ): Lee en voz alta el texto dado.

---

## Teoría Git 2: Diferencia con otros sistemas de control de versiones
- **URL:** https://fun.codelearn.es/theory#course_67_teor_a_git_2_diferencia_con_otros_sistemas_de_control_de_ver
- **Guardado:** 2026-12-17 12:36:37 UTC

La Resistencia Clandestina > Nace la Resistencia Clandestina > Teoría Git 1: ¿Qué es Git?




¿Qué es Git?



Git es un software de control de versiones diseñado por Linus Torvalds.




Un software de control de versiones es un sistema que registra los cambios realizados en un conjunto de archivos a lo largo del tiempo, por lo que se puede acceder a versiones específicas en cualquier momento.




Nos permitirá:





Llevar un seguimiento de la evolución de nuestro software.


Poder aplicar diferentes versiones para nuestro software.


Colaborar sobre un mismo código con diferentes personas, sin tener que ir copiando el código y pegando lo entre los diferentes ordenadores.





 



Historia de Git



Git apareció como una solución para los desarrolladores del Kernel de Linux en 2005. Se necesitaba una herramienta en la que una gran cantidad de desarrolladores pudieran colaborar con la misma base del código.

Antes de desarrollar Git en 2002, se utilizaban otras herramientas como la llamada BitKeeper que a sus principios era gratuita, pero más adelante dejó de serlo, y la comunidad de programadores decidió crear su propia herramienta: Git.

---

## Teoría Git 3: Integridad
- **URL:** https://fun.codelearn.es/theory#course_67_teor_a_git_3_integridad
- **Guardado:** 2026-12-17 12:36:37 UTC

La Resistencia Clandestina > Nace la Resistencia Clandestina > Teoría Git 2: Diferencia con otros sistemas de control de versiones




¿En qué se diferencia Git de los otros controladores de versiones?




La principal diferencia es la forma en que Git trata la información. La mayoría de los controladores de versiones convencionales almacenan la información como un conjunto de archivos y los cambios efectuados a lo largo del tiempo.







En este esquema podemos observar que en la versión 1 tenemos todos nuestros archivos y a lo largo del tiempo almacena los cambios (en diferentes versiones).

Cada vez que confirmamos un cambio (commit), o guardas el estado de tu proyecto en Git (push), él crea una imagen (una espécie de fotografía del estado) de todos tus archivos en ese momento y guarda una referencia a esta imagen. Para ser más eficiente, si algún archivo no se ha modificado, no lo incluye en la imagen que almacena. Para con ello, crea una referencia al archivo anterior, que es idéntico al almacenado.

En resumen, Git trata sus datos domo una secuencia de imágenes.




 




 







En este esquema podemos observar que en la versión 1 tenemos todos nuestros archivos y a lo largo del tiempo almacena imágenes ISO (A1, A2, B1, C1 ...). Las casillas que se ven en discontinua son referencias a los archivos de versiones anteriores (ya que no han sido modificados).

---

## Teoría Git 4: Los tres estados
- **URL:** https://fun.codelearn.es/theory#course_67_teor_a_git_4_los_tres_estados
- **Guardado:** 2026-12-17 12:36:37 UTC

La Resistencia Clandestina > Nace la Resistencia Clandestina > Teoría Git 3: Integridad




Git tiene integridad



Todas las acciones que se hacen en Git se verifican mediante una suma de comprobaciones antes de ser almacenados, de tal manera que esta acción ya queda registrada con el resultado de esta suma. Esto significa que es imposible cambiar los contenidos de los archivos o directorios sin que Git lo sepa.




El mecanismo que utiliza el Git para generar esta suma de comprobación se conoce como SHA-1. Se trata de una cadena de 40 caracteres hexadecimales, y se calcula en base a los contenidos de los archivos o la estructura de directorios del Git.

Un hash SHA-1 se ve de la siguiente forma:

24b9da6552252987aa493b52f8696cd6d3b00373

Esta funcionalidad forma parte de la filosofía de Git, eso te da la confianza de no perder información con la transmisión de datos o sufrir corrupción de los archivos, pues un cambio generaría un resultado para este hash distinto.




Encontraremos estos Hash bastante a menudo al Git ya que se utilizan con mucha frecuencia. En verdad, Git guarda todas las acciones, no por un nombre, si no que por el hash de sus contenido.

---

## Teoría Git 8: Configuración inicial
- **URL:** https://fun.codelearn.es/theory#course_67_teor_a_git_8_configuraci_n_inicial
- **Guardado:** 2026-12-17 12:36:37 UTC

La Resistencia Clandestina > Nace la Resistencia Clandestina > Teoría Git 4: Los tres estados
            
            
              
                
  
  
  
  
  
    
  Los tres estados
Es importante entender este concepto de los tres estados, ya que si entendemos esto entenderemos mayoritariamente como funciona Git.
Git tiene tres estados principales en el que se pueden encontrar nuestros archivos:

confirmado (committed)

Confirmado significa que los datos están almacenados de forma segura en nuestra base de datos local.


modificado (modified)

Modificado significa que hemos modificado el archivo, pero aún no lo hemos confirmado en la base de datos local.


preparado (staged)

Preparado significa que hemos marcado un fichero modificado en la versión actual para poder poner a la próxima confirmación.



Esto nos lleva a definir las tres secciones o espacios principales de un proyecto de Git:

El directorio de Git (Git directory)

El directorio ".git" es donde se almacenan todos los metadatos y la base de datos de objetos para nuestro proyecto. Es la parte más importante de Git ya que es la parte que se copia cuando clones un repositorio desde cualquier ordenador.


El directorio de Trabajo (Working directory)

El directorio de trabajo es una copia de una de las versiones del proyecto. Estos archivos se extraen de la base de datos comprimida en el directorio de Git, y se almacenan en nuestro disco para poderlos utilizar o modificar.


El área de preparación (Staging area)

El área de preparación es un archivo (generalmente contenido dentro de nuestro directorio Git) que almacena información de lo que almacenaremos en el siguiente commit que hagamos.



La forma de trabajar de Git es de la siguiente manera:

Modificas un conjunto de ficheros en tu directorio de trabajo.
Preparas los archivos, añadiéndolos a nuestra área de preparación.
Confirmas los cambios,  Git coge los archivos tal y como están en el área de preparación y almacena una copia de la imagen ISO de forma permanente en tu directorio Git.

---

## Teoría Git 11: ¿Cómo pedir ayuda?
- **URL:** https://fun.codelearn.es/theory#course_67_teor_a_git_11_c_mo_pedir_ayuda
- **Guardado:** 2026-12-17 12:36:37 UTC

La Resistencia Clandestina > Nace la Resistencia Clandestina > Teoría Git 11: ¿Cómo pedir ayuda?




¿Cómo pedir ayuda?



Podemos obtener ayuda de la sintaxis y opciones de los comandos de Git escribiendo --help al final del comando del que nos interese saber más.




Por ejemplo, si no tenemos claro que hace el comando git config, escribiremos:




$ git config --help 




Y esto nos abrirá un manual detallado del comando.




¡Pruébalo!

---

## Teoría Git 12: Iniciando un repositorio
- **URL:** https://fun.codelearn.es/theory#course_67_teor_a_git_12_iniciando_un_repositorio
- **Guardado:** 2026-12-17 12:36:37 UTC

La Resistencia Clandestina > Nace la Resistencia Clandestina > Teoría Git 11: ¿Cómo pedir ayuda?
            
            
              
                
  
  
  
  
  
    
  ¿Cómo pedir ayuda?
Podemos obtener ayuda de la sintaxis y opciones de los comandos de Git escribiendo --help al final del comando del que nos interese saber más.
Por ejemplo, si no tenemos claro que hace el comando git config, escribiremos:
$ git config --help 
Y esto nos abrirá un manual detallado del comando.
¡Pruébalo!

---

## Teoría Git 24: Trabajando remotamente
- **URL:** https://fun.codelearn.es/theory#course_67_teor_a_git_24_trabajando_remotamente
- **Guardado:** 2026-12-17 12:36:37 UTC

La Resistencia Clandestina > Nace la Resistencia Clandestina > Teoría Git 12: Iniciando un repositorio
            
            
              
                
  
  
  
  
  
    
  Iniciando un repositorio
Si lo que queremos es crear un repositorio propio, lo podemos hacer si añadimos al comando git init el nombre que le queremos dar al repositorio:
$ git init [directory name]
Este comando crea un directorio de trabajo con un subdirectorio '.git' que contiene todos los archivos necesarios para nuestro repositorio.
De momento, al terminar la creación del repositorio, no hay ningún fichero del proyecto para el que nos interese realizar un seguimiento.
Veremos más adelante cómo hacer para poder seguir un archivo y que este incluya en el respositori.

---

## Teoría Git 27: Llevar repositorios remotos al local y combinarlos
- **URL:** https://fun.codelearn.es/theory#course_67_teor_a_git_27_llevar_repositorios_remotos_al_local_y_combina
- **Guardado:** 2026-12-17 12:36:37 UTC

La Resistencia Clandestina > Nace la Resistencia Clandestina > Teoría Git 24: Trabajando remotamente
            
            
              
                
  
  
  
  
  
    
  Trabajando remotamente
Para poder trabajar con cualquier proyecto Git, necesitamos saber cómo gestionar los repositorios remotos.
Los repositorios remotos son versiones de nuestro proyecto que están almacenados en Internet. Podremos tener más de un repositorio, pero en cada uno de ellos tendremos generalmente dos permisos:

solo lectura
lectura y escritura.

Colaborar en repositorios remotos con otras personas implica gestionar estos repositorios remotos, así como enviar y traer datos de ellos cada vez que queramos compartir nuestro trabajo.
Gestionar repositorios remotos implica saber cómo añadir repositorios remotos, eliminarlos o gestionar diferentes ramas y decidir si quieres que sean rastreadas o no.
A continuación nos introduciremos a todos estos conceptos.

---

## Teoría Git 28: Enviar datos a los repositorios remotos
- **URL:** https://fun.codelearn.es/theory#course_67_teor_a_git_28_enviar_datos_a_los_repositorios_remotos
- **Guardado:** 2026-12-17 12:36:37 UTC

La Resistencia Clandestina > Nace la Resistencia Clandestina > Teoría Git 27: Llevar repositorios remotos al local y combinarlos
            
            
              
                
  
  
  
  
  
    
  Traer repositorios remotos al local y combinarlos
Como hemos visto hasta antes, para poder coger datos de nuestros repositorios remotos, podemos usar el comando git fetch [remote name].
El comando irá al proyecto remoto y cogerá todos los datos que aún no tengamos de este remoto. Después de ejecutar el comando, dispondremos de referencias a todas las ramas del remoto, las cuales podremos combinar e inspeccionar cuando queramos.
Si clonamos un repositorio, el comando de clonar automáticamente añade este repositorio remoto con el nombre de origin, por lo tanto si ejecutamos git fetch origin se cogerá todo el trabajo nuevo que ha sido enviado a este servidor desde que lo vimos clonar (o desde la última vez que hicimos un fetch).
Hay que remarcar que el comando git fetch sólo traerá datos a nuestro repositorio local. Por lo tanto no los combinará automáticamente con nuestro trabajo, ni sustituirá el trabajo que tenemos hecha. La combinación con nuestro trabajo la tendremos que hacer manualmente cuando se de la situación.

---

## Teoría Git 31: Ramificaciones en Git
- **URL:** https://fun.codelearn.es/theory#course_67_teor_a_git_31_ramificaciones_en_git
- **Guardado:** 2026-12-17 12:36:38 UTC

La Resistencia Clandestina > Nace la Resistencia Clandestina > Teoría Git 28: Enviar datos a los repositorios remotos




Enviar datos a los repositorios remotos






Cuando tenemos un proyecto que queremos compartir, debemos enviarlo a un servidor.




El comando para hacerlo es muy simple: git push [remote name] [remote branch].




Si, por ejemplo, quisiéramos enviar nuestra rama master a nuestro servidor origin deberíamos ejecutar el comando:




$ git push origin master




Esto sólo sirve si hemos clonado de un servidor en el que tenemos permisos de lectura y escritura y, además, si nadie ha enviado datos de por medio. Si alguien clona el mismo repositorio que nosotros y envía información antes que nosotros, nuestro envío de datos será rechazado. Una solución a esto sería coger el trabajo de esa persona y traerla a nuestro repositorio local para combinarla con la nuestra. Una vez hecho esto, el repositorio remoto ya aceptará la información que nosotros le enviemos.

---

## Teoría Git 32: ¿Qué es una rama?
- **URL:** https://fun.codelearn.es/theory#course_67_teor_a_git_32_qu_es_una_rama
- **Guardado:** 2026-12-17 12:36:38 UTC

La Resistencia Clandestina > Las ramas de la resistencia > Teoría Git 31: Ramificaciones en Git




Ramificaciones en Git



Cualquier sistema de control de versiones moderno dispone de algún mecanismo para soportar el uso de ramas (del inglés branches).




Entendemos como ramas cuando partimos desde una versión del proyecto central y la seguimos sin seguir la ramificación principal (master branch).




Uno de los puntos fuertes de Git para con el resto de controladores de versiones es su sistema de ramas.




La forma en que Git trata las ramas es muy rápida, haciendo que las operaciones de ramificar sean casi instantáneas, al igual que los saltos entre ramas. A diferencia de otros sistemas de control de versiones, Git promueve un ciclo de desarrollo donde las ramas se crean y se unen entre sí, incluso varias veces al día.




¡Para exprimir el potencial de Git debemos aprender a dominar las ramas!

---

## Teoría Git 35: Realizando más cambios
- **URL:** https://fun.codelearn.es/theory#course_67_teor_a_git_35_realizando_m_s_cambios
- **Guardado:** 2026-12-17 12:36:38 UTC

La Resistencia Clandestina > Las ramas de la resistencia > Teoría Git 31: Ramificaciones en Git
            
            
              
                
  
  
  
  
  
    
  Ramificaciones en Git
Cualquier sistema de control de versiones moderno dispone de algún mecanismo para soportar el uso de ramas (del inglés branches).
Entendemos como ramas cuando partimos desde una versión del proyecto central y la seguimos sin seguir la ramificación principal (master branch).
Uno de los puntos fuertes de Git para con el resto de controladores de versiones es su sistema de ramas.
La forma en que Git trata las ramas es muy rápida, haciendo que las operaciones de ramificar sean casi instantáneas, al igual que los saltos entre ramas. A diferencia de otros sistemas de control de versiones, Git promueve un ciclo de desarrollo donde las ramas se crean y se unen entre sí, incluso varias veces al día.
¡Para exprimir el potencial de Git debemos aprender a dominar las ramas!

---

## Teoría Git 36: Un ejemplo de ramificar y fusionar
- **URL:** https://fun.codelearn.es/theory#course_67_teor_a_git_36_un_ejemplo_de_ramificar_y_fusionar
- **Guardado:** 2026-12-17 12:36:38 UTC

La Resistencia Clandestina > Las ramas de la resistencia > Teoría Git 35: Realizando más cambios




Realizando más cambios



Ahora que nos encontramos en la rama master haremos cambios sobre el mismo fichero que antes, pero el contenido es importante que ahora sea diferente que el de la rama testing.




$ nano test.txt




$ git add *




$ git commit -m "Made a change"




Ahora el historial de nuestro proyecto diverge. Hemos creado una rama y saltado a esta, hemos trabajado en esta rama y hemos vuelto a la rama original. También hemos trabajado sobre esta rama. Los cambios realizados en las dos sesiones de trabajo están aisladas entre las ramas independientes: podemos saltar libremente de una a otra según nos interese. Y todo esto simplemente con tres pedidos: git branch [nombre de la rama], git checkout [nombre de la rama] y git commit.

---


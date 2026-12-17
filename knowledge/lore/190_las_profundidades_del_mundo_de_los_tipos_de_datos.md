# Lore de la aventura: Las profundidades del Mundo de los Tipos de Datos (id=190)

## Pygame 1: ¿Qué es Pygame?
- **URL:** https://fun.codelearn.es/theory#course_190_pygame_1_qu_es_pygame
- **Guardado:** 2026-12-17 12:36:40 UTC

El Reto Final > El Criptoenigma > La herramienta de encriptación
            
            
              
                
  
  
  
  
  
    
  El objetivo del presente proyecto es construir un programa interactivo. Una vez el programa se inicie, este debe mostrar el siguiente menú de opciones:
menu====1. Cifrado cesar.2. Descifrado cesar.3. Cifrado monoalfabético.4. Descifrado monoalfabético.5. Cifrado polialfabético.6. Descifrado polialfabético.7. Salir.
El comportamiento de cada una de las opciones debe ser el siguiente:
1. El programa debe leer palabras mientras el usuario no introduzca la palabra final. Por cada palabra leída, habrá que escribir en la pantalla su cifrado mediante el cifrado césar con un salto adelante.
2. El programa debe leer palabras mientras el usuario no introduzca la palabra final. Por cada palabra leída, habrá que escribir en la pantalla su descifrado mediante el cifrado césar con un salto adelante.
3. El programa debe leer 10 palabras. Por cada palabra leída, habrá que escribir en la pantalla su cifrado mediante el cifrado monoalfabético.
4. El programa debe leer 10 palabras. Por cada palabra leída, habrá que escribir en la pantalla su descifrado mediante el cifrado monoalfabético.
5. El programa debe leer palabras mientras el usuario no introduzca una palabra de más de 6 caracteres. Por cada palabra leída, habrá que escribir en la pantalla su cifrado mediante el cifrado polialfabético.
6. El programa debe leer palabras mientras el usuario no introduzca una palabra de más de 6 caracteres. Por cada palabra leída, habrá que escribir en la pantalla su descifrado mediante el cifrado polialfabético.
7. El programa debe finalizar y mostrar un mensaje con el total de palabras cifradas y descifradas. Por ejemplo, si durante la ejecución del programa se han cifrado y descifrado 25 palabras, el programa debería mostrar el siguiente mensaje:
Gracias por haber usado CRIPTOCODE. El total de palabras tratadas ha sido: 25.

---

## Pygame 2: Un ejemplo de introducción
- **URL:** https://fun.codelearn.es/theory#course_190_pygame_2_un_ejemplo_de_introducci_n
- **Guardado:** 2026-12-17 12:36:40 UTC

Las profundidades del Mundo de los Tipos de Datos > Jet vs Missiles > Pygame 1: ¿Qué es Pygame?




¿Qué es Pygame?



Pygame es una librería del lenguaje de programación Python que permite desarrollar fácilmente juegos en 2D.




Aunque su foco principal es el diseño de juegos, no se encuentra limitado sólo a este área, sino que también se puede utilizar para crear presentaciones, vídeos, animaciones y otros contenidos multimedia.




El objetivo de esta aventura es familiarizarnos con el funcionamiento y las opciones de esta librería para poder diseñar nuestros propios juegos.




 



¿Cuáles son los requisitos para poder utilizarlo?



Para usar Pygame será necesario tener instalado Python 3 en nuestro equipo.




Evidentemente también necesitaremos disponer de un editor de texto instalado (cualquiera nos puede servir: Notepad++, Atom o incluso el propio IDLE de Python).




Finalmente, habrá que tener la librería Pygame instalada y configurada.






Instalando Pygame en nuestro sistema



Tal y como hemos mencionado antes, es necesario instalar la librería Pygame en nuestro equipo. Supondremos que la versión de Python que tenemos instalada en nuestro equipo es la 3.




Habrá que dirigirse a la aplicación de terminal (cmd en el caso de sistemas Windows) e instalar el paquete utilizando pip. Recomendamos utilizar este pedido porque asegura que se está usando el pip asociado a Python 3:



python3 -m pip install pygame



En algunos sistemas (sobre todo en Windows), es posible que el pedido anterior funcione mejor si utilizamos python en lugar de python3:



python -m pip install pygame

---

## Pygame 3: Conceptos de Pygame
- **URL:** https://fun.codelearn.es/theory#course_190_pygame_3_conceptos_de_pygame
- **Guardado:** 2026-12-17 12:36:40 UTC

Las profundidades del Mundo de los Tipos de Datos > Jet vs Missiles > Pygame 2: Un ejemplo de introducción




Un ejemplo de introducción (I)



A continuación encontrarás un ejemplo de código completo con Pygame, así como una explicación de lo que está pasando. Te recomendamos que lo copies, lo ejecutes y pruebes a modificarlo :)



import sys

import pygame





pygame.init()





size = width, height = 320, 240

speed = [2, 2]

black = (0, 0, 0)





screen = pygame.display.set_mode(size)





ball = pygame.image.load("ball.png")

ballrect = ball.get_rect(center=(width // 2, height // 2))





while True:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:

            pygame.quit()

            sys.exit()





    ballrect = ballrect.move(speed)

    if ballrect.left < 0 or ballrect.right > width:

        speed[0] = -speed[0]

    if ballrect.top < 0 or ballrect.bottom > height:

        speed[1] = -speed[1]





    screen.fill(black)

    screen.blit(ball, ballrect)

    pygame.display.flip()






Para ejecutar este programa sin problemas, debes descargar la imagen del siguiente enlace y colocarla en la misma carpeta que tu archivo .py:




https://fun.codelearn.cat/media/asset_publics/resources/000/039/648/original/ball.png




Vamos a analizar el código:





Importamos sys y pygame, e inicializamos Pygame con pygame.init().


Definimos el tamaño de la ventana (size), la velocidad (speed) y el color negro (black). La variable speed es una lista: el primer valor es la velocidad en el eje X y el segundo en el eje Y.


Creamos la ventana con pygame.display.set_mode(size) y guardamos la “pantalla” en screen.


Cargamos la imagen ball.png y creamos un rectángulo (ballrect) con get_rect(). En este ejemplo la situamos en el centro con el parámetro center=(...).


El bucle while True repite el juego indefinidamente:



Leemos los eventos con pygame.event.get(). Si el usuario cierra la ventana (evento QUIT), hacemos pygame.quit() y salimos con sys.exit().


Movemos el rectángulo de la pelota con ballrect.move(speed).


Comprobamos si la pelota toca los límites de la ventana. Si toca izquierda/derecha invertimos speed[0], y si toca arriba/abajo invertimos speed[1]. Esto hace que “rebote”.


Pintamos el fondo con screen.fill(black), dibujamos la pelota con screen.blit(ball, ballrect) y actualizamos la pantalla con pygame.display.flip().

---


# Lore de la aventura: Preparación IOI (Algoritmia) (id=42)

## Teoría C++ 36: Map (tipo asociativo)
- **URL:** https://fun.codelearn.es/theory#course_42_teor_a_c_36_map_tipo_asociativo
- **Guardado:** 2026-12-17 12:36:41 UTC

Las profundidades del Mundo de los Tipos de Datos > Jet vs Missiles > Pygame 3: Conceptos de Pygame
            
            
              
                
  
  
  
  
  
    
  Conceptos de Pygame
Inicialización y módulos
La biblioteca Pygame se compone de una serie de componentes de Python, que incluyen varios módulos. Estos módulos proporcionan acceso abstracto a hardware específico de nuestro sistema, así como métodos uniformes para trabajar con ese hardware. Por ejemplo, display permite un acceso uniforme a la pantalla de vídeo, mientras que joystick permite un control abstracto del joystick.
Después de importar la biblioteca pygame (como en el ejemplo anterior), lo primero que hemos hecho ha sido inicializar Pygame mediante la sentencia:
pygame.init()
Esta función inicializa los módulos de Pygame necesarios para empezar a trabajar (y devuelve cuántos módulos se han inicializado correctamente y cuántos han fallado). También es posible inicializar módulos concretos por separado si tu programa lo necesita. Como estos módulos son abstracciones de hardware, este paso de inicialización es importante para poder usar el mismo código en Linux, Windows y Mac.
Pantallas y superficies
Además de los módulos, pygame también incluye varias clases de Python que encapsulan conceptos que no dependen directamente del hardware. Una de ellas es Surface que, básicamente, define un área rectangular sobre la cual se puede dibujar. Los objetos Surface se utilizan en muchos contextos en Pygame. Más adelante veremos cómo se carga una imagen en una Surface y cómo se muestra en pantalla.
En Pygame, todo se visualiza en un único display creado por el usuario, que puede ser una ventana o una pantalla a tamaño completo. El display se crea con pygame.display.set_mode(), que devuelve una Surface que representa la parte visible de la ventana (la display surface). Es esta Surface la que pasamos a funciones de dibujo como pygame.draw.circle(), y el contenido de esa Surface se envía al display cuando llamamos a pygame.display.flip().
Nota: en algunos casos también se puede usar pygame.display.update() para actualizar solo una parte de la pantalla, pero flip() es una opción muy habitual cuando se redibuja todo el fotograma.
Imágenes y rectángulos
Aunque los programas de Pygame pueden dibujar formas directamente sobre la display surface, también podemos trabajar con imágenes almacenadas en el disco. El módulo de imágenes permite cargar y guardar imágenes en varios formatos conocidos. Las imágenes se cargan en objetos Surface, y después podemos manipularlas y mostrarlas de muchas maneras.
Los objetos Surface suelen gestionarse mediante rectángulos, igual que muchos otros elementos en Pygame (como imágenes y ventanas). De hecho, los rectángulos se usan tanto en Pygame que existe una clase, Rect, específica para manipularlos (posición, tamaño, colisiones, etc.).

---

## Teoría C++ 37: Stack (pilas o LIFO)
- **URL:** https://fun.codelearn.es/theory#course_42_teor_a_c_37_stack_pilas_o_lifo
- **Guardado:** 2026-12-17 12:36:41 UTC

Preparación International Olympiad in Informatics > Calentamiento 1 > Teoría C++ 36: Map (tipo asociativo)




Map: Tipo Asociativo



A menudo resulta más eficiente acceder a la información no por la posición que ésta ocupa en una tabla, sino mediante una clave.




A esta manera de organizar la información la llamamos map (o diccionario) y consiste en asociar claves hacia valores.




En primer lugar hay que incluir en la parte de arriba de nuestro programa la librería map:



#include <map>



La sintaxis para declarar un map en C++ es la siguiente:



map <[key type],[value type]> identifier;



Para crear una posición en el map, utilizaremos la siguiente sintaxis:



identifier[key] = value;



Para recuperar el valor asociado a una clave lo haremos de la siguiente manera:



identifier[key];



Veamos un ejemplo de todo esto:



#include <iostream>

#include <string>

#include <map>





using namespace std;





int main(){

    map <string, string> dictionary;





    dictionary["hello"] = "bye";

    dictionary["one"] = "two";





    cout << dictionary["hello"] << endl;

    return 0;

}

---

## ¡ATENCIÓN!
- **URL:** https://fun.codelearn.es/theory#course_42_atenci_n
- **Guardado:** 2026-12-17 12:36:41 UTC

Preparación International Olympiad in Informatics > Calentamiento 1 > Teoría C++ 37: Stack (pilas o LIFO)




Stack: Pilas o LIFO



Una pila es una estructura de datos donde los elementos son insertados y retirados de la parte superior. Es por este motivo que también se conocen como LIFO (Last In First Out, último en entrar primero en salir).




Para usar una pila en nuestros programas necesitamos, antes de nada, importar la librería stack:



#include <stack>



La sintaxis para definir una variable de tipo pila es la siguiente:



stack<type> identifier;



Una pila posee los siguientes mecanismos de operación:



empty() -> Devuelve verdadero si la pila está vacía.

pop() -> Elimina el elemento superior de la pila.

push() -> Añade un elemento en la parte superior de la pila.

size() -> Devuelve el número de elementos de la pila.

top() -> Devuelve el elemento de la parte superior de la pila.



Veamos un ejemplo de todo esto:



#include <iostream>

#include <stack>





using namespace std;





int main(){

    stack<char> s;

    

    for(int i = 'A'; i <= 'Z'; i++){

        s.push(i);

    }





    while( !s.empty() ){

        cout << s.top() << " ";

        s.pop();

    }





    return 0;

}




Este código generaría la siguiente salida:



Z Y X W V U T S R Q P O N M L K J I H G F E D C B A

---

## Teoría C++ 42: Paso de parámetros por referencia o por valor
- **URL:** https://fun.codelearn.es/theory#course_42_teor_a_c_42_paso_de_par_metros_por_referencia_o_por_valor
- **Guardado:** 2026-12-17 12:36:41 UTC

Preparación International Olympiad in Informatics > Calentamiento 1 > ¡ATENCIÓN!




¡Atención!



Hasta ahora, has aprendido algunas de las capacidades y características básicas del lenguaje C++ y te has enfrentado a problemas sencillos.




Los ejercicios que encontrarás a continuación están extraídos del repositorio y de ejercicios de otras ediciones de las Olimpiadas Informáticas (OIE).




Estos ejercicios son mucho más complicados que los que estás acostumbrado a resolver: ¡piensa que un solo ejercicio te llevará bastante tiempo y dedicación para resolverlo!




¡ÁNIMOS Y ADELANTE!

---

## Teoría C++ 43: Paso de parámetro por referencia constante
- **URL:** https://fun.codelearn.es/theory#course_42_teor_a_c_43_paso_de_par_metro_por_referencia_constante
- **Guardado:** 2026-12-17 12:36:41 UTC

Preparación International Olympiad in Informatics > Calentamiento 1 > Teoría C++ 42: Paso de parámetros por referencia o por valor




Paso de Parámetros por Referencia o por Valor



Las funciones, generalmente, reciben parámetros. Hasta ahora estos parámetros se han pasado a la función "por valor", que consiste en hacer una copia del argumento dentro de la función, para que esta trabaje con la copia y no con el argumento original. Esto significa que, si la función modificara el valor, el original no se alteraría ya que estamos usando una copia.




Esto resulta bastante útil para asegurarnos de que la función no modifica nuestros argumentos de manera accidental.




Pero surgen dos problemas:





Podríamos querer modificar el argumento original y no una copia.


Cuando se pasa un gran volumen de datos como argumento o una estrucutra de datos muy grandes (como listas con muchos elementos), el paso por valor (copiando) puede resultar en un un consumo excesivo de memoria.





Para resolver estos problemas disponemos de las referencias y los punteros.




Una referencia a una variable es un "alias" de la variable. Para indicarle a C++ que estamos hablando de una referencia y no de una variable, hay que anteponer al nombre del parámetro el carácter ampersand (&).




Por ejemplo, una referencia llamada refVariable apuntando a un valor entero escribiría como:



int &refVariable;



Si queremos que una función trabaje con la variable original y no con una copia, podríamos indicarle a la función que debe recibir el parámetro como una referencia, como en el siguiente ejemplo:



//Pass by reference

#include <iostream>





using namespace std;





void squarePower(int &n); //Prototype with an int reference





int main(){

    int x = 0; // Declaration and initialitzation of x to 0.

    cout << "Insert integer value: " << endl;

    cin >> x;

    squarePower(x); // The call is equal to the pass by value call

    cout << "The square power of the given value is: " << x << endl;

    return 0;

}





void squarePower(int &n){

    n = n * n; // The function does not return any value, but modifies

               // the original argument (n)

}

---

## Teoría C++ 44: Paso de arrays como parámetro
- **URL:** https://fun.codelearn.es/theory#course_42_teor_a_c_44_paso_de_arrays_como_par_metro
- **Guardado:** 2026-12-17 12:36:41 UTC

Preparación International Olympiad in Informatics > Calentamiento 1 > Teoría C++ 43: Paso de parámetro por referencia constante




Paso de parámetre por Referencia Constante



En algún caso podríamos querer la ventaja de aprovechar la memoria, pero no perder la protección de la variable (es decir, que la variable original no pueda ser modificada por la función). Este problema se resuelve declarando a la función una referencia constante, con la palabra reservada const:



const int &varReference



Esto haría que se pasara el argumento por referencia, pero que no se permita la modificación de la variable original:



// Pass by constant reference

#include <iostream>





using namespace std;





void squarePower(const int &n);





int main(){

    int x = 0; // Declaration and initialitzation of x to 0.

    cout << "Insert an integer number: " << endl;

    cin >> x;

    squarePower(x); // The call is equal to the pass by value.

    cout << "The square value of the given number is: " << x << endl;

    return 0;

}





void squarePower(const int &n){

    n = n * n; // It does not work, because we can not modify the passed value

}




Al ejecutar este código, recibiríamos un error de compilación, pues dentro de la función squarePower no podemos modificar el valor de n porque está protegido. Para poder hacer que este código vuelva a funcionar, deberíamos hacer que la función devolviera un nuevo valor entero (distinta de n) calculado a partir del producto del parámetro entero n por sí mismo.

---


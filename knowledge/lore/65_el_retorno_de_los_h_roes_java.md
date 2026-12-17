# Lore de la aventura: El retorno de los héroes (Java) (id=65)

## Teoría Java 1: Java y la Programación Orientada a Objetos
- **URL:** https://fun.codelearn.es/theory#course_65_teor_a_java_1_java_y_la_programaci_n_orientada_a_objetos
- **Guardado:** 2026-12-17 12:36:23 UTC

El que susurra en la oscuridad > Conocimientos de las estrellas > Pilas
            
            
              
                
  
  
  
  
  
    
  Imaginemos que estamos trabajando un problema donde sólo necesitamos acceder, modificar o eliminar el último valor que hemos recibido.
Podríamos utilizar un vector y trabajar con él sólo utilizando las operaciones push back y pop back, pero entonces estaríamos usando una estructura de datos demasiado compleja para resolver un problema que, a priori parece más sencillo.
Es por este motivo que existe la estructura de datos pila (o stack en inglés).
La pila es un contenedor LIFO (Last In First Out), es decir, que el último elemento que entra en la pila será el primero en salir. Para incluir pilas en nuestros programas C++ es necesario incluir la librería stack.
Podemos imaginarnos una stack como la pila de ropa que tenemos junto a la lavadora en nuestra casa: vamos añadiendo ropa encima de las prendas anteriores y sólo podemos ver la prenda que tenemos arriba, que será la primera que sacaremos a la hora de llenar la lavadora.
A continuación verás un ejemplo de uso de una pila en la que se añaden a la pila s los caracteres de la A a la Z y después se muestran por pantalla a medida que se van retirando de la pila:
#include <iostream>
#include <stack>

using namespace std;

int main(int argc, char argv[])
{
  stack<char> s;
  for (int i='A'; y <= 'Z'; i++)
    s.push(i);

  while (! s.empty() )
  {
    cout << s.top() << " ";
    s.pop();
  }

  cout << endl;
  return 0;
}
Las operaciones más habituales que permite la pila son las siguientes, todas tienen coste O(1):

stack(): devuelve una pila vacía
push(x): introduce x sobre la pila
top(): devuelve el elemento de encima de la pila (¡no lo quita de la pila!)
pop(): elimina el elemento de encima de la pila, pero debemos asegurarnos que la pila no se encuentre vacía
size(): devuelve el tamaño de la pila
empty(): devuelve un booleano indicando si la pila está vacía

Las pilas son muy útiles siempre que nos interese trabajar con una estructura LIFO, ya que simplifican la sintaxis y son muy cómodas de usar.

---

## Teoría Java 2: ¿Qué son los objetos en Java?
- **URL:** https://fun.codelearn.es/theory#course_65_teor_a_java_2_qu_son_los_objetos_en_java
- **Guardado:** 2026-12-17 12:36:23 UTC

El retorno de los héroes > El JavaClonator > Teoría Java 1: Java y la Programación Orientada a Objetos




Java y la Programación Orientada a Objetos



A menudo, uno de los problemas que nos encontraremos como desarrolladores es decidir cómo traducir el problema que tenemos que resolver en las estructuras de datos y la forma en que es necesario que estas interactúen entre sí o sean procesadas por el ordenador.




Para problemas relativamente simples es muy sencillo asociar cada dato a alguno de los tipos que la computadora sabe interpretar directamente (como los enteros o las cadenas), pero para problemas complejos esta tarea se puede complicar.




Afortunadamente, para facilitar esta tarea existen diferentes metodologías que intentan simplificar este proceso. Una de estas metodologías es la llamada orientación a objetos, la cual se basa en la resolución de problemas mediante su descomposición en los elementos fundamentales que los componen y la especificación de cómo interactúan usando como marco de referencia el lenguaje natural, y cómo funcionarían las cosas si el problema, en lugar de resolverse dentro de un ordenador, se quisiera resolver en el mundo real.




En nuestro caso, vamos a trabajar la orientación a objetos usando el lenguaje de programación Java, el cual es un lenguaje de programación orientado a objetos.




Un aspecto muy importante en el que hay que hacer énfasis, ya desde el comienzo, es que la orientación a objetos como tal es una metodología, o estrategia, con vistas al desarrollo del software. No se trata simplemente de una familia de lenguajes de programación. Los llamados lenguajes de programación orientados a objetos son los que soportan esta metodología y nos permiten plasmar el diseño generado en forma de programa.




 



¿Qué son las clases en Java?



Las clases en Java (Java Class) son plantillas para la creación de objetos.




Una forma infalible de empezar a entender y aprender algo es viendo un ejemplo, así que en el caso de Java usaremos este mecanismo.




A modo de ilustración, empezaremos imaginando que tenemos una fábrica de galletas. Tenemos varios tipos de galletas con diferentes formas, gustos y colores. Al tener diferentes formas, necesitaremos diferentes moldes para las galletas que fabricamos, necesitaremos diferentes recetas para los gustos de cada una y, por último, diferentes colores o formas de darles color. Es decir, necesitaremos representar de alguna manera estos objetos galleta y las operaciones que podemos hacer con ellas. Esta es la base de la orientación a objetos.

---

## Teoría Java 3: ¿Qué es la herencia en Java?
- **URL:** https://fun.codelearn.es/theory#course_65_teor_a_java_3_qu_es_la_herencia_en_java
- **Guardado:** 2026-12-17 12:36:23 UTC

El retorno de los héroes > El JavaClonator > Teoría Java 2: ¿Qué son los objetos en Java?
            
            
              
                
  
  
  
  
  
    
  ¿Qué son los objetos en Java?
En el ámbito del lenguaje de programación Java, un objeto es básicamente una instancia de una clase.
En nuestro ejemplo de la fábrica de galletas, los objetos serían cada una de las diferentes galletas obtenidas de los moldes definidos (clases).
El más importante de los objetos Java es que permiten tener un control total sobre "quién" o "qué" puede acceder a sus miembros, es decir, los objetos pueden tener miembros públicos (a los que podrán acceder otros objetos) o miembros privados ( los que sólo podrá acceder él). Estos miembros pueden ser tanto variables como métodos (funciones).
El gran beneficio de todo esto es lo que se conoce como encapsulamiento: en Java el código fuente de un objeto puede escribirse y mantenerse de forma independiente a los otros objetos contenidos en la aplicación, de tal manera que el resto de objetos sólo puedan ver y utilizar aquellos componentes que sean públicos del resto de objetos (más adelante ya veremos esto con más detalle).
 
¿Qué son los mensajes en Java?
Para poder crear una aplicación Java, es muy probable que necesitamos más de un objeto (más de una instancia de una clase) y, probablemente, algunos de estos objetos no tengan que estar aislados unos de otros. Para comunicarse pues, estos objetos se envían mensajes entre ellos.
Los mensajes son simples llamadas a las funciones o métodos del objeto en particular con el que se quieren comunicar para solicitarle que ejecute alguna "acción" según sus métodos y / o atributos.
En nuestro ejemplo de la fábrica de galletas, los mensajes serían la manera de manipular la máquina encargada de fabricar galletas diciéndole qué receta, colores o qué molde usar en un momento cualquiera.

---

## Teoría Java 4: Documentación de programas en Java
- **URL:** https://fun.codelearn.es/theory#course_65_teor_a_java_4_documentaci_n_de_programas_en_java
- **Guardado:** 2026-12-17 12:36:23 UTC

El retorno de los héroes > El JavaClonator > Teoría Java 4: Documentación de programas en Java




Documentación de programas en Java



Los comentarios en un lenguaje de programación son una herramienta que sirve para apoyar la documentación de los programas que desarrollamos y así facilitar su comprensión posterior por parte de alguna otra persona.




Los comentarios son líneas de código que no son tenidas en cuenta por el compilador en el momento de ejecutar nuestra aplicación (como si estas líneas no fueran), por lo tanto, son líneas que no están sujetos a restricciones de sintaxis ni nada similar.




  



Comentarios en Java de una sola línea



Los comentarios se pueden poner en cualquier parte de nuestro código Java y empiezan por una doble barra (//). Al colocar la doble barra en cualquier línea de código, todo lo que hay desde ese punto en adelante se tomará como un comentario. Las líneas de debajo de la línea del comentario, ya no se consideran comentarios.




Ejemplo:




// Main method declaration




public static void main(String[] args) // Here you can also comment 




{




    // This line does not execute ----> for(int i = 0; i <= 0; i++)




    // Here is another comment 




    System.out.print("Hello");// This line will output Hello




}



Comentarios en Java de múltiples líneas



Los comentarios multilínea en Java permiten comentar varias líneas de nuestro código de manera mucho más sencilla en vez de ir añadiendo "//" en cada línea.




Estos comentarios funcionan de manera similar a los comentarios de una sola línea, pero deben tener un principio y un final. Estos comentarios van cerrados entre "/ *" y "* /", es decir empiezan donde se ponga el "/ *" y terminan donde se encuentre el "* /". Todo el código que hay en la misma línea a partir del "/ *", así como las líneas posteriores de éste, se convertirán en comentarios hasta que pongamos el "* /".




Ejemplo:




// Main method declaration




public static void main(String[] args) {




    /* This line does not execute ---- for(int i = 0; i <= 0; i++)




    This is still a comment */




    System.out.print("Hello");




    // This is another comment 




    System.out.print("End of comments");




}



Comentarios de documentación en Java (Javadoc)



Los comentarios de documentación (también conocidos como Javadoc) son de especial utilidad en el momento de documentar no sólo el código fuente, sino el proyecto como tal. Por medio de herramientas externas se podrán generar de forma automática la documentación de un proyecto Java, a partir de estos Javadocs.




Estos comentarios se cierran entre "/ **" y "* /", es decir, empiezan donde se ponga el "/ **" y terminan donde se encuentre el "* /". Además, se recomienda que cada línea que compone el bloque de comentarios empiece con un "*".




Estos comentarios además requieren de algunos "elementos" para indicar los componentes del código fuente (tales como parámetros y tipo de retorno, entre otros). Estos "elementos" normalmente se encuentran precedidos por un @. Por ejemplo, para indicar un parámetro de una función usaríamos @param, o para indicar detalles sobre el retorno escribiríamos @return.




Ejemplo:




/**




* This method is responsible for starting the execution of the program




* This is the main method of the project




* @param args[] is a vector with the parameters recived as input




* @return void */




public static void main(String[] args) {




    String salute = showSalute("John");




}




/**




* This method is responsible for showing a greeting to the user




* @author BillyBatson




* @param name is a string with the name to use




* @return The message used for the salute




*/




public static String showSalute(String name) {




    String message = "Hello " + name;




    System.out.print(message);




    return message;




}

---

## Teoría Java 5: Un programa básico
- **URL:** https://fun.codelearn.es/theory#course_65_teor_a_java_5_un_programa_b_sico
- **Guardado:** 2026-12-17 12:36:23 UTC

El retorno de los héroes > El JavaClonator > Teoría Java 4: Documentación de programas en Java
            
            
              
                
  
  
  
  
  
    
  Documentación de programas en Java
Los comentarios en un lenguaje de programación son una herramienta que sirve para apoyar la documentación de los programas que desarrollamos y así facilitar su comprensión posterior por parte de alguna otra persona.
Los comentarios son líneas de código que no son tenidas en cuenta por el compilador en el momento de ejecutar nuestra aplicación (como si estas líneas no fueran), por lo tanto, son líneas que no están sujetos a restricciones de sintaxis ni nada similar.
  
Comentarios en Java de una sola línea
Los comentarios se pueden poner en cualquier parte de nuestro código Java y empiezan por una doble barra (//). Al colocar la doble barra en cualquier línea de código, todo lo que hay desde ese punto en adelante se tomará como un comentario. Las líneas de debajo de la línea del comentario, ya no se consideran comentarios.
Ejemplo:
// Main method declaration
public static void main(String[] args) // Here you can also comment 
{
    // This line does not execute ----> for(int i = 0; i <= 0; i++)
    // Here is another comment 
    System.out.print("Hello");// This line will output Hello
}
Comentarios en Java de múltiples líneas
Los comentarios multilínea en Java permiten comentar varias líneas de nuestro código de manera mucho más sencilla en vez de ir añadiendo "//" en cada línea.
Estos comentarios funcionan de manera similar a los comentarios de una sola línea, pero deben tener un principio y un final. Estos comentarios van cerrados entre "/ *" y "* /", es decir empiezan donde se ponga el "/ *" y terminan donde se encuentre el "* /". Todo el código que hay en la misma línea a partir del "/ *", así como las líneas posteriores de éste, se convertirán en comentarios hasta que pongamos el "* /".
Ejemplo:
// Main method declaration
public static void main(String[] args) {
    /* This line does not execute ---- for(int i = 0; i <= 0; i++)
    This is still a comment */
    System.out.print("Hello");
    // This is another comment 
    System.out.print("End of comments");
}
Comentarios de documentación en Java (Javadoc)
Los comentarios de documentación (también conocidos como Javadoc) son de especial utilidad en el momento de documentar no sólo el código fuente, sino el proyecto como tal. Por medio de herramientas externas se podrán generar de forma automática la documentación de un proyecto Java, a partir de estos Javadocs.
Estos comentarios se cierran entre "/ **" y "* /", es decir, empiezan donde se ponga el "/ **" y terminan donde se encuentre el "* /". Además, se recomienda que cada línea que compone el bloque de comentarios empiece con un "*".
Estos comentarios además requieren de algunos "elementos" para indicar los componentes del código fuente (tales como parámetros y tipo de retorno, entre otros). Estos "elementos" normalmente se encuentran precedidos por un @. Por ejemplo, para indicar un parámetro de una función usaríamos @param, o para indicar detalles sobre el retorno escribiríamos @return.
Ejemplo:
/**
* This method is responsible for starting the execution of the program
* This is the main method of the project
* @param args[] is a vector with the parameters recived as input
* @return void */
public static void main(String[] args) {
    String salute = showSalute("John");
}
/**
* This method is responsible for showing a greeting to the user
* @author BillyBatson
* @param name is a string with the name to use
* @return The message used for the salute
*/
public static String showSalute(String name) {
    String message = "Hello " + name;
    System.out.print(message);
    return message;
}

---

## Teoría Java 6: Objetos, clases y constructores
- **URL:** https://fun.codelearn.es/theory#course_65_teor_a_java_6_objetos_clases_y_constructores
- **Guardado:** 2026-12-17 12:36:23 UTC

El retorno de los héroes > El JavaClonator > Teoría Java 5: Un programa básico




Un programa básico



Toda aplicación básica de consola Java contiene una clase principal con un método main (como ya ocurría en C ++). El método main es el primero que se ejecuta cuando se inicia la aplicación desde la línea de comandos, es decir, que la ejecución del programa comienza desde allí. De esta forma podemos deducir que cualquier llamada, declaración o método que no sea usado de manera directa o indirecta desde el método main no se ejecutará nunca (cuando decimos de manera indirecta nos referimos a que no se haga directamente desde el main, sino desde un método que llama a otro el cual es llamado desde el main).




En Java el método main recibe como parámetro una lista (también llamada vector) de cadenas (strings). Esta lista contiene los argumentos enviados por la línea de comandos en el momento de invocar el programa. Generalmente en una aplicación Java básica no suele hacerse uso del contenido de esta lista.




La estructura básica de un programa escrito usando Java es la siguiente:




public class Class_Name




{




    public static void main ( String[] args )




    {




       // statement block;




    }




}




Veamos los detalles del código anterior:





Línea 1 del programa -> La primera línea de nuestro código ha declarado una clase llamada "class_name" (aquí tendremos que poner el nombre que nosotros nos interese), la cual es pública (public) que quiere decir que tendremos acceso a esta clase desde cualquier parte del código sin ningún tipo de complicaciones.


Línea 2 del programa -> Esta línea tiene una llave de apertura ({), lo que quiere decir que todo lo que haya después de ésta forma parte de la clase "class_name" e indica el principio de las líneas de instrucciones de esta clase (en este caso concreto, la declaración de la función main () que hay más adelante).


Línea 3 del programa -> Contiene la declaración del main. Este método es indispensable y debe ser público. Incluye la palabra void, lo que indica que la función main no devolverá nada al finalizar. También vemos que el método main contiene un parámetro entre los paréntesis llamado "String args []". El uso de este parámetro es obligatorio y si no lo ponemos recibiremos un error de compilación.


Línea 4 del programa -> Contiene una llave abriendo que indica el inicio del bloque de instrucciones del método main.


Línea 5 del programa -> Contiene el bloque de sentencias del método main, es decir, las líneas de código que nuestro programa seguirá durante su ejecución (es necesario que cada línea termine por ";").


Línea 6 del programa -> Esta línea contiene una llave cerrando "}", lo que nos indica que en esta línea termina la ejecución de alguna función. Concretamente el método que se está cerrando es main ().


Línea 7 del programa -> Esta línea también contiene una llave cerrando "}", que está cerrando la definición de nuestra clase y, por tanto, da por cerrado nuestro programa básico.





 



Un ejemplo completo



El programa que veremos a continuación simplemente mostrará en pantalla la tabla de multiplicar del 12.




public class first_class {




    public static void main ( String[] args ) {




        for ( int i = 0; i <= 12; i++ ) {




            System.out.print ( "12 * "+ i + " = " + 12 * i + "\n" );




        }




    }




}

---

## Teoría Java 7: ¿Cómo crear una clase en Java?
- **URL:** https://fun.codelearn.es/theory#course_65_teor_a_java_7_c_mo_crear_una_clase_en_java
- **Guardado:** 2026-12-17 12:36:23 UTC

El retorno de los héroes > El JavaClonator > Teoría Java 6: Objetos, clases y constructores




Objetos, clases y constructores


Crear una clase y un objeto



Como ya dijimos, usaremos un ejemplo como guía para ir descubriendo las clases y los objetos:




Imaginemos que somos los dueños de una fábrica de galletas y que vendemos diferentes tipos de galletas con diferentes formas, sabores y colores. Evidentemente, como tenemos diferentes formas para nuestras galletas necesitaremos varios moldes para las galletas que fabricamos (un molde para cada forma). También necesitaremos diferentes recetas para el sabor de cada una y, por último, diferentes maneras de colorear las galletas.




 



¿Qué son las clases en Java?



Una clase en Java se puede entender como un prototipo que define las variables y los métodos comunes a un cierto tipo de instancias (ejemplares). Una clase pues, define todo lo que caracteriza y pueden hacer una o varias instancias.




En nuestro ejemplo de la fábrica de galletas, la clase será uno de los moldes para galletas, junto con los métodos para colorearlas y la receta (método para prepararlas). Esto quiere decir que en nuestro programa de Java tendremos una manera de especificar las características de la galleta pues hay que recordar que hay diferentes moldes de galletas.




En Java las clases son las matrices de las que luego se pueden crear múltiples instancias del mismo tipo. La clase define las variables y los métodos comunes a las instancias de este tipo (el tipo de la clase creada), pero luego, cada instancia de esta clase tendrá sus propios valores (su propio molde, color y receta) y compartirán las mismas funciones.




En Java, primero debemos crear una clase antes de poder crear instancias o ejemplares de esta clase. Evidentemente primero necesitamos los moldes para poder hacer las galletas ...




 



¿Qué son los objetos en Java?



En Java un objeto es básicamente una instancia de una clase (es decir, los ejemplares de los que hablábamos antes). En cuanto al ejemplo de la fábrica de galletas, los objetos serían cada una de las diferentes galletas "reales" obtenidas de los moldes definidos (clases), creadas mediante un proceso o "constructor" de galletas.

---

## Teoría Java 8: Objetos en Java
- **URL:** https://fun.codelearn.es/theory#course_65_teor_a_java_8_objetos_en_java
- **Guardado:** 2026-12-17 12:36:23 UTC

El retorno de los héroes > El JavaClonator > Teoría Java 7: ¿Cómo crear una clase en Java?




¿Cómo crear una clase en Java?



Como ya hemos comentado la clase es la que nos dice los componentes del ejemplar que vamos a crear, es decir, una clase contiene los atributos y los métodos que conformarán el ejemplar o instancia. De este modo, en el momento de crear una clase en Java, debemos especificar el tipo y el número (como mínimo) de los atributos y, adicionalmente, debemos especificar (si existen) los métodos o funciones, el tipo de datos que devolverán, así como el nombre y los parámetros que reciben estos métodos.




Veamos la estructura básica de una clase Java y luego unos cuantos ejemplos.




 



Estructura básica de una clase en Java



// We assing a name to our new class




public class NewClass {




    // Class attributes




    private String attribute1;




    private int attribute2;




    private float attribute3;




    // Class constructor with the same name as the class




    public NewClass (){}




    // Class methods




    public void method1 () {




       // Void method




    }




    public String method2 () {




        return "final result";




    }




}




En el ejemplo anterior hemos creado una clase Java llamada "NewClass" la que tiene un total de tres atributos (todos ellos privados) y son de tipo String, int y float respectivamente. Adicionalmente esta clase tiene un constructor (que siempre, por norma, debe tener el mismo nombre de la clase) el qual no recibe ningún parámetro (aunque puede recibir todos los parámetros que nosotros queramos). Vemos también que la clase tiene un método llamado "method1" que no devuelve ningún valor (es de tipo void) y otro método llamado "method2" que devuelve una cadena de caracteres (pues es de tipo String) con el valor "final result ".




Hay que hacer notar que una clase Java puede tener o no métodos y atributos.




 



Una clase completa en Java



package myClasses; // A package is declared




public class Animal {




    private String race;




    private String name;




    private int age;




    public Animal ( String newName ) {




        name = newName; //A new name is declared




    }




    // Method to get the aninmal's age




    public int getAge () {




        return age;




    }




    // Method to set the animal's age




    public void setAge ( int newAge ) {




        age = newAge;




    }




    // Method to get the animal's name




    public String getName () {




        return name;




    }




}




La clase Java que hemos creado para este ejemplo tiene como nombre "Animal" y hemos especificado que pertenece al paquete "MyClasses". Además, posee los atributos race, name y age. Tenemos un constructor que recibe un nombre y lo asigna al animal y tres métodos encargados de obtener y establecer la edad del animal, y un método para obtener el nombre.

---

## Teoría Java 9: ​​Constructor VS Mutador (siete)
- **URL:** https://fun.codelearn.es/theory#course_65_teor_a_java_9_constructor_vs_mutador_siete
- **Guardado:** 2026-12-17 12:36:24 UTC

El retorno de los héroes > El JavaClonator > Teoría Java 8: Objetos en Java




Objetos en Java



Seguidamente vamos a aprender cómo crear objetos en Java. Por eso hablaremos brevemente de la utilidad y funcionamiento de los constructores y sobre cómo usar los métodos.




 



Cómo crear objetos en Java



En el momento de crear objetos Java, debemos tener claras dos cosas:





El nombre de la clase para la que vamos a crear el objeto.


El constructor que esta clase utiliza (concretamente, si este constructor recibe o no parámetros).





Para crear objetos Java el lenguaje nos proporciona el comando new. Con este comando le decimos a Java que vamos a crear un nuevo objeto de una clase específica y le enviamos los parámetro (en caso de ser necesario) según el constructor.




Veamos un ejemplo: vamos a crear un objeto (o también llamado una instancia) en Java para la clase que hemos creado al principio llamada NewClass. Esta clase tiene un constructor que no recibe parámetros, por tanto no es necesario enviar ningún tipo de valor al momento de crear el objeto:




NewClass myObject; // We declar a variable of the type of the class




myObject = new NewClass (); // Here we have already created a NewClass object




Otra forma de hacer esta creación y que también es válida es la siguiente:




NewClass myObject = new NewClass (); // We declare and create the object in a single line




Vamos a ver otro ejemplo. Vamos a crear un objeto (o instancia) para la clase Animal que también hemos visto anteriormente. En esta ocasión, si lo recordáis, el constructor recibe un parámetro (nombre del animal) y la clase tiene tres métodos de los que haremos uso en este ejemplo:




import myClasses.Animal; // We import the class Animal to be able to use it




public class Example {




    public static void main ( String[] args ) {




        // We create an animal whose name will be Falcon




        Animal myAnimal = new Animal ( "Falcon" );




        // We establish 3 years old for the Falcon animal




        myAnimal.setAge ( 3 );




       // We show the Falcon name on screen




       System.out.println ( "The name is: " + myAnimal.getName () );




       // We show the Falcon age on screen




       System.out.println ( " and it is " + myAnimal.getAge () + " years old" );




       // This code should show: "The name is Falcon and it is 3 years old"




    }




}

---

## Teoría Java 10: Uso de paquetes en Java (packages)
- **URL:** https://fun.codelearn.es/theory#course_65_teor_a_java_10_uso_de_paquetes_en_java_packages
- **Guardado:** 2026-12-17 12:36:24 UTC

El retorno de los héroes > El JavaClonator > Teoría Java 8: Objetos en Java
            
            
              
                
  
  
  
  
  
    
  Objetos en Java
Seguidamente vamos a aprender cómo crear objetos en Java. Por eso hablaremos brevemente de la utilidad y funcionamiento de los constructores y sobre cómo usar los métodos.
 
Cómo crear objetos en Java
En el momento de crear objetos Java, debemos tener claras dos cosas:

El nombre de la clase para la que vamos a crear el objeto.
El constructor que esta clase utiliza (concretamente, si este constructor recibe o no parámetros).

Para crear objetos Java el lenguaje nos proporciona el comando new. Con este comando le decimos a Java que vamos a crear un nuevo objeto de una clase específica y le enviamos los parámetro (en caso de ser necesario) según el constructor.
Veamos un ejemplo: vamos a crear un objeto (o también llamado una instancia) en Java para la clase que hemos creado al principio llamada NewClass. Esta clase tiene un constructor que no recibe parámetros, por tanto no es necesario enviar ningún tipo de valor al momento de crear el objeto:
NewClass myObject; // We declar a variable of the type of the class
myObject = new NewClass (); // Here we have already created a NewClass object
Otra forma de hacer esta creación y que también es válida es la siguiente:
NewClass myObject = new NewClass (); // We declare and create the object in a single line
Vamos a ver otro ejemplo. Vamos a crear un objeto (o instancia) para la clase Animal que también hemos visto anteriormente. En esta ocasión, si lo recordáis, el constructor recibe un parámetro (nombre del animal) y la clase tiene tres métodos de los que haremos uso en este ejemplo:
import myClasses.Animal; // We import the class Animal to be able to use it
public class Example {
    public static void main ( String[] args ) {
        // We create an animal whose name will be Falcon
        Animal myAnimal = new Animal ( "Falcon" );
        // We establish 3 years old for the Falcon animal
        myAnimal.setAge ( 3 );
       // We show the Falcon name on screen
       System.out.println ( "The name is: " + myAnimal.getName () );
       // We show the Falcon age on screen
       System.out.println ( " and it is " + myAnimal.getAge () + " years old" );
       // This code should show: "The name is Falcon and it is 3 years old"
    }
}

---

## Teoría Java 11: Uso de librerías en Java
- **URL:** https://fun.codelearn.es/theory#course_65_teor_a_java_11_uso_de_librer_as_en_java
- **Guardado:** 2026-12-17 12:36:24 UTC

El retorno de los héroes > El JavaClonator > Teoría Java 9: ​​Constructor VS Mutador (siete)




Constructor VS Mutador (set)



En programación se conoce como método set al encargado de establecer un valor para un atributo según un parámetro recibido (como el método setAge (...) que hemos visto en ejemplos anteriores). Es habitual que, por cada atributo de una clase exista un método set que permita cambiar el valor.




De igual forma que existen métodos para cambiar los valores de los atributos (también llamados setters), existen métodos para obtener el valor de un atributo correspondiente. Estos métodos se llaman getters, pues siempre empiezan por la palabra get.




Una pregunta que nos puede surgir es si debemos usar un constructor con parámetros o los métodos set de los atributos para establecer los valores de los atributos de un objeto. En realidad es el mismo en cuanto a resultados.




Veamos un ejemplo usando un constructor:




public class Example {




    private int attribute1;




    private int attribute2;




    private String attribute3;




    // We declare a constructor




    public Example ( int attr1, int attr2, String attr3 ) {




        attribute1 = attr1;




        attribute2 = attr2;




        attribute3 = attr3;




    }




    public static void main ( String[] args ) {




        Example ex = new Example ( 5, 10, "x" ); // We create an object passing parameters to the constructor




        System.out.println ( ex.attribute1 + ", " + ex.attribute2 + ", " + ex.attribute3 ); // We show the value of the attributes




        // A '5, 10, x' is displayed




    }




}




Ahora veamos un ejemplo similar, pero usando los métodos set para establecer los valores de los atributos:




public class Example {




    private int attribute1;




    private int attribute2;




    private String attribute3;




    public void setAttribute1 ( int attr1 ) {




        attribute1 = attr1;




    }




    public void setAttribute2 ( int attr2 ) {




        attribute2 = attr2;




    }




    public void setAttribute3 ( String attr3 ) {




        attribute3 = attr3;




    }




    public static void main ( String[] args ) {




        Example ex1 = new Example (); // We create an object with a void constructor




        Example ex2 = new Example (); // We create an object with a void constructor




        // We establish the values of the attributes using the setter methods




        ex1.setAttribute1 ( 5 );




        ex1.setAttribute2 ( 10 );




        ex1.setAttribute3 ( "x" );




        // We establish the values of the attributes by accesing them directly, without using the setter methods




        ex2.attribute1 = 7;




        ex2.attribute2 = 11;




        ex2.attribute3 = "y";




        System.out.println ( ex1.attribute1 + ", " + ex1.attribute2 + ", " + ex1.attribute3 ); // We show the values of the attributes of the ex1 object




        // '5, 10, x' is displayed




        System.out.println ( ex2.attribute1 + ", " + ex2.attribute2 + ", " + ex2.attribute3 ); // We show the values of the attributes of the ex2 object




        // '7, 11, y' is displayed




    }




}




Como se puede ver, ambos ejemplos nos permiten llegar al mismo resultado. No obstante, en el segundo ejemplo podemos ver como el número de líneas ha aumentado considerablemente y ha sido más pesado de programar.




En todo caso siempre es buena práctica declarar los métodos set y get para cada atributo, pues si en algún momento de nuestro programa necesitamos conocer o modificar el valor de un atributo, lo tendremos que hacer usando estos métodos.




NOTA: En el ejemplo 2, se puede observar que se ha hecho uso de los métodos get para el objeto ex1 mientras que para el objeto ex2 se han utilizado asignaciones directas. Esto lo hemos podido hacer debido a que los atributos son privados y los estamos accediendo desde la propia clase. Si se hubiera querido acceder a ellos desde otra clase debería haberse realizado obligatoriamente usando los métodos get y set correspondientes. Es por este motivo que se recomienda siempre definirlos (usen o no).

---

## Teoría Java 12: Importante clases de Java
- **URL:** https://fun.codelearn.es/theory#course_65_teor_a_java_12_importante_clases_de_java
- **Guardado:** 2026-12-17 12:36:24 UTC

El retorno de los héroes > La Caja Negra... > Teoría Java 11: Uso de librerías en Java




Uso de librerías en Java



En Java y en varios lenguajes de programación más, existe el concepto de librerías.




Una librería en Java se puede entender como un conjunto de clases, que tienen una serie de métodos y atributos. Lo realmente interesante de estas librerías para Java es que facilitan muchas operaciones. De una forma más completa, laslibrerías en Java nos permiten reutilizar código, es decir, podemos hacer uso de los métodos, clases y atributos que componen la librería evitando así que tener que implementar nosotros mismos estas funcionalidades.




Imaginemos cómo hacer un código para conseguir que nuestra aplicación imprima algo por pantalla o para conseguir que nuestra aplicación pueda hacer uso de listas dinámicas con cualquier tipo de datos. Utilizando las librerías, el hecho de imprimir por pantalla se convierte en escribir simplemente




System.out.print("Text to display");




Y podemos hacer uso de ArrayList para tener listas dinámicas sin tener que programar nosotros desde 0.




Por ejemplo, la clase System que hemos mostrado anteriormente forma parte de la librería java.lang (esta es una librería estándar de Java y no es necesario importarla). De igual forma, no podríamos usar ArrayList sin tener la librería java.util.




Lo más interesante de las librerías en Java es que nosotros también podemos crearlas y utilizarlas en nuestros proyectos. Básicamente un paquete Java puede ser una librería, sin una librería completa puede estar conformada por muchos más paquetes.




Dicho de otro modo una librería es una colección de paquetes y un paquete es una colección de clases e interfaces.




 



Importar librerías propias en Java



Usar librerías (tanto propias como externas) es bastante fácil. Básicamente lo único que debemos saber es que hay que usar la palabra clave import seguida de la "ruta" del paquete o clase que queremos añadir al proyecto. Cabe destacar que el import permite agregar a nuestro proyecto una o varias clases (paquetes) según lo necesitamos. Para entenderlo mejor retomaremos los ejemplos vistos anteriormente en la ficha de teoría sobre paquetes.




Supongamos que en nuestro proyecto hemos creado cuatro clases diferentes en paquetes diferente (las clases "Class1", "Class2", "Class3" y "Class4" vistas anteriormente) con la estructura antes mencionada.




Ahora supongamos también que necesitamos importar estas clases en el interior de otra clase con el fin de usarlas. Para hacerlo Java nos proporciona el comando import. La importación de librerías siempre debe ir después de la declaración del paquete (si la clase no tiene ninguna declaración de paquete, entonces los imports serán las primeras líneas del archivo).




 



Ejemplo 1



package package.mypackage;




import package2.anotherpackage.*;




class Example1 {}




En este código básicamente estamos diciendo que la clase contenida en el archivo Java estará en el paquete "/package/mypackage", es decir, la ruta de acceso a esta clase en nuestro proyecto. En la siguiente línea hemos realizado la importación de un paquete. Mediante el "*" hemos indicado en Java que queremos importar todas las clases pertenecientes a este paquete (pueden ser una o más).



Ejemplo 2



package package.mypackage;




import package3.anotherpackage2.MyClass;




class Example2 {}




En este código hemos usado el mismo paquete para la clase que en el código anterior, pero hay una pequeña diferencia en el momento de realizar el import. En esta ocasión hemos importado una clase directamente (MyClass), es decir, como no usamos el asterisco ( "*") no importamos todas las clases pertenecientes al paquete "package3.anotherpackage2", sino que sólo hemos importado la clase de nombre MyClass.



Ejemplo 3



import package.mypackage.*;




class Example3 {}




En este código se puede ver que no hemos declarado ningún paquete para nuestra clase y que, únicamente, hemos realizado el import. No obstante, hay que fijarse que el import hace uso del asterisco ( "*"), lo que significa que hemos importado TODAS las clases que contenga el paquete "package.mypackage", que es el paquete al que pertenecen las clases del ejemplo 1 y 2, esto quiere decir que dentro de la clase Example3 podemos utilizar las clases Example1 y Example2.

---

## Subteoría Java 1: Salida de datos
- **URL:** https://fun.codelearn.es/theory#course_65_subteor_a_java_1_salida_de_datos
- **Guardado:** 2026-12-17 12:36:24 UTC

El retorno de los héroes > La Caja Negra... > Teoría Java 12: Importante clases de Java




Importando clases de Java



Importar clases propias de Java es prácticamente igual que importar clases de nuestros propios paquetes. Sin embargo, ¿cuáles son estas clases? ¿Cómo podemos conocerlas? ¿A qué paquete pertenecen?




Java está conformado por una enorme cantidad de clases y paquetes. Es imposible conocerlo todo pero si que es interesante conocer las más comunes y las más útiles.




Para encontrarlas sólo tenemos que buscar la API de Java. Por ejemplo, puedes ver la API de la versión 7 de Java en el siguiente enlace:




https://docs.oracle.com/javase/7/docs/api/




Aquí podrás encontrar todas las clases que componen el lenguaje, el paquete al que pertenecen, los métodos que poseen, los atributos y una breve explicación de cada uno de estos.




Si observamos esta documentación veremos que existe una clase llamada ArrayList. Esta pertenece al paquete java.util. Esto quiere decir que para importar la tendremos que usar esta dirección:




import java.util.ArrayList;




class Example4 {}




En este ejemplo hemos importado la clase ArrayList y podemos utilizar sus componentes, siempre y cuando éstos sean públicos (más adelante hablaremos más de esto). Existe otra manera de hacer esto que veremos en el siguiente ejemplo, pero tiene algunos inconvenientes:




import java.util.*;




class Example5 {}




Aquí hemos importado TODAS las clases pertenecientes al paquete "java.util", el cual incluye la clase ArrayList y, por tanto, funciona y es válido. Sin embargo esto es bastante ineficiente pues estamos importando todas las clases (que son aproximadamente 50) y que seguramente no usaremos, con lo cual nuestro programa ocupará más espacio del necesario realmente.




Veamos ahora otro ejemplo de importación donde aparecen dos imports que usaremos con mucha frecuencia en nuestros programas:




import java.io.* // Importing classes for INPUT and OUTPUT




import java.math.* // Useful classes for operations and mathematical values




class Example6 {}




Como se puede ver, existen muchas librerías muy útiles y es bastante sencillo hacer uso de las mismas cuando sea necesario y así ahorrarnos mucho tiempo, trabajo y esfuerzo.

---

## Subteoría Java 2: Entrada de datos
- **URL:** https://fun.codelearn.es/theory#course_65_subteor_a_java_2_entrada_de_datos
- **Guardado:** 2026-12-17 12:36:24 UTC

El retorno de los héroes > La Caja Negra... > Teoría Java 12: Importante clases de Java
            
            
              
                
  
  
  
  
  
    
  Importando clases de Java
Importar clases propias de Java es prácticamente igual que importar clases de nuestros propios paquetes. Sin embargo, ¿cuáles son estas clases? ¿Cómo podemos conocerlas? ¿A qué paquete pertenecen?
Java está conformado por una enorme cantidad de clases y paquetes. Es imposible conocerlo todo pero si que es interesante conocer las más comunes y las más útiles.
Para encontrarlas sólo tenemos que buscar la API de Java. Por ejemplo, puedes ver la API de la versión 7 de Java en el siguiente enlace:
https://docs.oracle.com/javase/7/docs/api/
Aquí podrás encontrar todas las clases que componen el lenguaje, el paquete al que pertenecen, los métodos que poseen, los atributos y una breve explicación de cada uno de estos.
Si observamos esta documentación veremos que existe una clase llamada ArrayList. Esta pertenece al paquete java.util. Esto quiere decir que para importar la tendremos que usar esta dirección:
import java.util.ArrayList;
class Example4 {}
En este ejemplo hemos importado la clase ArrayList y podemos utilizar sus componentes, siempre y cuando éstos sean públicos (más adelante hablaremos más de esto). Existe otra manera de hacer esto que veremos en el siguiente ejemplo, pero tiene algunos inconvenientes:
import java.util.*;
class Example5 {}
Aquí hemos importado TODAS las clases pertenecientes al paquete "java.util", el cual incluye la clase ArrayList y, por tanto, funciona y es válido. Sin embargo esto es bastante ineficiente pues estamos importando todas las clases (que son aproximadamente 50) y que seguramente no usaremos, con lo cual nuestro programa ocupará más espacio del necesario realmente.
Veamos ahora otro ejemplo de importación donde aparecen dos imports que usaremos con mucha frecuencia en nuestros programas:
import java.io.* // Importing classes for INPUT and OUTPUT
import java.math.* // Useful classes for operations and mathematical values
class Example6 {}
Como se puede ver, existen muchas librerías muy útiles y es bastante sencillo hacer uso de las mismas cuando sea necesario y así ahorrarnos mucho tiempo, trabajo y esfuerzo.

---

## Subteoría Java 3: Condicionales a Java
- **URL:** https://fun.codelearn.es/theory#course_65_subteor_a_java_3_condicionales_a_java
- **Guardado:** 2026-12-17 12:36:24 UTC

El retorno de los héroes > La Caja Negra... > Subteoría Java 2: Entrada de datos




Entrada de datos



La entrada o lectura de datos en Java es uno de los conceptos más importantes y fundamentales en el momento de interactuar con el usuario de nuestro programa. La entrada de datos en Java, a diferencia de otros lenguajes de programación es un poco más complicada y existen diferentes formas de hacerlo.




Nosotros veremos sólo dos: la primera usando las clases BufferedReader y InputStreamReader, y la segunda con la clase Scanner.




 



Lectura de datos por teclado con BufferedReader y InputStreamReader



Vamos a ver cómo leer números y texto y las particularidades al usar estas clases. De entrada, hay que importar las clases desde la llibreriia java.io:




import java.io.BufferedReader;




import java.io.IOException;




import java.io.InputStreamReader;




public class JavaInput {




    public static void main ( String[] args ) throws IOException {




        // The use of readLine () forces to declarate IOException (Input/Output Exception)




        // Let's declarate the input reader





        BufferedReader br = new BufferedReader ( new InputStreamReader ( System.in ) );




        System.out.println ( "Please insert your name: " );




        // We read the user's name using readLine () and store it in a String variable





        String name = br.readLine (); 




        System.out.println ( "Welcome " + name + ". Please, insert your age: " );




        String input = br.readLine ();




        // We will store the input (the users age) in a variable




        // Note that readLine ALWAYS returns a String, because it has no method to read integers ...





        // So we have to use a type conversion method (we use Integer.parseInt).




        int age = Integer.parseInt ( input );




        // It will only work if the user types a number; if the user types another data, it will generate an Exception




        System.out.println ( "Thank you " + name + ". 10 years from now you will be " + (age + 10) + " years old." );




    }




}




Como se puede ver en este ejemplo, ha sido bastante simple obtener la entrada del usuario y almacenarla en una variable. El único "problema" es que BufferedReader únicamente tiene el método readLine() para leer la entrada, y esta siempre devuelve String. Por lo tanto, para obtener un número debemos leerlo primero como String y luego aplicarle una conversión de tipo usando el método parseInt() de la clase Integer.

Aún así, hay que ser muy cuidadoso usando Integer.parseInt() para que si el usuario no introduce un número si no una letra, se disparará una excepción que deberá controlarse (más adelante hablaremos de esto en más detalle).




 




 



Lectura de datos por teclado usando la clase Scanner



La clase Scanner de la librería java.util, a diferencia de BufferedReader, sí dispone de un método para la lectura de números y para la lectura de texto (lo cual nos facilitará un poco el trabajo).




import java.util.Scanner;




public class JavaInput2 {




    public static void main(String[] args) {




        // We create the input reader





        Scanner sc = new Scanner(System.in);




        // We ask for a data, and will read it using nextLine() which will return a String




        System.out.println("Please, insert your name: ");




        String name = sc.nextLine();




        System.out.println("Welcome " + name + ". Please insert your age: ");




        // We will ask new data. This time we will read it using nextInt() which will return an integer




        int age = sc.nextInt();




        System.out.println("Thank you " + name + ". 10 years from now you will be " + (age + 10) + " years old.");




    }




}




Usando este código hemos podido realizar la lectura de datos del usuario muy fácilmente, pues ya no nos hemos tenido que preocuparse por el tipo de datos.




La clase dispone también de métodos para la lectura de booleanos ( nextBoolean() ), reales ( nextFloat() ), etc.

---

## Subteoría Java 4: Sentencia continue en Java
- **URL:** https://fun.codelearn.es/theory#course_65_subteor_a_java_4_sentencia_continue_en_java
- **Guardado:** 2026-12-17 12:36:24 UTC

El retorno de los héroes > La Caja Negra... > Subteoría Java 3: Condicionales a Java




Condicionales en Java



Tal y como ocurría en otros lenguajes de programación con los que ya hemos trabajado, Java dispone de varios mecanismo para hacer comprobaciones y cambiar el estado de nuestro programa. Concretamente podemos usar:





Estructura if


Estructura if - else


Estructura if - else if - else


Estructura switch





Vamos a ver un ejemplo de cada uno de ellos.



Estructura if



public class IfExample {




    public static void main ( String[] args ) {




        int num = 70;




        if ( num < 100 ) {




            System.out.println ( "Number is less than 100" );




        }




    }




}



 


Estructura if - else



public class IfElseExample {




    public static void main ( String[] args ) {




        int num = 120;




        if ( num < 50 ) {




            System.out.println ( "Number is less than 50" );




        } else {





            System.out.println ( "Number is greater than or equal 50" );




        }




    }




}



 


Estructura if - else if - else



public class IfElseIfExample {




    public static void main ( String[] args ) {




        int num = 120;




        if ( num < 50 ) {




            System.out.println ( "Number is less than 50" );




        }




        else if ( num < 100 ) {




            System.out.println ( "Number is greater than or equal 50 but less than 100" );




        }




        else {





            System.out.println ( "Number is greater than or equal 100" );




        }




    }




}




 



Estructura switch



public class SwitchExample {




    public static void main ( String[] args ) {




        int num = 2;




        switch ( num + 2 ) {




            case 1:





                System.out.println ( "Case 1: Value is: " + num );





            case 2:





                System.out.println ( "Case 2: Value is: " + num );





            case 3:





                System.out.println ( "Case 3: Value is: " + num );





            default:




                System.out.println ( "Default: Value is" + num );




        }




    }




}



 


Bucles en Java



Los bucles son estructuras de control cíclicas, es decir, nos permiten ejecutar una o varias líneas de código de forma repetitiva, pero nos proporcionan también cierto control y conocimiento sobre cada vuelta.




Existen tres tipos de bucle disponibles en Java:





Bucle while


Bucle for


Bucle do while





Los tres tipos de bucle ya los hemos visto en otros lenguajes de programación, por lo tanto, nos limitaremos a ver un ejemplo. Sólo queremos recordar que la diferencia entre el bucle while y el bucle do while consiste en que el primero se puede repetir 0 o varias veces, mientras que el segundo se repetirá, al menos 1 vez.



Bucle while



class WhileLoopExample {




    public static void main ( String[] args ) {




        int i = 10;




        while ( i > 0 ) {




            System.out.println ( i );




            i = i - 1;




        }




    }




}




 



Bucle for



 class ForLoopExample {




    public static void main ( String[] args ) {




        for ( int i = 10; i > 0; i = i - 1 ) {




            System.out.println ( "The value of i is: " + i );




        }




    }




}




 



Bucle do while



class DoWhileLoopExample {




    public static void main ( String[] args ) {




        int i = 10;




        do {




            System.out.println ( i );




            i = i - 1;




        } while ( i > 0 );




    }




}

---

## Subteoría Java 5: Funciones, métodos y procedimientos en Java
- **URL:** https://fun.codelearn.es/theory#course_65_subteor_a_java_5_funciones_m_todos_y_procedimientos_en_java
- **Guardado:** 2026-12-17 12:36:24 UTC

El retorno de los héroes > La Caja Negra... > Subteoría Java 4: Sentencia continue en Java




Sentencia continue en Java



La sentencia continue en Java se usa principalmente dentro de los bucles. Cuando se encuentra dentro de un bucle, el flujo de ejecución salta directamente a la comprobación del bucle para llevar a cabo la siguiente vuelta, saltándose la ejecución del resto de instrucciones del interior del bucle para la vuelta actual. Esto es particularmente útil cuando queremos continuar un bucle pero no queremos que el resto de instrucciones (después de la sentencia continue) del bucle se ejecuten para una vuelta en particular.




Veamos un ejemplo:




public class ContinueExample {




    public static void main ( String[] args ) {




        for ( int i = 0; i <= 6; i++ ) {




            if ( i == 4 ) {




                continue;




            }




            System.out.print ( i + " " );




        }




    }




}




La salida en ejecutar este código sería:




0 1 2 3 5 6




Como se puede observar, el valor 4 no se encuentra presente en la salida. Esto se debe a que cuando el valor de la variable i es 4, el programa se ha encontrado con la sentencia continue, la cual ha provocado que el bucle salte a la siguiente vuelta, saltándose la ejecución del resto de instrucciones para la vuelta actual (concretamente, saltándose la ejecución de la impresión por pantalla del valor 4).




 



Sentencia break en Java



La sentencia break normalmente se usa en las siguientes dos situaciones:





Usamos la sentencia break para salir instantáneamente de un bucle. Cuando el flujo de ejecución se encuentra con una sentencia break dentro de un bucle, el flujo sale del bucle directamente y la repetición se detiene. Se usa conjuntamente con la estructura if dentro de un bucle, con el fin de detener éste cuando ocurre una condición particular. Es interesante hacer notar que cuando la sentencia break se encuentra dentro de una iteración nidada (es decir, una iteración que se encuentra a su vez en el interior de otra iteración), sólo se termina la iteración más interior .


También usamos la sentencia break con la estructura switch. Generalmente, todos los casos de un switch acaban con la sentencia break para evitar que, cuando se ejecute un caso se ejecuten también todos los casos subsecuentes. Así, tan pronto se ha ejecutado uno de los casos del switch, damos por terminada la estructura entera.





Un ejemplo de uso de la sentencia break en un bucle while podría ser el siguiente:




public class BreakExample1 {




    public static void main ( String[] args ) {




        int num = 0;




        while ( num <= 100 ) {




            System.out.println ( "Value of variable is: " + num );




            if ( num == 2 ) {




                break;




            }




            num++;




        }




        System.out.println ( "Out of while loop" );




    }




}




La salida por pantalla al ejecutar este programa sería:




Value of variable is: 0




Value of variable is: 1




Value of variable is: 2




Out of while loop




Otro ejemplo de uso de break en una estructura switch podría ser:




public class BreakExample1 {




    public static void main ( String[] args ) {




        int num = 2;




        switch ( num ) {




            case 1:




                System.out.println ( "Case 1" );




                break;




            case 2:




                System.out.println ( "Case 2" );




                break;




            case 3:




                System.out.println ( "Case 3" );




                break;




            default:




                System.out.println ( "Default" );




        }




    }




}




Otro ejemplo de uso de break en una estructura switch podría ser:




Case 2

---

## Subteoría Java 6: Arrays Java
- **URL:** https://fun.codelearn.es/theory#course_65_subteor_a_java_6_arrays_java
- **Guardado:** 2026-12-17 12:36:24 UTC

El retorno de los héroes > La Caja Negra... > Subteoría Java 5: Funciones, métodos y procedimientos en Java




Funciones, métodos y procedimientos en Java



Los métodos, funciones y procedimientos son herramientas fundamentales para programar. Java nos permite crear nuestros propios métodos y usarlos de manera simple, así como nos facilita también usar los métodos de otras librerías (como por ejemplo, las que permiten realizar operaciones matemáticas, manipulación de archivos, etc.) . Sea cual sea el caso, las funciones permiten automatizar tareas que requerimos con cierta frecuencia y que, además, se pueden generalizar mediante parámetros.

A Java una función debe contener la implementación de una funcionalidad de nuestra aplicación. Esto implica que, por cada funcionalidad básica (abrir, cerrar, cargar, mover, etc.) deberíamos disponer de, al menos, una función asociada a esta, pues es muy buena idea separar cada tarea y tratarla de manera independiente .




 




 



¿Funciones, métodos o procedimientos?



Es muy frecuente entre programadores que se utilicen estos tres términos de manera indistinta. Sin embargo, poseen diferencias fundamentales:





Funciones -> son un conjunto de líneas de código (instrucciones), encapsuladas en un bloque. Normalmente reciben parámetros, los valores de los que se usan para realizar operaciones y, adicionalmente, devuelven un valor. En otras palabras, una función puede recibir parámetros o argumentos (aunque algunas no reciben nada), hacen uso de estos valores recibidos y devuelven un resultado usando la instrucción return. Es importante decir que, si no devuelven nada, entonces NO son una función. En Java las funciones usan el modificador static.


Métodos -> en Java los métodos y las funciones pueden realizar las mismas tareas, es decir, son funcionalmente idénticos, pero su diferencia radica en la forma en que hacemos uso de ellos. Un método también puede recibir valores, realizar operaciones con estos y devolver valores, sin embargo, el método debe estar asociado a un objeto SIEMPRE. Básicamente un método es una función que pertenece a un objeto o clase, mientras que una función existe por sí sola, sin necesitar de un objeto para poder ser usada.


Procedimientos -> son básicamente un conjunto de instrucciones que se ejecutan sin devolver ningún valor. Pueden también recibir parámetros para realizar su tarea. En el contexto de Java un procedimiento es básicamente una función que tiene por tipo de retorno void (lo que no nos obliga a poner la instrucción return).





 



Cómo crear un método/ función/procedimiento en Java



La sintaxis para declarar una función es muy simple:




[access] [modifier] type functionName ( [type parameter1, [type parameter2]...] ) {




    /* * Sentence block */




    return value;




}




El primer componente corresponde al modificador de acceso, que puede ser público o privado, y es opcional (si no se pone nada, se asume que es por defecto). Más adelante hablaremos de esto en más detalle.




El segundo componente es el modificador, que puede ser final o static (o ambas), y también es opcional.




Con respecto al tercer componente, hay que recordar que un método o función siempre debe devolver algo, por lo tanto es obligatorio declarar un tipo. Podemos hacer cualquier tipo simple o tipo complejo.




A continuación encontramos el nombre de la función.




Luego hay que escribir la lista de parámetros (siempre entre paréntesis).




A continuación encontraremos las instrucciones que formen parte de la función cerradas entre llaves ({}).




Finalmente, si es necesario, se deberá escribir la instrucción return acompañada por el valor resultante de la ejecución de la función.




 



Sobre los parámetros



Existen algunos detalles respecto a los parámetros de un método que hay que tener presentes:





Una función, un método o un procedimiento pueden tener una cantidad cualquiera de parámetros (desde 0 hasta tantos como queramos).


Si una función tiene más de un parámetro, cada uno debe ir separado por comas.


Los parámetros de una función también tienen un tipo y un nombre que los identifica. El tipo del parámetro puede ser cualquiera y no tiene ninguna relación con el tipo de la función.


Al recibir un parámetro nada nos obliga a usarlo en el interior del método. Sin embargo, no tiene mucho sentido pedirlo si no se utilizará.





 



Consejos sobre el return



Debemos tener en cuenta algunas cosas importantes sobre la sentencia return:





Cualquier instrucción que se encuentre después de la instrucción return NO se ejecutará. Es frecuente encontrar funciones con múltiples sentencias return dentro de condicionales, pero una vez el código ejecute una sentencia return, lo que haya después de esta no se ejecutará.


El tipo de valor que devuelve la función debe coincidir con el tipo declarado a la función. Es decir, si se declara la función de tipo int, el valor devuelto debe ser un número entero.


En el caso de los procedimientos (las funciones con tipo de retorno void), podemos usar la sentencia return pero sin ningún valor (sólo la utilizaríamos como mecanismo para terminar la ejecución de la función).





 



Ejemplo 1:



int integerMethod () {




    int sum = 5+5;




    return sum;




}




Este ejemplo es bastante sencillo. Observamos que se ha definido un método sin parámetros, por tanto, en ejecutarla siempre devolverá el mismo resultado: 10 (la suma de 5 + 5).




 



Ejemplo 2:



public String stringMethod ( int n ) {




    if ( n == 0 ) {




        return "a"; 




    }




    return "x";




}




Aquí creamos un método público de tipo String que hace uso de múltiples sentencias return (aprovechando el hecho de que cuando se ejecuten acabarán inmediatamente la ejecución de la función). De esta manera podemos asegurar que el método devolverá la cadena "a" sólo cuando el valor del parámetro n sea cero; contrario devolverá la cadena "x".




 



Ejemplo 3:



static boolean booleanMethod ( boolean n, String message ) {




    if( n ) {




        System.out.println ( message );




    }




    return n; 




}




Aquí tenemos una función (decimos función y no forma para que se ha utilizado static) que recibe dos parámetros. Uno de ellos es usado en el condicional y el otro para mostrar su valor por pantalla. En esta ocasión volvemos valores booleanos (concretamente devolvemos el propio valor pasado como parámetro).




 



Ejemplo 4:



void procedure ( int n, String name ) {




    if ( n > 0 && !name.equals ( "" ) ) {




        System.out.println ( "Hello " + name );




        return;




    }




    System.out.println ( "Bye" );




}




En este ejemplo podemos ver que para los procedimientos hay que usar el tipo void como tipo de retorno. Además, el procedimiento recibe también parámetros que utiliza para llevar a cabo su operación. Finalmente, se utiliza la sentencia return para evitar, en caso de que se cumpla la condición, de ejecutar el último print por pantalla.




 



Invocando funciones y procedimientos en Java



Ya hemos visto cómo hacer funciones en Java. Ahora pero nos falta saber cómo usarlas. El aspecto de una llamada a función en Java es el siguiente:




functionName ( [value, [value]...] );




Como se puede observar solo hace falta conocer el nombre del método, función o procedimiento y enviarle el valor de los parámetros. Aún así hay algunos detalles que hay que comentar:





El nombre de la función debe coincidir exactamente en el momento de realizar la llamada (hay que pensar que es la única manera de identificarlo).


El orden de los argumentos y el tipo deben conincidir con el orden de los parámetros y el tipo establecidos en el momento de definir la función.


Cada argumento debe ir separado por comas.


Si una función no recibe parámetros, simplemente no hay que poner nada dentro de los paréntesis (pero SIEMPRE debemos escribir los paréntesis).


Una llamada a función debe terminar en punto y coma.


El valor devuelto por un método o función puede ser asignado a una variable del mismo tipo, pero no podemos hacer esto con un procedimiento pues éste no devuelve ningún valor.


Una función puede llamar otra dentro de sí misma o, incluso, puede ser enviada como argumento para otra.





 



Ejemplos de uso de funciones



A continuación vamos a hacer unas llamadas a las funciones y procedimientos que hemos declarado anteriormente:




public class Examples {




    public static void main ( String[] args ) {




        integerMethod ();




        boolean answer = booleanMethod ( true, "hello" ); 




        procedure ( 0, "John" );




        procedure(booleanMethod ( 1, "hello" ), "John" );




    }




}




En este código podemos ver como todas las llamadas se han llevado a cabo en el interior de la función main (la función principal). Esto nos demuestra que podemos hacer uso de funciones desde otras funciones. También vemos cómo se asigna el valor devuelto por el método a la variable "answer". Finalmente, antes del return, podemos también ver que hemos usado el valor devolver por "booleanMethod" como parámetro para el procedimiento.

---

## Teoría Java 13: Tipos de datos en Java
- **URL:** https://fun.codelearn.es/theory#course_65_teor_a_java_13_tipos_de_datos_en_java
- **Guardado:** 2026-12-17 12:36:24 UTC

El retorno de los héroes > La Caja Negra... > Subteoría Java 6: Arrays Java




Arrays Java



Un array en Java es una estructura de datos que nos permite almacenar una serie de datos de un mismo tipo. El tamaño de los arrays se declara en un primer momento y no puede cambiar mientras el programa se ejecuta.




La declaración de un array en Java y su inicialización se hacen de la siguiente manera:




data_type array_name [ ];




array_name = new data_type [ size ];




Por ejemplo, podríamos declarar un array de caracteres y inicializarlo de la siguiente manera:




char charArray [ ];




charArray = new char [ 10 ];




Los arrays en Java están indexados (es decir, podemos acceder a los elementos que componen un array a través de un índice, que es un valor entero). Los elementos de un array ocupan posiciones que empiezan en cero y terminan en el número de elementos del array menos 1.




Para acceder a un elemento en concreto, usaremos el operador de acceso ( [ ] ) de la siguiente manera:




charArray [ element_index ];




Por ejemplo, para acceder al tercer elemento del array definido anteriormente y cambiar su contenido lo haríamos de la siguiente manera:




charArray [ 2 ] = 'b';




Los objetos de tipo array tienen una variable (sólo lectura) que nos permite obtener el número de elementos: length. Esta variable resulta muy útil, por ejemplo, a la hora de visitar todos los elementos de un array:




char array [ ];




array = new char [ 10 ];




for ( int i = 0; i < array.length; i++ ) {




    System.out.println ( array [ i ] );




}




 



Matrices en Java usando arrays



En Java podemos declarar arrays multidimensión (es decir, arrays que contienen arrays).




Para declarar e inicializar un array multidimensional (o también llamado matriz) lo haremos de la siguiente manera:




data_type array_name [ ] [ ];




array_name = new data_type [ size ] [ size ];




De esta forma, por ejemplo, podemos declarar una matriz de 2 x 2 dimensiones escribiendo:




int matrix [ ] [ ];




matrix = new int [ 2 ] [ 2 ];




El acceso se puede realizar encadenando accesos. Así, si quisiéramos modificar el segundo elemento del segundo subarray haríamos:




matrix [ 1 ] [ 1 ] = 23;




Hay que tener en cuenta que para mostrar el contenido de una matriz deberemos usar bucles dentro de bucles. Por ejemplo, para mostrar el contenido de una matriz de 4 x 4 haríamos:




int matrix [ ] [ ];




matrix = new int [ 4 ] [ 4 ];




for ( int i = 0; i < matrix.length; i++ ) {




    for ( int j = 0; j < matrix [ i ].length; j++ ) {




        System.out.pritnln ( matrix [ i ] [ j ] );




    }




}




 



Inicialización de arrays en Java



Existe un mecanismo para inicializar el contenido de un array y que éste adapte su tamaño al número de valores asignados. Para inicializar un array utilizaremos las claves de la siguiente manera:




data_type array_name [ ] = { element1, element2, element3, ..., elementN };




Así, por ejemplo, podríamos iniciar un array o una matriz en Java escribiendo:




char array [ ] = { 'a', 'b', 'c', 'd', 'e' }; // example of an array




int array [ ] [ ] = { { 1, 2, 3, 4 }, { 5, 6, 7, 8 }}; // example of a matrix

---

## Teoría Java 14: Tipos complejos o compuestos de datos
- **URL:** https://fun.codelearn.es/theory#course_65_teor_a_java_14_tipos_complejos_o_compuestos_de_datos
- **Guardado:** 2026-12-17 12:36:24 UTC

El retorno de los héroes > Objetivo: los Objetos > Teoría Java 13: Tipos de datos en Java




Tipos de datos en Java



El sistema de tipos y las variables en Java son muy extensos, por lo tanto, nosotros solo haremos una aproximación general.




Cuando hablamos del sistema de tipos en Java, nos estamos refiriendo a todos los tipos de datos (no solo los nativos o primitivos) que posee el lenguaje, es decir, el sistema de tipos está conformado por todos los tipos que se le pueden asignar a las diferentes variables dentro de una aplicación en Java, y estos provienen de la propia definición del lenguaje. Esto significa que nosotros no tenemos que crear el tipo, sino que Java ya lo trae incorporado para nosotros y lo podemos utilizar en cualquier momento. Estos tipos provienen de la biblioteca estándar de Java y todos podemos hacer uso de ellos.




Podemos decir, por tanto, que los tipos de datos creados por el usuario (clases) no son tipos de datos estándar, ya que los añadimos nosotros según nuestras necesidades.




 



Tipos nativos



Los tipos nativos de Java son los tipos de datos "fáciles de utilizar", es decir, no es necesario crear un objeto de manera explícita para hacer uso de ellos.




Los tipos primitivos son los tipos de datos más básicos y simples del sistema de tipos de Java y, por ello, es bastante fácil usarlos.




Java tiene un total de ocho tipos primitivos que cubren todo tipo de números (reales y enteros, cada uno de ellos con una extensión o magnitud máxima), valores lógicos (falso y verdadero) e incluye caracteres.




A continuación veremos estos tipos y sus características:





Tipo char -> Este tipo de datos permite representar caracteres aislados, es decir, dicho de manera sencilla, mediante un único char no podemos representar palabras completas sino letras individuales. Por ejemplo, la palabra "hello" estaría compuesta por un total de cinco caracteres: 'h', 'e', 'l', 'l', 'o'. Un char tiene un tamaño fijo (independientemente de la letra) de 16 bits.


Tipo boolean -> El tipo de datos boolean permite representar valores lógicos o booleanos (falso y verdadero). Una variable boolean solo puede tomar dos posibles valores: false (falso) o true (verdadero). Este tipo de variables se utilizan especialmente para evaluar condiciones en las que es necesario conocer el valor de cierta expresión condicional. Tiene un tamaño de 16 bits.


Tipo byte -> Este tipo representa números enteros pequeños (8 bits), ya que puede contener valores entre -128 y 127.


Tipo short -> El tipo short se usa para representar números enteros más grandes que byte, aunque no mucho más. Tiene un tamaño de 16 bits y sus valores varían entre -32768 y 32767.


Tipo int -> Este tipo de datos es uno de los más populares, ya que cuando pensamos que necesitamos un número entero inmediatamente colocamos este (aunque generalmente el tipo int permite almacenar valores más grandes de los que necesitamos, desperdiciando así espacio de memoria). Un int tiene un tamaño de 32 bits con signo y sus valores van desde -231 hasta 231-1.


Tipo long -> El tipo long se utiliza para representar números enteros realmente grandes, ya que sus valores van desde -263 hasta 263-1. Tiene un tamaño de 64 bits.


Tipo float -> Este tipo es útil para representar números decimales. Tienen un tamaño de 32 bits.


Tipo double -> Este es el tipo de datos numérico más grande, con el cual podemos representar casi cualquier número que necesitemos. Tiene un tamaño de 64 bits.

---

## Teoría Java 15: Declaración, creación y uso de variables en Java
- **URL:** https://fun.codelearn.es/theory#course_65_teor_a_java_15_declaraci_n_creaci_n_y_uso_de_variables_en_ja
- **Guardado:** 2026-12-17 12:36:24 UTC

El retorno de los héroes > Objetivo: los Objetos > Teoría Java 14: Tipos complejos o compuestos de datos




Tipos complejos o compuestos de datos



Como Java es un lenguaje de programación orientado a objetos, una gran cantidad de los tipos que forman su sistema de datos son tipos complejos (objetos que provienen de clases).




La librería estándar de Java está formada por cientos de clases que representan en última instancia un tipo de datos particular. Se debe resaltar que nosotros como programadores podemos crear nuestros propios tipos de datos a partir de los que componen el propio sistema de Java. No obstante, al ser tipos propios (nuestros), no forman parte del estándar de Java y por tanto, no son parte oficial del sistema de tipos del lenguaje.




Tipos de uso frecuente de la biblioteca estándar de Java




La clasee String -> Con esta clase podemos crear cadenas de caracteres. Este tipo es un poco diferente al resto de tipos complejos, pues no es necesario utilizar el comando new para crear objetos de tipo String. Tan sólo hay que poner la cadena que nos interesa entre dobles comillas (" ") y igualarla con una variable de tipo String. La clase String tiene una serie de métodos que nos permiten realizar tareas como, por ejemplo, determinar el tamaño de la cadena (entendida como el número de caracteres), determinar la posición de un carácter específico dentro de una cadena, reemplazar determinadas secciones de la cadena por otros, y muchas más. Puedes consultar la documentación oficial de Java 7 para la clase String.


La clase Scanner -> Esta clase se usa porque facilita mucho la tarea de leer la entrada de datos por teclado. Es decir, se reciben valores escritos por el usuario mediante el teclado. Para crear un objeto de tipo Scanner sí es necesario el uso del comando new y enviarle un parámetro específico al constructor. Puedes consultar la documentación oficial de Java 7 para clase Scanner.


La clasee ArrayList -> Esta clase crea una "colección" de elementos en el interior de sí misma. Es similar a un Vector o en una lista, y tiene una gran variedad de métodos y atributos que nos permiten, por ejemplo, buscar un elemento cualquiera, insertar un nuevo elemento o eliminarlo, entre otros. Puedes consultar la documentación oficial de Java 7 para la clase ArrayList.

---

## Teoría Java 16: Declaración y uso de constantes en Java
- **URL:** https://fun.codelearn.es/theory#course_65_teor_a_java_16_declaraci_n_y_uso_de_constantes_en_java
- **Guardado:** 2026-12-17 12:36:24 UTC

El retorno de los héroes > Objetivo: los Objetos > Teoría Java 15: Declaración, creación y uso de variables en Java




Declaración, creación y uso de variables en Java



Declarar variables en Java consiste básicamente en definir un tipo de datos (ya sea nativo o complejo), un nombre para la variable y, de manera opcional, podemos inicializar la variable con un valor en la misma línea.




La sintaxis para declarar variables en Java varía dependiendo de la naturaleza del tipo de datos, es decir, depende de si estamos tratando con un tipo nativo o con un tipo complejo (una clase).




Declaración de variables de tipo primitivo



Existen ocho tipos distintos de tipos de datos primitivos en Java, y la sintaxis para declarar variables es muy sencilla.




Veamos pues tres formas diferentes de declarar e inicializar variable de tipos primitivos en Java:




// Variable declaration




type variableName;




// We assign a COMPATIBLE value to the variable




variableName = value;




// We declare the variable and we assigna a value at the same time




type variableName = value;




Acabamos de ver una forma genérica de declarar variables en Java, sin embargo este mecanismo sólo sirve para tipos primitivos (y los String) y varía un poco para los tipos complejos.




 



Declaración de variables de tipo complejo en Java



Existe una gran cantidad de tipos complejos en la librería estándar de Java y la sintaxis para crear cadascuno de ellos es similar pero varía dependiendo del constructor de cada tipo de datos.




// Variable declaration




complexType variableName;




// We initialize the variable through the constructor




variableName = new complexType(parameter);




// We declare the variable and we assign a value at the same time




complexType variableName = new complexType(parameter);




Con esto, ya tenemos claro como declarar variables de tipo complejo en Java. En el momento en que creamos una variable el tipo de la cual es complejo, esta variable se convierte en lo que se conoce como objeto es decir, que si creamos una variable de tipo ArrayList tendremos realmente un objeto de tipo ArrayList.



 


Ejemplos de declaración de variables y tipos en Java


Ejemplos de variables con tipos primitivos



// Declaration of a char type variable




char myChar = 'a'; // char values must be always between simple ' '




// Declaration of a boolean type variable




boolean myBool = true;




// Declaration of a byte type variable




byte myByte = 58; // It must not exceed 128




// Declaration of a short type variable




short myShort = 500;




// Declaration of an int type variable




int myint = 245474;




// Declaration of a float type variable




float myFloat = 2436.2456f; // We use an f to mark it as a float value




// Declaration of a double type variable




double myDouble = 2436.2456;




 



Ejemplos de variables con tipos complejos



// Declaration of a String type variable




String myString = "text to show"; // Strings must be between double quotes " "




// Declaration of an ArrayList type variable




ArrayList myArray = new ArrayList(); // The ArrayList constructor does not need any parameter




// Declaration of a Scanner type variable




Scanner myScanner = new Scanner(System.in); // The Scanner constructor must recive as a parameter the System input

---

## Teoría Java 17: Modificadores de acceso (I)
- **URL:** https://fun.codelearn.es/theory#course_65_teor_a_java_17_modificadores_de_acceso_i
- **Guardado:** 2026-12-17 12:36:24 UTC

El retorno de los héroes > Objetivo: los Objetos > Teoría Java 16: Declaración y uso de constantes en Java




Declaración y uso de constantes a Java



Las constantes son útiles para datos o atributos para los cuales el valor no tiene porque cambiar. Por ejemplo, el número de documento de identidad de una persona o la fecha de nacimiento no tienen que cambiar, por tanto, podrían ser atributos de tipo constante.




 



Constantes en Java



La palabra clave que Java reserva para definir constantes es la palabra "final". En Java es muy sencillo definir constantes pues sólo hace falta poner el modificador final antes de la declaración del tipo.




Al definir un dato como constante le podemos asignar un valor (inicializarlo) y después ya no será posible cambiarlo.



final type nameVariable = value;



Como se puede apreciar la sintaxis es bastante sencilla. No obstante, se debe tener en cuenta algunas cosas: cuando queremos declarar un dato cualquiera como final, debemos asignarle inmediatamente un valor, es decir, debemos inicializarlo inmediatamente, sino nuestro código no compilará.




 



Atributos constantes en Java



public class Constants {




    private final String attribConstant; // It has not been initialized




    //Constructor




    Constants ( String value ) {




        // We initialize the attribute here




        attribConstant = value;




    }




}




En este código podemos ver que, en el caso de los atributos de una clase no es necesario inicializar este atributo una vez lo declaramos. No obstante, si no lo hacemos en la declaración lo tendremos que hacer en el constructor.




 



Métodos y clases final



El modificador final también se puede usar en las clases y los métodos, de manera similar a como se hace con los datos y los atributos. Sin embargo, el significado en este caso es un poco diferente.



 


Clases Final



Una clase final es una clase que no puede ser extendida, es decir, ninguna otra clase puede ser descendiente de ésta (será pues una clase única y que no tendrá herencia o herederos). Por ejemplo, declaramos una clase "Mother" que será final:




// We declarate the class as final




public final class ClassMother {




    // Class attributes




    private int attribute1;




    private String attribute2;




    // Class methods




    public void method1 () {




        System.out.print ( "Hello" );




    }




}




Si intentamos declarar una nueva clase de nombre "Daughter" que extenderá la clase "Mother" obtendremos un error de compilación y no podremos ejecutar nuestro código.




// We declarate a new class that extends the "Mother" class




// This will generate a compilation error




public class ClassDaughter extends ClassMother {




    // Class attributes




    private int attribute1;




    private String attribute2;




    // Class methods




    public void method1 () {




        System.out.print ( "Hello" );




    }




}



 


Métodos Final



Un método final no puede ser redefinido por una clase hija. Esto significa que definimos un método en una clase X y, después, la clase Y es descendiente de la clase X, entonces la clase Y no podrá cambiar la definición de este método, pues es de tipo final. Por ejemplo, si declaramos una clase "Mother" que tendrá un método final, esto quiere decir que este método no podrá ser redefinido:




// We declarate a new class with a final method




public class ClassMother {




    // Class attributes




    private int attribute1;




    private String attribute2;




    // Final method of the class




    public final void method1 () {




        System.out.print ( "Hello" );




    }




}




Declaramos una clase "Daughter" que extenderá la clase "Mother" sin problemas e intentará redefinir el method1. Esto generará un error de compilación y no podremos ejecutar nuestro código.




// We declarate a new class that extends the "Mother" class




// This will generate a compilation error




public class ClassDaughter extends ClassMother {




    // Class attributes




    private int attribute1;




    private String attribute2;




    // Class methods




    public void method1 () {




        System.out.print ( "Bye" );




    }




    // This will generate an error, because we can not redefine a final method




    final public int method1 ( int value ) {




        return value;




    }




    // This is NOT an error, because we are NOT redefining the method, instead we are overloading it




}




En el ejemplo anterior acabamos de ver como hemos intentado redefinir el método de la clase "Mother" y esto generaría un error, pues method1 es final.




Sin embargo, también hemos visto que se ha llevado a cabo una sobrecarga de un método (method overloading) y esto no generaría error. Cuando sobrecargamos un método estamos cambiando la "firma" del método (cabe fijarse que en la sobrecarga aparece un parámetro que el método final de la clase "Mother" no tenía) y esto lo podemos hacer independientemente de si el método es final o no . En cambio, redefinir el método es intentar que la clase "Daughter" tenga el mismo método exactamente, pero que haga algo diferente.

---

## Teoría Java 18: Modificadores de acceso (II)
- **URL:** https://fun.codelearn.es/theory#course_65_teor_a_java_18_modificadores_de_acceso_ii
- **Guardado:** 2026-12-17 12:36:24 UTC

El retorno de los héroes > Objetivo: los Objetos > Teoría Java 17: Modificadores de acceso (I)




Modificadores de acceso (I)



Los modificadores de acceso nos introducen a un concepto del que hemos hablado un poco anteriormente: el encapsulamiento. El encapsulamiento quiere controlar el acceso a los datos que forman un objeto o instancia. De este modo podríamos decir que una clase (y por extensión sus objetos) que usa modificadores de acceso son objetos encapsulados.




Los modificadores de acceso permiten dar un mayor nivel de seguridad en nuestras aplicaciones restringiendo el acceso a diferentes atributos, métodos, constructores, etc. asegurándonos de que el usuario debe seguir "un mecanismo" especificado por nosotros para acceder a la información.




Es muy posible que nuestras aplicaciones sean usadas por otros programadores o usuarios con un cierto nivel de experiencia; haciendo uso de los modificadores de acceso, por ejemplo, podremos asegurarnos de que un valor no será modificado incorrectamente por parte de otro programador o usuario.




 



Modificador de acceso private



El modificador private en Java es el más restrictivo de todos. Básicamente, cualquier elemento de una clase que sea privado puede ser accedido SÓLO por la misma clase. Es decir, si por ejemplo un atributo es privado sólo puede ser accedido por los métodos o constructores de la misma clase. Ninguna otra clase (sin importar la relación que tenga) podrá acceder a un atributo private.




package aap.example1;




public class Example1 {




    // This attribute is private




    private int attribute1;




    // This private attribute will count the number of modifications of attribute1




    private int counter = 0;




    // When we have private attributes, we write get and set methods to allow the access ...




    //... to the attributes from outside the class




    public void setAttribute1 ( int value ) {




        counter++;




        attribute1 = value;




        // We set the value of the attribute




    }




    public int getAttribute1 () {




        return attribute1;




        // We return the current value of attribute1




    }




    // Get method for the counter attribute




    public int getCounter () {




        return counter;




    }




    // Note that we don't have a set method for the counter because we are not interested in having it change




}




En este ejemplo podemos observar que tenemos un atributo privado al que sólo se puede acceder mediante los métodos get y set que hemos definido. Hay que remarcar que estos métodos son públicos y, por tanto, cualquiera puede acceder. Lo realmente interesante con los métodos get y set es que proporcionan un mecanismo de acceso desde fuera la clase a los atributos, pero como son métodos propios de la clase éstos no tienen ningún problema en acceder a los atributos privados.

---

## Teoría Java 19: Modificadores de acceso (III)
- **URL:** https://fun.codelearn.es/theory#course_65_teor_a_java_19_modificadores_de_acceso_iii
- **Guardado:** 2026-12-17 12:36:24 UTC

El retorno de los héroes > Objetivo: los Objetos > Teoría Java 18: Modificadores de acceso (II)




Modificadores de acceso (II)


El modificador por defecto (default)



Java nos da la opción de no usar un modificador de acceso y, al no hacerlo, el elemento tendrá un acceso conocido como default.




Este acceso permite que, tanto la propia clase como las clases del mismo paquete, accedan a los componentes default (y de ahí la importancia de declarar siempre un paquete para nuestras clases).




package aap.example2;




public class Example2 {




   // This is a private attribute




    private static int attribute1;




    // This is an attribute with default access




    static int counter = 0;




    public static void setAttribute1 ( int value ) {




        // Counting the number of changes of attribute1




        counter++;




        attribute1 = value;




    }




    public static int getAttribute1 () {




        return attribute1;




    }




}




package aap.example2;




public class Example2_1 {




    public static int getCounter () {




        // We access directly to the attribute of another class of the package




        return Example2.counter;




    }




}

---

## Teoría Java 20: Modificadores de acceso (IV)
- **URL:** https://fun.codelearn.es/theory#course_65_teor_a_java_20_modificadores_de_acceso_iv
- **Guardado:** 2026-12-17 12:36:24 UTC

El retorno de los héroes > Objetivo: los Objetos > Teoría Java 19: Modificadores de acceso (III)




Modificadores de acceso (III)


El modificador de acceso protected



El modificador de acceso protected nos permite el acceso a los componentes con este modifcador desde la misma clase, desde clases del mismo paquete y clases que heredó de ésta (incluso en diferentes paquetes).




Veamos un ejemplo:




package aap.example3;




public class Example3 {




   // Protected attribute




    protected static int attribute1;




    // Private attribute




    private static int attribute2;




    // Default attribute




    int attribute3;




    public static int getAttribute2 () {




       return attribute2;




    }




package aap.example3_1;




import aap.example3.example3;




// It is necessary to import the class of example3




public class Example3_1 extends Example3 {




    public static void main ( String[] args ) {




       // The next two lines will cause an error, because attribut2 is private and attribute3 is default




       // System.out.println ( attribute2 );




       // System.out.println ( attribute3 );




       // Next line will work because we have access to attribute1




       System.out.println ( attribute1 );




    }




}

---

## Teoría Java 21: Más sobre clases y objetos
- **URL:** https://fun.codelearn.es/theory#course_65_teor_a_java_21_m_s_sobre_clases_y_objetos
- **Guardado:** 2026-12-17 12:36:24 UTC

El retorno de los héroes > Objetivo: los Objetos > Teoría Java 20: Modificadores de acceso (IV)




Modificadores de acceso (IV)


Modificador public



El modifcador de acceso public es el más permisivo de todos. Básicamente public es lo contrario a private en todos los aspectos. Esto significa que si un componente de una clase es público tendremos acceso a él desde cualquier clase o instancia, sin importar el paquete o procedencia de la misma.




package aap.example4;




public class Example4 {




    // Public attribute




    public static int attribute1;




    public static void method1 () {




       System.out.println ( "Public method" );




    }




}




package external.package;




// We import the class from the example4




import aap.example4.Example4;




public class ExternalClass {




    public static void main ( String[] args ) {




       // We have direct access to the public attribute




       System.out.println ( Example4.attribute1 );




       // We have direct access to the public method




       Example4.method1 ();




    }




}

---

## Teoría Java 22: Constructores (I)
- **URL:** https://fun.codelearn.es/theory#course_65_teor_a_java_22_constructores_i
- **Guardado:** 2026-12-17 12:36:24 UTC

El retorno de los héroes > La Clase Karel > Teoría Java 21: Más sobre clases y objetos




Más sobre clases y objetos



Un objeto es un conjunto de datos y sus comportamientos (a menudo también conocidos como métodos).




Los objetos tienen dos características: tienen estados (states) y comportamientos (behaviours). Veamos algunos ejemplos al respecto:




Ejemplo 1:




Objeto: Casa




Estados: Dirección, Color, Superficie




Comportamientos: Abrir puerta, Cerrar puerta




Ahora, si tuviéramos que escribir una clase basada en los estados y comportamientos que hemos especificado, veríamos que los estados se representan mediante atributos de clase y los comportamientos como métodos de clase:




class House {




    String address,




    String color;




    double area;




    void openDoor () {




        // Sentences




    }




    void closeDoor () {




        // Sentences




    }




    ...




}




 




Ejemplo 2:




Objeto: Coche




Estados: Color, Marca, Modelo, Peso




Comportamientos: Frenar, Acelerar, Aminorar, Cambio de marcha




 



Características de los Objetos



Todos los objetos tienen una serie de características compartidas:





Abstracción -> es el proceso por el que mostramos al usuario sólo la información "relevante" y "escondemos" los detalles innecesarios de un objeto.


Encapsulamiento -> significa unir el estado del objeto (los atributos) y sus comportamientos (métodos). Cuando creamos una clase, estamos encapsulando.


Paso de mensajes -> un objeto por si solo no es demasiado útil. Un programa contiene varios objetos. Un objeto interactúa con otros objetos invocando los métodos de este otro objeto. También se conoce como "Invocación de métodos".





 




 






¿Qué es una clase en programación orientada a objetos?





Se puede considerar una clase como un plano / esquema / plantilla con el que podemos crear tantos objetos como nosotros queramos. Por ejemplo, a continuación veremos un ejemplo de clase llamada Website (para representar sitios web) que tiene dos miembros de información (también conocidos con otros nombres como atributos, campos, variables de instancia y estados del objeto) : esta clase es simplemente una plantilla, no representa ningún sitio web, sin embarggo usando esta clase podemos crear objetos Website (o instancias) que representan sitios webs. Verás también que hemos creado dos objetos y hemos proporcionado propiedades diferentes y separadas a cada objeto usando el constructor




public class Website {




    // Attributes




    String webName;




    int webAge;




    // Constructor




    Website ( String name, int age ) {




        this.webName = name;




        this.webAge = age;




    }




    public static void main ( String args[] ) {




        // Creating objects




        Website obj1 = new Website ( "beginnersbook", 5 );




        Website obj2 = new Website ( "google", 18);




 




        // Accessing object data through reference




        System.out.println ( obj1.webName + " " + obj1.webAge );




        System.out.println ( obj2.webName + " " + obj2.webAge );




    }




}




Si ejecutáramos este programa, generaríamos la siguiente salida por pantalla:




beginnersbook 5




google 18




 



¿Qué es un constructor?



Un constructor se parece a un método pero, de hecho, no lo es. Su nombre es exactamente el mismo que el de la clase y no devuelve ningún valor.




Seguramente te has fijado que en el ejemplo anterior aparece una instrucción similar a esta:




MyClass obj = new MyClass ();




Si miramos el lado derecho del operador de asignación, vemos que estamos haciendo una llamada al constructor de la clase MyClass para crear un nuevo objeto (o instancia). En este caso, no se han pasado parámetros al constructor pero podría haber alguno si fuera necesario.




De igual manera, podríamos tener más de un constructor si hiciera falta; por ejemplo, un constructor "por defecto" que no esperara recibir parámetros y un constructor con parámetros, tal y como se puede ver en el siguiente ejemplo:




public class ConstructorExample {




    int age;




    String name;




    // Default constructor




    ConstructorExample ( ) {




        this.name = "Babar";




        this.age = 300;




    }




    // Parameterized constructor




    ConstructorExample ( String s, int n ) {




        this.name = s;




        this.age = n;




    }




    public static void main ( String args[] ) {




       ConstructorExample obj1 = new ConstructorExample();




       ConstructorExample obj2 = new ConstructorExample("Marrameu", 5);




       System.out.println(obj1.name+" "+obj1.age);




       System.out.println(obj2.name+" "+obj2.age); 




    }




}




En este caso, la salida generada sería la siguiente:




Babar 300




Marrameu 5

---

## Teoría Java 23: Constructores (II)
- **URL:** https://fun.codelearn.es/theory#course_65_teor_a_java_23_constructores_ii
- **Guardado:** 2026-12-17 12:36:24 UTC

El retorno de los héroes > La Clase Karel > Teoría Java 22: Constructores (I)




Constructores (I)



Un constructor es un bloque de código que incializa un nuevo objeto creado. Un constructor se parece mucho a un método, pero a diferencia de estos no tiene tipo de retorno.




Un constructor debe tener el mismo nombre de una clase y tiene el siguiente aspecto en Java:




public class MyClass {




    // This is the constructor




    MyClass ( ) {




        ...




    }




    ...




}




 



Cómo funciona un constructor



Para entender cómo funciona un constructor, supongamos que tenemos una clase llamada MyClass. Cuando creamos un objeto de esta clase lo hacemos de la siguiente manera:




MyClass obj = new MyClass ()




La palabra clave new crea el objeto de la clase MyClass y llama al constructor para inicializar este objeto nuevo creado.




 




 



Un programa simple de constructor en Java



A continuación hay un ejemplo en el que hemos creado un objeto de nombre obj perteneciente a la clase Hello y después hemos mostrado por pantalla el atributo name del objeto, que será el que habremos pasado al constructor en el momento de crear el objeto. Verás que en el ejemplo se usa la palabra clave this, la cual es una manera de referirse al objeto actual que está utilizando el método (en el caso del ejemplo, es el objeto obj).




public class Hello {




    String name;




    //Constructor




    Hello () {




       this.name = "codelearn.com";




     }




    public static void main ( String[] args ) {




       Hello obj = new Hello ();




       System.out.println(obj.name);




    }




}




La salida generada por este código sería:




codelearn.com




 



Tipo de constructores



Existen tres tipos de constructores: por defecto, sin parámetros y parametrizados.




 



Constructor por defecto



Si no implementamos ningún constructor en nuestra clase, el compilador de Java insertará un constructor por defecto en nuestro código. Este constructor recibe el nombre de constructor por defecto. No lo veremos en nuestro código fuente (el archivo java) si no que se insertará durante la compilación y, por tanto, formará parte del archivo .class. Esto se puede ver un poco más claro en la siguiente imagen:







 


Constructor sin parámetros



La firma del constructor es la misma que genera el constructor por defecto, pero el cuerpo del constructor puede tener tantas instrucciones como nosotros queramos.




class Demo {




    public Demo ( ) {




        Systen.out.println ( "This is no parameter constructor" );




    }




    public static void main ( String args[] ) {




        new Demo ( );




    }




}




La salida generada por este código sería:




This is a no parameter constructor



 


Constructor con parámetros



La firma del constructor ahora incluye parámetros y tantas instrucciones como nosotros queramos en el cuerpo del constructor.




public class Employee {




    int empID;




    String empName;




    // Parameterized constructor with two parameters




    Employee ( int id, String name ) {




        this.empID = id;




        this.empName = name;




    }




    void info ( ) {




        System.out.println ( "Id: " + empID + " Name: " + empName );




    }




    public static void main ( String args[] ) {




        Employee obj1 = new Employee ( 10245, "Babar" );




        Employee obj2 = new Employee ( 92232, "Marrameu" );




        obj1.info ( );




        obj2.info ( );




    }




}




La salida generada sería:




Id: 10245 Name: Babar




Id: 92232 Name: Marrameu




NOTA: Podemos tener más de un constructor en nuestras clases. Por ejemplo, podríamos tener una clase con un constructor sin parámetros y un constructor con parámetros. Cuando creamos un nuevo objeto, si no pasamos parámetros al constructor, invocará el constructor sin parámetros; si en cambio pasamos algún parámetro, se invocará el constructor con parámetros.




 



¿Qué pasa si implementamos sólo un constructor con parámetros en nuestra clase?



Supongamos que tenemos el siguiente código:




class Example {




    private int var;




    public Example ( int num ) {




        this.var = num;




    }




    public int getValue ( ) {




        return this.var;




    }




    public static void main ( String args[] ) {




        Example myobj = new Example ( );




        System.out.println ( "Value of var is: " + myobj.getValue ( ) );




    }




}




En este caso, cuando intentáramos ejecutar el código recibiríamos un error de compilación. La razón es porque la instrucción de creación del nuevo objeto myobj ha intentado usar un constructor sin parámetros (concretamente, el constructor por defecto) el cual no tenemos en nuestro programa, pues hay que recordar que el constructor por defecto la añade el compilador cuando detecta que no hay ningún constructor en nuestra clase. Como SI que tenemos constructor, el compilador no la ha añadido y esto provoca error.




Si borramos el constructor parametrizado del código anterior, entonces ya funcionaría todo normalmente pues el constructor por defecto se incluiría en el momento de compilar.

---

## Teoría Java 31: Polimorfismo
- **URL:** https://fun.codelearn.es/theory#course_65_teor_a_java_31_polimorfismo
- **Guardado:** 2026-12-17 12:36:24 UTC

El retorno de los héroes > La Clase Karel > Teoría Java 23: Constructores (II)
            
            
              
                
  
  
  
  
  
    
  Constructores (II)
Super ( )
Cuando se invoca el constructor de una clase descendente (que hereda) de otra, se invoca implícitamente el constructor de la clase padre. Se podría decir que el compilador añade una instrucción super (); (Una llamada al constructor padre) al principio del constructor de la clase descendente.
class MyParentClass {
    MyParentClass ( ) {
        System.our.println ( "MyParentClass Constructor );
    }
}
class MyChildClass extends MyParentClass {
    MyChildClass ( ) {
        System.out.println ( "MyChildClass Constructor" );
    }
    public static void main ( String args[] ) {
        new MyChildClass ( );
    }
}
La salida generada por este código sería:
MyParentClass Constructor
MyChildClass Constructor
 
Sobrecarga de constructores
La sobrecarga de constructores significa tener más de un constructor con una lista de parámetros diferentes, de tal manera que cada constructor lleva a cabo una tarea diferente.

Constructor de copia Java
Un constructor de copia se utiliza para copiar los valores de un objeto a otro objeto.
class JavaExample {
    String web;
    JavaExample ( String w ) {
        this.web = w;
    }
    /* This is the copy constructor, it copies the values of one object to another
    object (the object that invokes this constructor) */
    JavaExample ( JavaExample je ) {
        this.web = je.web;
    }
    void disp ( ) {
        System.out.println ( "Website: " + this.web );
    }
    public static void main ( String args[] ) {
        JavaExample obj1 = new JavaExample ( "Codelearn" );
        // Passing an object as an argument to the constructor will invoke the copy constructor
        JavaExample obj2 = new JavaExample ( obj1 );
        obj1.disp ( );
        obj2.disp ( );
   } 
}
La salida de este programa sería:
Website: Codelearn
Website: Codelearn

---


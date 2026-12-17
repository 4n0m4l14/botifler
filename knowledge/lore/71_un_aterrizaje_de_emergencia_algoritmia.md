# Lore de la aventura: Un aterrizaje de emergencia (Algoritmia) (id=71)

## ¿Qué es C#?
- **URL:** https://fun.codelearn.es/theory#course_71_qu_es_c
- **Guardado:** 2026-12-17 12:36:38 UTC

La Resistencia Clandestina > Las ramas de la resistencia > Teoría Git 36: Un ejemplo de ramificar y fusionar
            
            
              
                
  
  
  
  
  
    
  Un ejemplo de ramificar y fusionar
Todo lo que hemos visto hasta ahora, es un poco confuso. Vamos a imaginar una situación real y así hacernos una idea mejor sobre cuándo se debería ramificar y fusionar ramas.
Imaginemos lo siguiente:
1) Estamos trabajando en una página web.
2) Creamos una rama para un nuevo tema sobre el que queremos trabajar.
3) Realizamos algún tipo de trabajo en la rama.
En este momento, recibimos una llamada avisándonos de un problema crítico que debemos resolver.
1) Volvemos a la rama de producción original.
2) Creamos una nueva rama para resolver el problema crítico y lo resolvemos trabajando en esta rama.
3) Después de hacer varias pruebas, fusionamos la rama con la rama principal.
4) Volvemos a la rama del tema en que estábamos trabajando antes del problema crítico y seguimos trabajando.
Con esto nos podemos hacer una idea de la importancia de disponer de la capacidad de crear ramas y de movernos entre ellas.

---

## Estructura del Programa
- **URL:** https://fun.codelearn.es/theory#course_71_estructura_del_programa
- **Guardado:** 2026-12-17 12:36:38 UTC

Un aterrizaje de emergencia > La cápsula de emergencia > ¿Qué es C#?




C# (pronunciado "si sharp" en inglés) es un lenguaje de programación sencillo, moderno y orientado a objetos.




Las raíces de C# se encuentran en la familia de lenguajes C, lo que hace que los programadores que conocen C / C++ / Java / JavaScript encuentren muchos elementos familiares.




Con C# podemos programar muchos tipos de aplicaciones diferentes, como:





Aplicaciones de escritorio para Windows.


Aplicaciones web y servicios.


Videojuegos (por ejemplo, con el motor Unity).





C# es orientado a objetos, pero también incluye compatibilidad con la programación orientada a componentes. El diseño de software contemporáneo se basa cada vez más en componentes de software en forma de paquetes independientes y autodocumentados de funcionalidad. La clave de estos componentes es que presentan un modelo de programación con propiedades, métodos y eventos; tienen atributos que proporcionan información declarativa sobre el componente e incorporan su propia documentación.




Habitualmente se usa el programa "Hello World" para presentar un lenguaje de programación. En el caso de C#, este programa tiene el siguiente aspecto:



using System;

class Hello {

    static void Main () {

        Console.WriteLine ("Hello World");

    }

}



Habitualmente, los archivos de código fuente C# tienen la extensión .cs.




Suponiendo que este programa estuviera almacenado en un archivo llamado hello.cs, podríamos compilarlo mediante el siguiente comando:



csc hello.cs



Este comando genera un archivo ejecutable llamado hello.exe.




Si analizamos el programa anterior vemos que:





Comienza con la directiva using que hace referencia al espacio de nombres System. Los espacios de nombres contienen tipos y otros espacios de nombres; por ejemplo, el espacio de nombres System contiene varios tipos, como la clase Console a la que se hace referencia más adelante en el programa, y otros espacios de nombres como IO y Collections. El uso de la directiva using nos permite usar los tipos de ese espacio de nombres de manera abreviada (por ejemplo, podemos escribir Console.WriteLine en lugar de System.Console.WriteLine).


La clase Hello declarada por el programa tiene un único miembro: el método Main, que siempre debe declararse como static. Por convención, este método sirve como punto de entrada del programa.


La salida del programa se genera mediante el método WriteLine de la clase Console del espacio de nombres System.

---


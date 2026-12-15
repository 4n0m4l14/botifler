# Biblioteca de Conocimientos CodeLearn

Reglas obligatorias para resolver ejercicios de CodeLearn:

1. **Prioridad absoluta a las fichas de teoría adjuntas (`#card_help_*`):**
   - Si el ejercicio incluye fichas de teoría, usa exactamente la sintaxis, funciones, módulos y convenciones mostradas en esas fichas (especialmente en ejercicios de RegEx, SQL, Linux o Python).
   - El validador automático de CodeLearn puede rechazar soluciones válidas en estándar si no usan los constructos enseñados en la ficha del capítulo.

2. **Ejercicios de programación (`python3`, `cpp`, `java`, `php`, `sql`, `js`):**
   - Respeta al pie de la letra el nombre de la función, los parámetros y el tipo de retorno indicados en el enunciado o en el código inicial del editor.
   - Si el enunciado pide diseñar una función que *devuelva* un valor (`return`), no uses `print()` ni `input()` salvo que el enunciado lo pida explícitamente.
   - Devuelve únicamente código limpio, completo y ejecutable (sin bloques Markdown ```).

3. **Ejercicios tipo test (`test_card`):**
   - Devuelve en `radio_ids` la lista con el `id` exacto de la opción correcta por cada pregunta/grupo distinto de la página (algunos test tienen varias preguntas en la misma página).

4. **Ejercicios de rellenar huecos / matemáticas (`input_card`):**
   - Devuelve la lista de respuestas en el orden exacto de los campos del formulario, sin unidades ni texto extra salvo que el enunciado lo pida.

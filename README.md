#  Mesa de Ayuda TI Universitaria
Que ofrece soporte TI a estudiantes, docentes y personal administrativo. El área de mesa de ayuda atiende 
solicitudes relacionadas con acceso a cuentas, uso de plataformas educativas, problemas de conectividad y 
soporte general de sistemas.  


--Datos disponibles o que se pueden obtener--
    -Tickets históricos de soporte TI.  


--Restricciones o requerimientos particulares--
    -De momento, el sistema solo reconoce carreras si se escriben exactamente como están en la base de datos.  
    -El modelo no tiene memoria larga ni adapta respuestas a cada usuario.  
    -Si la carrera no existe, solo lista las disponibles, sin sugerencias avanzadas.  


# Explicación para ejecutar este sistema
1.- Clonar el repositorio en la terminal:
``bash
git clone https://github.com/Potasio230/Evaluaci-n1_Ing._de_soluciones_con_inteligencia_artificial.git

2.- En la terminal de Bash, entrar al directorio del proyecto:
``bash
cd Evaluaci-n1_Ing._de_soluciones_con_inteligencia_artificial

3.- Para que el código funcione sin problemas, es necesario instalar unas dependencias:
``bash
pip install -r requirements.txt
pip install openai

4.- Luego tenemos que exportar las variables del entorno:
``bash
export base_url="GITHUB_BASE_URL"
api_key="GITHUB_TOKEN"

5.- Y finalmente entrar a jupyter lab:
``bash
jupyter lab
En caso de que no esté instalado hay que ejecutar lo siguiente:
pip install jupyter lab
Finalmente se abrira una ventana en la que tenemos que elegir el ipykernel, se tendra que seleccionar el de Notebook python3 (ipyKernel) .

# Explicación del código
El sistema presenta un menú principal con opciones de soporte TI:
-Acceso a cuentas
-Conectividad de red
-Plataformas educativas
-Chat general
-Ver historial
-Consultas universitarias
-Salir

Cada opción da un contexto específico a la IA para responder de forma adecuada.
El chat general mantiene una memoria de ventana de 5 turnos para conservar coherencia en la conversación.

El usuario puede elegir entre 3 estilos de respuesta de la IA:
Zero-shot > respuesta directa y breve.
Few-shot > respuesta guiada con ejemplos.
Chain-of-Thought > explicación paso a paso con recomendaciones finales.

--Implementación de base de datos local--
El sistema incluye una base de datos SQLite (duoc.db) con información de carreras y profesores. Si el usuario pregunta por profesores de una carrera:
    -Si la carrera existe se muestran los profesores y la IA complementa la respuesta.
    -Si la carrera no existe se informa y se listan las carreras disponibles.

# Problemática
La problemática que se busca resolver es facilitar las consultas de soporte TI y académicas para estudiantes y personal universitario.
Con este sistema, los usuarios pueden acceder rápidamente a información de carreras, profesores y soporte técnico, optimizando procesos y mejorando la experiencia de atención gracias al ChatBOT.

--Motivación para el uso de agentes de IA, LLMs y RAG--
  Una arquitectura basada en agentes inteligentes permite interpretar el contexto de los tickets, recuperar información relevante de múltiples fuentes y generar respuestas automáticas claras. El uso de LLMs combinado con RAG asegura que las respuestas estén fundamentadas en datos internos y externos, reduciendo errores y mejorando la utilidad del sistema.  

--Referencias o anexos relevantes--
    --[GitHub Models Documentation](https://docs.github.com/en/github-models)
    --[GitHub de la asignatura](https://github.com/davila7/Ingenier-a-de-Soluciones-con-Inteligencia-Artificial.git)




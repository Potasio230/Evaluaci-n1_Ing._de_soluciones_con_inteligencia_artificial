#Imports y configuración de cliente OpenAI
import os
from difflib import get_close_matches #nuevo import
from openai import OpenAI
from dotenv import load_dotenv
import sqlite3


#Cargar variables de entorno desde .env
load_dotenv()

client = OpenAI(
    base_url="https://models.inference.ai.azure.com",
    api_key=os.getenv("GITHUB_TOKEN")    
)


#Base de datos
def conectar_duoc():
    return sqlite3.connect("duoc.db")

def crear_tablas_duoc():
    conn = conectar_duoc()
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS carreras (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        sede TEXT NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS profesores (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        carrera TEXT NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS preguntas_frecuentes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        pregunta TEXT NOT NULL,
        respuesta TEXT NOT NULL
    )
    """)
    conn.commit()
    conn.close()

#Poblado de tablas
def insertar_datos():
    conn = conectar_duoc()
    cursor = conn.cursor()

    #Verificar si existen datos en las tablas
    cursor.execute("SELECT COUNT(*) FROM carreras")
    total = cursor.fetchone()[0]

    if total > 0:   
        conn.close()
        return

    #Carreras
    cursor.execute("INSERT INTO carreras (nombre, sede) VALUES (?, ?)", 
                    ("Ingeniería en Informática", "Sede Puerto Montt"))
    cursor.execute("INSERT INTO carreras (nombre, sede) VALUES (?, ?)", 
                    ("Diseño Gráfico", "Sede San Carlos de Apoquindo"))
    cursor.execute("INSERT INTO carreras (nombre, sede) VALUES (?, ?)", 
                    ("Administración de Empresas", "Sede Concepción"))
    cursor.execute("INSERT INTO carreras (nombre, sede) VALUES (?, ?)", 
                    ("Ingeniería Civil Industrial", "Sede Valparaíso"))
    cursor.execute("INSERT INTO carreras (nombre, sede) VALUES (?, ?)", 
                    ("Medicina Veterinaria", "Sede La Florida"))
    cursor.execute("INSERT INTO carreras (nombre, sede) VALUES (?, ?)", 
                    ("Psicología", "Sede Maipú"))
    cursor.execute("INSERT INTO carreras (nombre, sede) VALUES (?, ?)", 
                    ("Ingeniería en Mecatrónica", "Sede San Joaquín"))
    cursor.execute("INSERT INTO carreras (nombre, sede) VALUES (?, ?)", 
                    ("Periodismo", "Sede Viña del Mar"))

    # Profesores
    cursor.execute("INSERT INTO profesores (nombre, carrera) VALUES (?, ?)", 
                    ("Juan Pérez", "Ingeniería en Informática"))
    cursor.execute("INSERT INTO profesores (nombre, carrera) VALUES (?, ?)", 
                    ("María González", "Diseño Gráfico"))
    cursor.execute("INSERT INTO profesores (nombre, carrera) VALUES (?, ?)", 
                    ("Carlos Ramírez", "Administración de Empresas"))
    cursor.execute("INSERT INTO profesores (nombre, carrera) VALUES (?, ?)", 
                    ("Ana Torres", "Ingeniería Civil Industrial"))
    cursor.execute("INSERT INTO profesores (nombre, carrera) VALUES (?, ?)", 
                    ("Pedro Morales", "Medicina Veterinaria"))
    cursor.execute("INSERT INTO profesores (nombre, carrera) VALUES (?, ?)", 
                    ("Laura Fernández", "Psicología"))
    cursor.execute("INSERT INTO profesores (nombre, carrera) VALUES (?, ?)", 
                    ("Ricardo Soto", "Ingeniería en Mecatrónica"))
    cursor.execute("INSERT INTO profesores (nombre, carrera) VALUES (?, ?)", 
                    ("Claudia Herrera", "Periodismo"))
    
    #Preguntas frecuentes
    cursor.execute("INSERT INTO preguntas_frecuentes (pregunta, respuesta) VALUES (?, ?)",
                    ("¿Cómo recuperar mi contraseña institucional?",
                     "Debes ingresar al portal DUOC y seleccionar la opción recuperar contraseña."))
    cursor.execute("INSERT INTO preguntas_frecuentes (pregunta, respuesta) VALUES (?, ?)",
                    ("¿Dónde puedo revisar mis notas?",
                     "Puedes revisar tus notas en el portal académico del estudiante."))
    cursor.execute("INSERT INTO preguntas_frecuentes (pregunta, respuesta) VALUES (?, ?)",
                    ("¿Cómo contactar soporte TI?",
                     "Puedes comunicarte mediante la mesa de ayuda institucional."))
    cursor.execute("INSERT INTO preguntas_frecuentes (pregunta, respuesta) VALUES (?, ?)",
                    ("¿Cómo descargar Microsoft Office gratis?",
                     "Puedes descargar Office desde el portal institucional usando tu correo DUOC."))
    conn.commit()
    conn.close()


def obtener_profesores_por_carrera(carrera):
    conn = conectar_duoc()
    cursor = conn.cursor()
    cursor.execute("SELECT nombre FROM profesores WHERE carrera = ?", (carrera,))
    profesores = [p[0] for p in cursor.fetchall()]
    conn.close()
    return profesores


#Buscar la carrera más similar de nuestra búsqueda
def buscar_carrera_similar(nombre_ingresado):
    conn = conectar_duoc()
    cursor = conn.cursor()
    cursor.execute("SELECT nombre FROM carreras")
    carreras = [c[0] for c in cursor.fetchall()]
    conn.close()

    coincidencias = get_close_matches(
        nombre_ingresado,
        carreras,
        n=1,
        cutoff=0.4
    )

    if coincidencias:
        return coincidencias[0], 1
    
    return None, 0

# Mensaje de confirmación
print("Importaciones y configuraciones realizadas correctamente.")

def ayuda_estudiantil():
    print("\n=== AYUDA ESTUDIANTIL ===")
    print("1. Ver carreras")
    print("2. Ver profesores por carrera")
    print("3. Preguntas frecuentes")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        conn = conectar_duoc()
        cursor = conn.cursor()
        cursor.execute("SELECT nombre, sede FROM carreras")
        carreras = cursor.fetchall()
        conn.close()
        if carreras:
            print("\n Carreras disponibles en DUOC:")
            for c in carreras:
                print(f"- {c[0]} (Sede: {c[1]})")
        else:
            print("No hay carreras registradas en la base de datos.")

    elif opcion == "2":
        carrera_ingresada = input("Ingresa el nombre de la carrera: ")
        carrera_similar, score = buscar_carrera_similar(carrera_ingresada)

        if score > 0.65:  # umbral de similitud
            profesores = obtener_profesores_por_carrera(carrera_similar)
            if profesores:
                print(f"\n Detectamos que quisiste decir: {carrera_similar}")
                print(f" Profesores de {carrera_similar}: {', '.join(profesores)}")
                #Conectar con la IA para enriquecer respuesta
                contexto = (
                    f"Eres un asistente universitario. "
                    f"La carrera detectada es {carrera_similar}. "
                    f"Los profesores son: {', '.join(profesores)}."
                )
                #Descripción de la carrera
                consultar_ti(
                    f"Háblame brevemente sobre la carrera {carrera_similar}",
                    contexto,
                    "few-shot"
                )
            else:
                print("No se encontraron profesores para esa carrera.")
        else:
            print("No se encontró una carrera similar. Intenta de nuevo.")

    elif opcion == "3":

        conn = conectar_duoc()
        cursor = conn.cursor()
        cursor.execute("SELECT pregunta, respuesta FROM preguntas_frecuentes")
        preguntas = cursor.fetchall()
        conn.close()
        print("\n=== PREGUNTAS FRECUENTES ===")
        for i, p in enumerate(preguntas, 1):
            print(f"{i}. {p[0]}")
        seleccion = int(input("Selecciona una pregunta: "))

        if 1 <= seleccion <= len(preguntas):
            pregunta, respuesta = preguntas[seleccion - 1]
            print(f"\nPregunta: {pregunta}")
            print(f"Respuesta: {respuesta}")

    else:
        print("Opción inválida.")

#Función general de la IA con diferentes tipos de respuesta (zero-shot, few-shot, chain-of-thought)
def consultar_ti(pregunta, contexto, tipo="zero-shot"):
    try:
        #Zero-shot (respuesta directa sin ejemplos)
        if tipo == "zero-shot":
            messages = [
                {
                    "role": "system",
                    "content": contexto + 
                    ". Responde de forma clara, breve y útil para estudiantes y personal universitario."
                },
                {"role": "user", "content": pregunta}
            ]

        #Few-shot (respuesta con ejemplos previos para guiar el formato)
        elif tipo == "few-shot":
            messages = [
                {
                    "role": "system",
                    "content": contexto + 
                    ". Responde como asistente de mesa de ayuda TI claro y práctico."
                },
                {"role": "user", "content": pregunta}
            ]

        #Chain-of-thought (respuesta con explicación paso a paso para problemas más complejos)
        elif tipo == "chain-of-thought":
            messages = [
                {
                    "role": "system",
                    "content": contexto + 
                    ". Responde siguiendo este formato:\n"
                    "1. Explicación breve\n"
                    "2. Pasos a seguir\n"
                    "3. Recomendación final"
                },
                {"role": "user", "content": pregunta}
            ]

        else:
            messages = [
                {"role": "system", "content": contexto},
                {"role": "user", "content": pregunta}
            ]

        #config IA
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=messages,
            temperature=0.7,
            max_tokens=300
        )

        print("\nRespuesta:")
        print(response.choices[0].message.content, "\n")

    except Exception as e:
        print("Error:", e)


#Elección de tipo de respuesta para la IA en caso de error
def elegir_tipo_respuesta():
    print("\nTipo de respuesta:")
    print("1. Zero-shot")
    print("2. Few-shot")
    print("3. Chain of Thought")

    tipo_op = input("Elige tipo: ")

    tipo_map = {
        "1": "zero-shot",
        "2": "few-shot",
        "3": "chain-of-thought"
    }

    return tipo_map.get(tipo_op, "zero-shot")

class WindowChatMessageHistory:
    def __init__(self, k: int = 5):
        self.k = k
        self._messages = []
    
    @property
    def messages(self):
        return self._messages[-(self.k * 2):]
    
    def add_message(self, role, content):
        self._messages.append({"role": role, "content": content})
    
    def clear(self):
        self._messages.clear()


#Chat general 
def chat_general(history):
    print("\nEstas en el chat general, para salir escribe 'salir'\n")
    tipo = elegir_tipo_respuesta()

    while True:
        user_input = input("Escribe tu mensaje: ")

        if user_input.lower() == "salir":
            break

        history.add_message("user", user_input)

        try:
            pregunta = user_input.lower()

            #Cantidad de carreras
            if "cuantas carreras" in pregunta:

                conn = conectar_duoc()
                cursor = conn.cursor()
                cursor.execute("SELECT COUNT(*) FROM carreras")
                total = cursor.fetchone()[0]
                conn.close()
                respuesta = f"Actualmente hay {total} carreras registradas en la base de datos."
                print("Asistente:", respuesta, "\n")
                history.add_message("assistant", respuesta)
                continue

            if "cuantos profesores" in pregunta:

                conn = conectar_duoc()
                cursor = conn.cursor()
                cursor.execute("SELECT COUNT(*) FROM profesores")
                total = cursor.fetchone()[0]
                conn.close()
                respuesta = f"Actualmente hay {total} profesores registrados."
                print("Asistente:", respuesta, "\n")
                history.add_message("assistant", respuesta)
                continue

            if tipo == "zero-shot":
                history._messages[0] = {
                    "role": "system",
                    "content":
                    "Eres un asistente de mesa de ayuda TI universitaria. "
                    "Solo puedes responder preguntas relacionadas con: "
                    "tecnología, informática, programación, redes, soporte técnico, "
                    "carreras universitarias, estudios y temas académicos. "
                    "Si el usuario pregunta algo fuera de esos temas, "
                    "responde amablemente que solo puedes ayudar con consultas académicas y TI."
                }

            elif tipo == "few-shot":
                history._messages[0] = {
                    "role": "system",
                    "content":
                    "Eres un asistente de mesa de ayuda TI universitaria.\n"
                    "Solo respondes temas académicos y tecnológicos.\n\n"
                    "Ejemplo:\n"
                    "Usuario: Mi internet no funciona\n"
                    "Asistente: Reinicia el router y verifica la conexión.\n\n"
                    "Ejemplo:\n"
                    "Usuario: Cuál es tu comida favorita\n"
                    "Asistente: Solo puedo ayudar con consultas académicas y TI."
                }

            elif tipo == "chain-of-thought":
                history._messages[0] = {
                    "role": "system",
                    "content":
                    "Eres un asistente de mesa de ayuda TI universitaria.\n"
                    "Solo respondes preguntas académicas y tecnológicas.\n"
                    "Si la pregunta no pertenece a esos temas, indícalo amablemente.\n\n"
                    "Responde siguiendo este formato:\n"
                    "1. Explicación breve\n"
                    "2. Pasos a seguir\n"
                    "3. Recomendación final"
                }
            
            response = client.chat.completions.create(
                model="gpt-4o",
                messages=history.messages, 
                temperature=0.7,
                max_tokens=200
            )

            respuesta = response.choices[0].message.content
            print("Asistente:", respuesta, "\n")

            history.add_message("assistant", respuesta)

        except Exception as e:
            print("Error:", e)

#Historial
def ver_historial(history):
    print("\n=== HISTORIAL DE CHAT ===")
    if not history._messages:
        print("No hay mensajes guardados todavía.")
    else:

        contador = 1
        for msg in history._messages:

            if msg["role"] == "user":
                texto = msg["content"]

                if len(texto) > 40: #truncado 
                    texto = texto[:40] + "..."
                print(f"{contador}. {texto}")
                contador += 1




#Menú principal
def menu():
    history = WindowChatMessageHistory(k=5) 
    history.add_message("system", "Eres un asistente de mesa de ayuda TI universitario.")

    while True:
        print("\n====== MESA DE AYUDA TI UNIVERSITARIA ======")
        print("1. Ayuda Estudiantil")
        print("2. Chat General")
        print("3. Ver historial")
        print("4. Salir")

        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            ayuda_estudiantil()
        elif opcion == "2":
            chat_general(history)
        elif opcion == "3":
            ver_historial(history)
        elif opcion == "4":
            print("Saliendo...")
            break
        else:
            print("Opción inválida")

#Inicialización
crear_tablas_duoc()
insertar_datos()
print("Sistema iniciado correctamente.") 
menu()



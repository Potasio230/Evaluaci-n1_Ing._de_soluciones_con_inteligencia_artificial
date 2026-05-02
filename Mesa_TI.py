#Imports y configuración de cliente OpenAI
import os
from openai import OpenAI
from dotenv import load_dotenv
import sqlite3

#Cargar variables de entorno desde .env
load_dotenv()

client = OpenAI(
    base_url=os.getenv("GITHUB_BASE_URL"),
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
    conn.commit()
    conn.close()

def insertar_datos_ejemplo():
    conn = conectar_duoc()
    cursor = conn.cursor()
    
    # Solo inserta si la tabla está vacía
    cursor.execute("SELECT COUNT(*) FROM carreras")
    if cursor.fetchone()[0] == 0:
        cursor.execute("INSERT INTO carreras (nombre, sede) VALUES (?, ?)", 
                       ("Ingeniería en Informática", "Sede Puerto Montt"))
        cursor.execute("INSERT INTO carreras (nombre, sede) VALUES (?, ?)", 
                       ("Diseño Gráfico", "Sede San Carlos de Apoquindo"))
        cursor.execute("INSERT INTO profesores (nombre, carrera) VALUES (?, ?)", 
                       ("Juan Pérez", "Ingeniería en Informática"))
        cursor.execute("INSERT INTO profesores (nombre, carrera) VALUES (?, ?)", 
                       ("María González", "Diseño Gráfico"))
        conn.commit()
        print("Datos de ejemplo insertados.")
    conn.close()


def obtener_profesores_por_carrera(carrera):
    conn = conectar_duoc()
    cursor = conn.cursor()
    cursor.execute("SELECT nombre FROM profesores WHERE carrera = ?", (carrera,))
    profesores = cursor.fetchall()
    conn.close()
    return [p[0] for p in profesores]

def consultar_duoc():
    print("\n=== CONSULTAR BASE DE DATOS DUOC ===")
    print("1. Ver carreras")
    print("2. Ver profesores por carrera")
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
        carrera = input("Ingresa el nombre de la carrera: ")
        profesores = obtener_profesores_por_carrera(carrera)
        if profesores:
            print(f"\n Profesores de {carrera}: {', '.join(profesores)}")
        else:
            print("No se encontraron profesores para esa carrera.")
    else:
        print("Opción inválida.")



# Mensaje de confirmación
print("Importaciones y configuraciones realizadas correctamente.")

#Función general de la IA con diferentes tipos de respuesta (zero-shot, few-shot, chain-of-thought)
def consultar_ti(pregunta, contexto, tipo="zero-shot"):
    if "profesores" in pregunta.lower():
        if "informática" in pregunta.lower():
            carrera = "Ingeniería en Informática"
        elif "diseño gráfico" in pregunta.lower():
            carrera = "Diseño Gráfico"
        else:
            carrera = None

        if carrera:
            profesores = obtener_profesores_por_carrera(carrera)
            if profesores:
                print(f"\nProfesores de {carrera}: {', '.join(profesores)}\n")
                return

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


#Elección de tipo de respuesta para la IA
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


#Funciones para cada categoría de problemas TI
def acceso_cuentas():
    print("\nACCESO A CUENTAS")
    pregunta = input("Describe tu problema: ")
    tipo = elegir_tipo_respuesta()
    contexto = "Eres un asistente de mesa de ayuda TI universitario experto en problemas de acceso a cuentas"
    consultar_ti(pregunta, contexto, tipo)


def conectividad_red():
    print("\nCONECTIVIDAD DE RED")
    pregunta = input("Describe tu problema: ")
    tipo = elegir_tipo_respuesta()
    contexto = "Eres un asistente de mesa de ayuda TI universitario experto en problemas de conectividad"
    consultar_ti(pregunta, contexto, tipo)


def plataformas_educativas():
    print("\nPLATAFORMAS EDUCATIVAS")
    pregunta = input("Describe tu problema: ")
    tipo = elegir_tipo_respuesta()
    contexto = "Eres un asistente de mesa de ayuda TI universitario experto en plataformas educativas como Moodle"
    consultar_ti(pregunta, contexto, tipo)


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
def chat_general():
    print("\nChat general (escribe 'salir')\n")
    tipo = elegir_tipo_respuesta()

    history = WindowChatMessageHistory(k=5) 
    history.add_message("system", "Eres un asistente de mesa de ayuda TI universitario.")

    while True:
        user_input = input("Escribe tu mensaje: ")

        if user_input.lower() == "salir":
            break

        history.add_message("user", user_input)

        try:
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
        for i, msg in enumerate(history._messages, 1):
            print(f"{i}. {msg['role']}: {msg['content']}")




#Menú principal
def menu():
    history = WindowChatMessageHistory(k=5) 
    history.add_message("system", "Eres un asistente de mesa de ayuda TI universitario.")

    while True:
        print("\n====== MESA DE AYUDA TI UNIVERSITARIA ======")
        print("1. Acceso a cuentas")
        print("2. Conectividad de red")
        print("3. Plataformas educativas")
        print("4. Chat General")
        print("5. Ver historial")
        print("6. Consultas Universitarias")
        print("7. Salir")

        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            acceso_cuentas()
        elif opcion == "2":
            conectividad_red()
        elif opcion == "3":
            plataformas_educativas()
        elif opcion == "4":
            chat_general()
        elif opcion == "5":
            ver_historial(history)
        elif opcion == "6":
            consultar_duoc()
        elif opcion == "7":
            print("Saliendo...")
            break
        else:
            print("Opción inválida")




crear_tablas_duoc()
insertar_datos_ejemplo()
print("Sistema iniciado correctamente.") 
menu()


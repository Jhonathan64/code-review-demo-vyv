import sqlite3
import requests

API_KEY = "sk_live_51Hf8x9AbCdEfGhIjKlMnOpQr"  # problema 1: credencial hardcodeada

def buscar(u, id):
    conn = sqlite3.connect("tienda.db")
    cursor = conn.cursor()
    # problema 2: SQL injection (concatenacion de strings en vez de parametros)
    query = "SELECT * FROM productos WHERE usuario = '" + u + "' AND id = " + id
    cursor.execute(query)
    resultado = cursor.fetchall()

    # problema 3: funcion que hace demasiadas cosas (viola SRP / Clean Code)
    productos_detalle = []
    for r in resultado:
        # problema 4: consulta N+1 dentro de un loop
        detalle = cursor.execute("SELECT * FROM detalle WHERE producto_id = " + str(r[0])).fetchall()
        productos_detalle.append(detalle)

    log = open("log.txt", "a")
    log.write("Usuario " + u + " busco producto " + id + "\n")
    log.close()

    requests.post("https://api.miempresa.com/notificar", data={"key": API_KEY, "user": u})

    conn.close()
    return productos_detalle

def buscar2(u, id):
    # problema 5: codigo duplicado (copy-paste de la funcion anterior)
    conn = sqlite3.connect("tienda.db")
    cursor = conn.cursor()
    query = "SELECT * FROM productos WHERE usuario = '" + u + "' AND id = " + id
    cursor.execute(query)
    return cursor.fetchall()


import sqlite3
import random
from datetime import date, timedelta

# Para reproducir los datos
random.seed(42)

con = sqlite3.connect("libreria.db")
cur = con.cursor()

# Crear tablas
cur.executescript("""
DROP TABLE IF EXISTS detalle_pedido;
DROP TABLE IF EXISTS pedidos;
DROP TABLE IF EXISTS libros;
DROP TABLE IF EXISTS clientes;

CREATE TABLE clientes (
    id INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    ciudad TEXT,
    fecha_registro DATE
);

CREATE TABLE libros (
    id INTEGER PRIMARY KEY,
    titulo TEXT NOT NULL,
    autor TEXT,
    genero TEXT,
    precio REAL,
    stock INTEGER
);

CREATE TABLE pedidos (
    id INTEGER PRIMARY KEY,
    cliente_id INTEGER REFERENCES clientes(id),
    fecha DATE,
    estado TEXT  -- 'pendiente', 'enviado', 'entregado', 'cancelado'
);

CREATE TABLE detalle_pedido (
    id INTEGER PRIMARY KEY,
    pedido_id INTEGER REFERENCES pedidos(id),
    libro_id INTEGER REFERENCES libros(id),
    cantidad INTEGER,
    precio_unitario REAL
);
""")

# --- Datos de clientes (200) ---
nombres = ["Ana", "Luis", "María", "Carlos", "Sofía", "Javier", "Elena", "Pedro",
           "Lucía", "Miguel", "Carmen", "Diego", "Laura", "Pablo", "Isabel", "Raúl",
           "Marta", "Andrés", "Clara", "Fernando"]
apellidos = ["García", "Martínez", "López", "Sánchez", "Pérez", "Gómez", "Fernández",
             "Ruiz", "Díaz", "Moreno", "Álvarez", "Romero", "Jiménez", "Torres",
             "Navarro", "Vidal", "Ortega", "Serrano", "Blanco", "Molina"]
ciudades = ["Madrid", "Barcelona", "Valencia", "Sevilla", "Bilbao", "Zaragoza",
            "Málaga", "Murcia", "Palma", "Granada"]

clientes = []
for i in range(1, 201):
    nombre = f"{random.choice(nombres)} {random.choice(apellidos)} {random.choice(apellidos)}"
    email = f"cliente{i}@example.com"
    ciudad = random.choice(ciudades)
    fecha_reg = date(2023, 1, 1) + timedelta(days=random.randint(0, 700))
    clientes.append((i, nombre, email, ciudad, fecha_reg.isoformat()))

cur.executemany("INSERT INTO clientes VALUES (?, ?, ?, ?, ?)", clientes)

# --- Datos de libros (300) ---
generos = ["Novela", "Ensayo", "Ciencia ficción", "Fantasía", "Misterio",
           "Biografía", "Poesía", "Historia", "Tecnología", "Infantil"]
autores = ["Gabriel García Márquez", "Isabel Allende", "Jorge Luis Borges",
           "Camilo José Cela", "Elena Ferrante", "Haruki Murakami",
           "Ursula K. Le Guin", "Isaac Asimov", "Philip K. Dick",
           "Ray Bradbury", "Agatha Christie", "Arthur Conan Doyle",
           "Yuval Noah Harari", "Carl Sagan", "Stephen Hawking",
           "J.K. Rowling", "J.R.R. Tolkien", "George R.R. Martin"]
prefijos = ["El", "La", "Los", "Las", "Un", "Una", "Cien años de", "Crónica de",
            "Historia de", "El arte de", "La sombra del", "El último"]
sustantivos = ["viento", "soledad", "mar", "ciudad", "sueño", "fuego", "hielo",
               "camino", "tiempo", "silencio", "luz", "noche", "memoria", "deseo"]

libros = []
for i in range(1, 301):
    titulo = f"{random.choice(prefijos)} {random.choice(sustantivos)}"
    autor = random.choice(autores)
    genero = random.choice(generos)
    precio = round(random.uniform(8.0, 45.0), 2)
    stock = random.randint(0, 100)
    libros.append((i, titulo, autor, genero, precio, stock))

cur.executemany("INSERT INTO libros VALUES (?, ?, ?, ?, ?, ?)", libros)

# --- Datos de pedidos (1500) ---
estados = ["pendiente", "enviado", "entregado", "cancelado"]
pedidos = []
for i in range(1, 1501):
    cliente_id = random.randint(1, 200)
    fecha = date(2024, 1, 1) + timedelta(days=random.randint(0, 700))
    estado = random.choice(estados)
    pedidos.append((i, cliente_id, fecha.isoformat(), estado))

cur.executemany("INSERT INTO pedidos VALUES (?, ?, ?, ?)", pedidos)

# --- Detalles de pedido (aproximadamente 4500) ---
detalles = []
detalle_id = 1
for pedido_id in range(1, 1501):
    num_lineas = random.randint(1, 5)
    libros_elegidos = random.sample(range(1, 301), num_lineas)
    for libro_id in libros_elegidos:
        # Obtener precio del libro
        cur.execute("SELECT precio FROM libros WHERE id = ?", (libro_id,))
        precio = cur.fetchone()[0]
        cantidad = random.randint(1, 4)
        detalles.append((detalle_id, pedido_id, libro_id, cantidad, precio))
        detalle_id += 1

cur.executemany("INSERT INTO detalle_pedido VALUES (?, ?, ?, ?, ?)", detalles)

con.commit()

# --- Resumen ---
print("Base de datos 'libreria.db' creada correctamente.")
print(f"  Clientes: {len(clientes)}")
print(f"  Libros: {len(libros)}")
print(f"  Pedidos: {len(pedidos)}")
print(f"  Líneas de detalle: {len(detalles)}")

con.close()

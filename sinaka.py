# Consola simple para registrar usuario y elegir canción de Sinaka

# Lista de canciones de Sinaka
canciones = [
    "1. Mi Última Carta",
    "2. Te Extraño",
    "3. No Te Vayas",
    "4. Me Haces Falta",
    "5. Dime Qué Hago"
]

print("=== Registro de Usuario ===")
nombre = input("Ingresa tu nombre: ")
edad = input("Ingresa tu edad: ")
rut = input("Ingresa tu RUT: ")

print("\n=== Canciones de Sinaka ===")
for c in canciones:
    print(c)

opcion = int(input("\nElige una canción escribiendo su número: "))

if 1 <= opcion <= len(canciones):
    cancion_elegida = canciones[opcion - 1]
else:
    cancion_elegida = "Opción no válida"

print("\n=== Resultado ===")
print(f"Nombre: {nombre}")
print(f"Edad: {edad}")
print(f"RUT: {rut}")
print(f"Canción elegida: {cancion_elegida}")

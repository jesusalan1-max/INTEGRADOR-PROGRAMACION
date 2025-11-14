import csv


# PROYECTO: Gestión de países con Python
# Autor: Alan De Dominicis
# Materia: Programación 1



# FUNCIONES PARA LEER LOS DATOS DEL CSV

def leer_csv(ruta_archivo):
    """
    Esta función abre el archivo CSV, lee los datos y los guarda en una lista de diccionarios.
    Cada país tendrá: nombre, población, superficie y continente.
    """
    paises = []
    try:
        with open(ruta_archivo, encoding="utf-8") as archivo:
            lector = csv.DictReader(archivo)
            for fila in lector:
                try:
                    pais = {
                        "nombre": fila["nombre"],
                        "poblacion": int(fila["poblacion"]),
                        "superficie": int(fila["superficie"]),
                        "continente": fila["continente"]
                    }
                    paises.append(pais)
                except ValueError:
                    print("Error: uno de los datos no tiene el formato correcto.")
    except FileNotFoundError:
        print("No se encontró el archivo CSV.")
    return paises



# FUNCIONES DE BÚSQUEDA Y FILTRO

def buscar_pais(paises, nombre):
    """
    Busca países por nombre (aunque sea una parte del nombre).
    Devuelve una lista con los que coinciden.
    """
    resultados = []
    for pais in paises:
        if nombre.lower() in pais["nombre"].lower():
            resultados.append(pais)
    return resultados


def filtrar_por_continente(paises, continente):
    """
    Devuelve los países que pertenecen a un continente determinado.
    """
    filtrados = []
    for pais in paises:
        if pais["continente"].lower() == continente.lower():
            filtrados.append(pais)
    return filtrados


def filtrar_por_poblacion(paises, min_pob, max_pob):
    """
    Devuelve los países que tienen una población entre dos valores.
    """
    resultado = []
    for pais in paises:
        if min_pob <= pais["poblacion"] <= max_pob:
            resultado.append(pais)
    return resultado


def filtrar_por_superficie(paises, min_sup, max_sup):
    """
    Devuelve los países cuya superficie está entre dos valores.
    """
    resultado = []
    for pais in paises:
        if min_sup <= pais["superficie"] <= max_sup:
            resultado.append(pais)
    return resultado



# FUNCIONES DE ORDENAMIENTO

def ordenar_paises(paises, clave, descendente=False):
    """
    Ordena los países por nombre, población o superficie.
    """
    return sorted(paises, key=lambda x: x[clave], reverse=descendente)



# FUNCIONES DE ESTADÍSTICAS

def pais_mayor_poblacion(paises):
    return max(paises, key=lambda x: x["poblacion"])

def pais_menor_poblacion(paises):
    return min(paises, key=lambda x: x["poblacion"])

def promedio_poblacion(paises):
    total = 0
    for p in paises:
        total += p["poblacion"]
    return total / len(paises)

def promedio_superficie(paises):
    total = 0
    for p in paises:
        total += p["superficie"]
    return total / len(paises)

def cantidad_por_continente(paises):
    """
    Cuenta cuántos países hay por cada continente.
    """
    conteo = {}
    for p in paises:
        cont = p["continente"]
        if cont in conteo:
            conteo[cont] += 1
        else:
            conteo[cont] = 1
    return conteo


# FUNCIONES AUXILIARES

def mostrar_paises(lista):
    """
    Muestra los países en una lista con formato simple.
    """
    for p in lista:
        print(f"- {p['nombre']} | {p['continente']} | {p['poblacion']:,} hab | {p['superficie']:,} km²")


def mostrar_menu():
    """
    Muestra el menú principal del programa.
    """
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Buscar país")
    print("2. Filtrar países")
    print("3. Ordenar países")
    print("4. Ver estadísticas")
    print("5. Salir")



# FUNCIÓN PRINCIPAL DEL PROGRAMA



def main():
    paises = leer_csv("paises.csv")

    if not paises:
        print("No se pudieron cargar los datos.")
        return

    while True:
        mostrar_menu()
        opcion = input("Elija una opción: ")

        
        # 1. Buscar país
        
        if opcion == "1":
            nombre = input("Ingrese el nombre o parte del nombre del país: ")
            resultado = buscar_pais(paises, nombre)
            if resultado:
                print("\nPaíses encontrados:")
                mostrar_paises(resultado)
            else:
                print("No se encontraron países con ese nombre.")

        
        # 2. Filtrar países
        
        elif opcion == "2":
            print("\n=== FILTROS DISPONIBLES ===")
            print("1. Por continente")
            print("2. Por rango de población")
            print("3. Por rango de superficie")
            subop = input("Elija una opción: ")

            if subop == "1":
                cont = input("Ingrese el continente: ")
                filtrados = filtrar_por_continente(paises, cont)
                if filtrados:
                    mostrar_paises(filtrados)
                else:
                    print("No se encontraron países en ese continente.")

            elif subop == "2":
                try:
                    min_p = int(input("Población mínima: "))
                    max_p = int(input("Población máxima: "))
                    filtrados = filtrar_por_poblacion(paises, min_p, max_p)
                    if filtrados:
                        mostrar_paises(filtrados)
                    else:
                        print("No se encontraron países en ese rango.")
                except ValueError:
                    print("Error: debe ingresar números válidos.")

            elif subop == "3":
                try:
                    min_s = int(input("Superficie mínima: "))
                    max_s = int(input("Superficie máxima: "))
                    filtrados = filtrar_por_superficie(paises, min_s, max_s)
                    if filtrados:
                        mostrar_paises(filtrados)
                    else:
                        print("No se encontraron países en ese rango.")
                except ValueError:
                    print("Error: debe ingresar números válidos.")
            else:
                print("Opción inválida.")

        
        # 3. Ordenar países
        
        elif opcion == "3":
            print("\n=== ORDENAR POR ===")
            print("1. Nombre")
            print("2. Población")
            print("3. Superficie")
            subop = input("Elija una opción: ")
            descendente = input("¿Desea orden descendente? (s/n): ").lower() == "s"

            if subop == "1":
                clave = "nombre"
            elif subop == "2":
                clave = "poblacion"
            elif subop == "3":
                clave = "superficie"
            else:
                print("Opción inválida.")
                continue

            ordenados = ordenar_paises(paises, clave, descendente)
            mostrar_paises(ordenados)

        
        # 4. Estadísticas
        
        elif opcion == "4":
            print("\n=== ESTADÍSTICAS ===")
            mayor = pais_mayor_poblacion(paises)
            menor = pais_menor_poblacion(paises)
            prom_p = promedio_poblacion(paises)
            prom_s = promedio_superficie(paises)
            conteo = cantidad_por_continente(paises)

            print(f"País con mayor población: {mayor['nombre']} ({mayor['poblacion']:,} hab)")
            print(f"País con menor población: {menor['nombre']} ({menor['poblacion']:,} hab)")
            print(f"Promedio de población: {prom_p:,.0f} hab")
            print(f"Promedio de superficie: {prom_s:,.0f} km²")
            print("\nCantidad de países por continente:")
            for cont, cant in conteo.items():
                print(f"- {cont}: {cant}")

        
        # 5. Salir
        
        elif opcion == "5":
            print("Gracias por usar el programa. ¡Hasta luego!")
            break

        else:
            print("Opción inválida, intente nuevamente.")



# EJECUCIÓN PRINCIPAL

if __name__ == "__main__":
    main()


"""
Calculadora de impacto energetico y ambiental.
Calcula el consumo de energia, las emisiones de CO2 y la eficiencia
de un auto electrico, un auto de gasolina y una bicicleta, mostrando
los resultados en la termial y guardandolos en un archivo de texto.
"""

# Biblioteca.
import os
"""Aqui se crea una ruta para que el archivo .txt resultados,
funcione asi se este ejecutando desde otra carpeta.
"""

RUTA_RESULTADOS = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "resultados.txt",
)
""" os.path.abspath(__file__) Es para la ubicacion del archivo,
proyectoprogram.py, os.path.dirname() con este obtengo la ruta,
absoluta del archivo,os.path.join(.. , "resultados.txt") con este, 
obtengo la carpeta que tiene este archivo,__file__ gracias a este,
siempre se guarda junto al programa sin importar desde donde se inicie.
"""
separador = "............................................................."

"""
---funciones de calculo---
"""

def conversion_energia(
    distancia_carro,
    rendimiento_gasolina,
    consumo_electrico,
    kcal_bicicleta,
    distancia_bicicleta,
):
    """
    (Hace uso de: operadores, funciones, listas)
    recibe: distancia_carro float, rendimiento_gasolina float,
        consumo_electrico float, kcal_bicicleta float,
        distancia_bicicleta float.
    Calcula la energia consumida (kWh), las emisiones de CO2 (kg) y la
    eficiencia (kWh/km) de un auto de gasolina, un auto electrico y
    una bicicleta.
    devuelve: una lista con los 9 resultados (float).
    """
   
    litros_gasolina = distancia_carro / rendimiento_gasolina
    energia_gasolina = litros_gasolina * 8.9
    emisiones_co2_gasolina = litros_gasolina * 2.31
   
    energia_auto_electrico = distancia_carro * consumo_electrico
    emisiones_co2_auto_electrico = energia_auto_electrico * 0.45
   
    energia_bicicleta = kcal_bicicleta * 0.001163
    emision_bicicleta = energia_bicicleta * 0.0
   
    eficiencia_auto_gasolina = energia_gasolina / distancia_carro
    eficiencia_auto_electrico = consumo_electrico
    eficiencia_bicicleta = energia_bicicleta / distancia_bicicleta

    """
    Se guardan los resultados en una lista para usarlos facilmente. 
    """
    return [
        energia_bicicleta,
        energia_gasolina,
        energia_auto_electrico,
        emision_bicicleta,
        emisiones_co2_gasolina,
        emisiones_co2_auto_electrico,
        eficiencia_auto_gasolina,
        eficiencia_auto_electrico,
        eficiencia_bicicleta
    ]


def calculo_carro_electrico(distancia_carro, consumo_electrico):
    """
    (Hace uso de: operadores, funciones, listas)
    recibe: distancia_carro float, consumo_electrico float.
    Calcula el consumo electrico (kWh), las emisiones de CO2 (kg) y
    la eficiencia (kWh/km) de un carro electrico.
    devuelve: Una lista con consumo, emisiones y eficiencia (float).
    """
    consumo = distancia_carro * consumo_electrico
    emisiones = consumo * 0.45
    eficiencia = consumo_electrico
    return [consumo, emisiones, eficiencia]


def calculo_carro_gasolina(distancia_carro, rendimiento_gasolina):
    """
    (Hace uso de: operadores, funciones, listas)
    recibe: distancia_carro float, rendimiento_gasolina float.
    Calcula los litros consumidos, la energia (kWh), las emisiones de
    CO2 (kg) y la eficiencia (kWh/km) de un carro de gasolina.
    devuelve: lista con litros, energia, emisiones y eficiencia (float).
    """
    litros = distancia_carro / rendimiento_gasolina
    energia = litros * 8.9
    emisiones = litros * 2.31
    eficiencia = energia / distancia_carro
    return [litros, energia, emisiones, eficiencia]


def calculo_bicicleta(kcal_bicicleta, distancia_bicicleta):
    """
    (Hace uso de: operadores, funciones, listas)
    recibe: kcal_bicicleta float, distancia_bicicleta float.
    Calcula la energia consumida (kWh), las emisiones de CO2 (kg) y
    la eficiencia (kWh/km) de una bicicleta.
    devuelve: lista con energia, emisiones y eficiencia (float).
    """
    energia = kcal_bicicleta * 0.001163
    emisiones = 0.0
    eficiencia = energia / distancia_bicicleta
    return [energia, emisiones, eficiencia]

"""
---funcion de apoyo---
"""

def debe_ser_mayor_a_cero (numeros):
    """
    (Hace uso de: funciones, ciclos while, recibe datos)
    recibe: numeros cadena de texto.
    Solicita un numero al usuario y le sigue preguntando hasta
    que el numero ingresado sea mayor a cero.
    devuelve: valor numerico validado (float).
    """
    valor = float(input(numeros))
    while valor <= 0:
        print("El numero debe ser mayor a cero.")
        valor = float(input(numeros))
    return valor

"""
---Parte principal del programa--
"""

"""
Este es el menu de opciones donde el usuario o persona,
que quiera usar la calculadora ecologica tendra que,
escoger dentro de las opciones cual quiere usar del 1 al 4.
La variable menu_opciones guarda las opciones en,
una lista que posteriormente se usa,
para que se ejecute la opcion que el usuario elegia.
"""
# Inicializacion de menu y lectura de opcion
menu_opciones = [
    "1) Carro electrico",
    "2) Carro de gasolina",
    "3) Bicicleta", 
    "4) Las 3 opciones"
    ]

"""
Se imprime el mensaje de bienvenida para que el usuario,
eliga la opcion que quiera.
Aqui se hizo la modificacion de que se puedan escibir,
las opciones en vez de solo usar los numeros, y
asi mismo se uso el manejo de strings al modificar,
el input escrito del usuario para que,
no lo tenga que escribir de manera exacta como se menciona.
"""
print("Bienvenido, ¿Que quieres calcular?")
for opcion_menu in menu_opciones:
    print(opcion_menu)
print("Tambien puedes escribir: electrico, gasolina, bicicleta o todas.")
entrada_opcion = input("Elige una opcion: ").strip().lower()

"""
Con la ayuda de un diccionario se guarda el valor,
de las variables para que asi coincida,
tanto como escrito como al poner el numero deseado.
"""
opcion = {
    "1": 1,
    "2": 2,
    "3": 3,
    "4": 4,
    "electrico": 1,
    "eléctrico": 1,
    "gasolina": 2,
    "bicicleta": 3,
    "todas": 4,
# Con la ayuda de .get obtengo el valor asociado a la opcion que se requiera.
}.get(entrada_opcion)

"""
En esta primera opcion que seria la del calculo del,
carro electrico se despelgan ahora, preguntas para el usuario,
referentes a los datos que se tienen sobre el carro electrico,
para su calculo y asi una vez el usuario proporciona los datos,
se ejecuta el calculo devuelve el resultado en la terminal y 
tambien se guardan en el archivo de resultados.txt
"""
# Evaluacion segun la opcion elegida
if opcion == 1:
    print(separador)
    print("Aqui se calcula el carro electrico.")
    print(separador)

    distancia_carro = debe_ser_mayor_a_cero (
        "¿Cual fue la distancia total en carro (km)?: "
        )
    consumo_electrico = debe_ser_mayor_a_cero (
        "¿Cual es el consumo promedio del auto electrico (kWh/km)?: "
        )
    consumo, emisiones, eficiencia = calculo_carro_electrico(
        distancia_carro, consumo_electrico
        )
    print (separador)
    print(f"El consumo de electricidad es: {consumo:.3f} kWh")
    print(f"Las emisiones de CO2 del auto electrico son: {emisiones:.3f} kg")
    print(f"La eficiencia del auto electrico es: {eficiencia:.3f} kWh/km")
    print (separador)

    """ 
    Con encoding="utf-8" me ayudo para mantener acentos.
    Ahora para parte final de las opciones paso al manejo de archivos,
    donde uso with open para hacer uso de la ruta antes definida donde,
    los resultados de los calculos anteriores pasaran a guardarse,
    ahora en un arhivo de texto .txt, el uso de "a" de append es,
    para que el programa pueda abrir y hacer los cambios necesarios,
    al archivo para agregar los resultados, donde si el archivo,
    no existe entonces lo crea, y no borra ni sobreescribe,
    cualquier contenido anterior.
    se usa el formato f.3f para que se guarden solo 3 decimales,
    y /n para un salto de linea.
    """
    # Guardar resultados en archivo.
    with open(RUTA_RESULTADOS, "a", encoding="utf-8") as archivo:
        archivo.write("Carro electrico:\n")
        archivo.write(f"Consumo: {consumo:.3f} kWh\n")
        archivo.write(f"CO2: {emisiones:.3f} kg\n")
        archivo.write(f"Eficiencia: {eficiencia:.3f} kWh/km\n")
        archivo.write(f"{separador}\n")
    print(f"Resultado ahora guardado en {RUTA_RESULTADOS}")

    """
    En esta segunda opcion que seria la del calculo del carro,
    de gasolina se despelgan ahora, preguntas para el usuario,
    referentes a los datos que se tienen sobre el carro de gasolina,
    para su calculo y asi una vez el usuario proporciona los datos,
    se ejecuta el calculo devuelve el resultado en la terminal
    y tambien se guarda en el archivo de resultados.txt
    """
elif opcion == 2:
    print(separador)
    print("Aqui se calcula el carro de gasolina.")
    print(separador)
    
    distancia_carro = debe_ser_mayor_a_cero (
        "¿Cual fue la distancia total en carro (km)?: "
        )
    rendimiento_gasolina = debe_ser_mayor_a_cero (
        "¿Cual es el rendimiento del carro de gasolina (km/L)?: "
        )
    litros, energia, emisiones, eficiencia = calculo_carro_gasolina(
        distancia_carro,rendimiento_gasolina
        )

    print(separador)
    print(f"El consumo de gasolina es: {litros:.3f} L")
    print(f"La energia consumida es: {energia:.3f} kWh")
    print(f"Las emisiones de CO2 del carro de gasolina son: {emisiones:.3f} kg")
    print(f"La eficiencia del auto de gasolina es: {eficiencia:.3f} kWh/km")
    print(separador)

    with open(RUTA_RESULTADOS, "a", encoding="utf-8") as archivo:
        archivo.write("Carro de gasolina:\n")
        archivo.write(f"Consumo: {litros:.3f} L\n")
        archivo.write(f"Energia: {energia:.3f} kWh\n")
        archivo.write(f"CO2: {emisiones:.3f} kg\n")
        archivo.write(f"Eficiencia: {eficiencia:.3f} kWh/km\n")
        archivo.write(f"{separador}\n")
    print(f"Resultado ahora guardado en {RUTA_RESULTADOS}")

    """
    En esta tercera opcion que seria la del calculo de,
    la bicicleta se despelgan ahora preguntas para el,
    usuario referentes a los datos que se tienen sobre la bicicleta,
    para su calculo y asi una vez el usuario proporciona los datos,
    se ejecuta el calculo devuelve el resultado en la terminal y 
    tambien se guarda en el archivo de resultados.txt
    """
elif opcion == 3:
    print(separador)
    print("Aqui se calcula la bicicleta.")
    print(separador)

    kcal_bicicleta = debe_ser_mayor_a_cero (
        "¿Cuantas kcal consumiste o quemaste al usar la bicicleta?: "
        )
    distancia_bicicleta = debe_ser_mayor_a_cero (
        "¿Cual es la distancia recorrida en bicicleta (km)?: "
        )
    
    energia, emisiones, eficiencia = calculo_bicicleta(
        kcal_bicicleta, distancia_bicicleta
        )
    print(separador)
    print(f"El gasto especifico de la bicicleta es: {energia:.3f} kWh")
    print(f"Las emisiones de CO2 de la bicicleta son: {emisiones:.3f} kg")
    print(f"La eficiencia de la bicicleta es: {eficiencia:.3f} kWh/km")
    print(separador)

    with open(RUTA_RESULTADOS, "a", encoding="utf-8") as archivo:
        archivo.write("Bicicleta:\n")
        archivo.write(f"Energia: {energia:.3f} kWh\n")
        archivo.write(f"CO2: {emisiones:.3f} kg\n")
        archivo.write(f"Eficiencia: {eficiencia:.3f} kWh/km\n")
        archivo.write(f"{separador}\n")
    print(f"Resultado ahora guardado en {RUTA_RESULTADOS}")

    """
    En esta cuarta opcion que seria la del calculo de,
    las 3 opciones se despelgan ahora preguntas para el,
    usuario referentes a todos los datos que se tengan sobre las opciones,
    para su calculo y asi una vez el usuario proporciona los datos,
    se ejecuta el calculo devuelve el resultado en la terminal y 
    tambien se guarda en el archivo de resultados.txt
    """
elif opcion == 4:
    print(separador)
    print("Aqui se calculan las 3 opciones")
    print(separador)

    distancia_carro = debe_ser_mayor_a_cero (
        "¿Cual es la distancia total del trayecto en carro (km)?: "
        )
    distancia_bicicleta = debe_ser_mayor_a_cero (
        "¿Cual es la distancia recorrida en bicicleta (km)?: "
        )
    rendimiento_gasolina = debe_ser_mayor_a_cero (
        "¿Cual es el rendimiento del vehiculo de gasolina (km/L)?: "
        )
    consumo_electrico = debe_ser_mayor_a_cero (
        "¿Cual es el consumo promedio del auto electrico (kWh/km)?: "
        )
    kcal_bicicleta = debe_ser_mayor_a_cero (
        "¿Cuantas kcal se gastaron al usar la bicicleta?: "
        )
    print(separador)

    """
    Aqui se guardan ahora los resultados de los calculos en, 
    la variable, resultados, para despues guardarlos por separado en:
    B, G, E, emision_bicicleta, CO2, CO2_E, 
    eficiencia_gas, eficiencia_electrico, eficiencia_bicicleta,
    posteriormente pasan a una matriz y ahi se muestran en,
    la termial en el calculo final.
    """
    resultados = conversion_energia(
        distancia_carro,
        rendimiento_gasolina,
        consumo_electrico,
        kcal_bicicleta,
        distancia_bicicleta,
    )
    (
        energia_bicicleta,
        energia_gasolina,
        energia_electrico,
        emision_bicicleta,
        co2_gasolina,
        co2_electrico,
        eficiencia_gasolina,
        eficiencia_electrico,
        eficiencia_bicicleta,
    ) = resultados

    print(separador)
    matriz_resultados = [
        ["Gasolina", energia_gasolina, co2_gasolina, eficiencia_gasolina],
        ["Eléctrico", energia_electrico, co2_electrico, eficiencia_electrico],
        ["Bicicleta",energia_bicicleta,emision_bicicleta,eficiencia_bicicleta],
        ]
    
    print("Vehiculo,  Energía (kWh),  CO2 (kg),  Eficiencia (kWh/km)")
    for i in matriz_resultados:
        print(i[0], f"{i[1]:.3f}, {i[2]:.3f}, {i[3]:.3f}")
    print(separador)

    with open(RUTA_RESULTADOS, "a", encoding="utf-8") as archivo:
        for i in matriz_resultados:
            archivo.write(
                f"{i[0]} | Energia: {i[1]:.3f} kWh | "
                f"CO2: {i[2]:.3f} kg | "
                f"Eficiencia: {i[3]:.3f} kWh/km\n"
            )
        archivo.write(f"{separador}\n")
    print(f"Resultados ahora guardados en {RUTA_RESULTADOS}")

    """
    Finalmente aqui es la ultima opcion donde si,
    no elige el usuario niguna de las 4,
    o de manera escrita entonces el programa le hace saber,
    que no hay esa opcion y eliga otra.
    """
else:
    print("No hay esa opcion, asi que elige otra del 1 al 4.")
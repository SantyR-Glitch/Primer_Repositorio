"""Aqui se crea una ruta para que el archivo txt de resultados funcione asi se este,
ejecutando de otra carpeta
"""
import os
""" os.path.abspath(__file__) Es para la ubicacion del archivo proyectoprogram.py,
os.path.dirname() con este obtengo la ruta absoluta del archivo,
os.path.join(.. , "resultados.txt") con este obtengo la carpeta que tiene este archivo,
__file__ gracias a este siempre se guarda junto al programa sin importar desde donde 
se inicie
"""
RUTA_RESULTADOS = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "resultados.txt",
)

""" 
Esta Funcion: def conversion_energia(Dc, Rg, Ae, Cc, Db),calcula la eficienica, 
energia consumida y las emisiones de CO2,
de un auto de gasolina uno electrico y una bicicleta.
"""
def conversion_energia(Dc, Rg, Ae, Cc, Db):

    """
La variable litros_gasolina usa las variables Dc y Rg para calcular los litros de, 
gasolina consumidos para usarlos en la funcion de abajo del calculo de,
su consumo de Energia y se mutiplica por 8.9,
para pasarlos a kWh, donde Dc se refiere a la distancia recorrida 
y Rg al rendimiento de Km/L. 
    """
    litros_gasolina = Dc / Rg
    energia_gasolina = litros_gasolina * 8.9

    """
Despues se calcula emisones_co2_gasolina que indica en kg cuanto CO2 produce.
Se usa la variable anteriormente descrita que es litros_gasolina,
cantidad de litros usados y se multiplica por 2.31 para,
convertirlo y asi obtener el dato sobre las emisiones de CO2.
    """
    emisiones_co2_gasolina = litros_gasolina * 2.31

    """
La variable energia_auto_electrico nos indica que tanto se consumio en kWh y 
usa Dc mutiplicandola por Ae donde es Distancia Recorrida por, 
el consumo promedio del auto electrico kWh/km respectivamente.
    """
    energia_auto_electrico = Dc * Ae

    """
La variable emisiones_co2_auto_electrico nos indica las emisones de CO2 del carro electrico,
en Kg y por eso se mutiplica por 0.45.
    """
    emisiones_co2_auto_electrico = energia_auto_electrico * 0.45

    """
La variable energia_bicicleta indica la energia consumida de la bicicleta que es, 
Cc que son las kcal quemadas por 0.001163 constante el numero para la energia en kWh.
    """
    energia_bicicleta = Cc * 0.001163

    """
La variable emision_bicicleta es para calcular las emsiones de CO2 de la bici, y 
se hace mediante la variable anterior energia_bicicleta * 0.0 ya que, 
la bicicleta no genera emisiones de CO2.
    """
    emision_bicicleta = energia_bicicleta * 0.0

    """
La variable eficiencia_energia_kWh_entre_km_auto_gas se refiere a la eficiencia en kWh/Km,
para medir que tanto vale la pena, usando energia_gasolina / Dc que son la energia en,
kWh de carro de gasolina entre la distancia recorrida total.
    """
    eficiencia_energia_kWh_entre_km_auto_gas = energia_gasolina / Dc

    """
La variable eficiencia_energia_kWh_entre_km_auto_electrico se refiere a la eficiencia, 
en kWh del auto electrico y se usa = Ae porque la variable ya esta en kWh/Km.
    """
    eficiencia_energia_kWh_entre_km_auto_electrico = Ae

    """
La variable eficiencia_energia_kWh_entre_km_bicicleta se refiere a kWh/Km de la bici,
donde usa energia_bicicleta / Db que es la energia de la bici ya en kWh y la distancia.
    """
    eficiencia_energia_kWh_entre_km_bicicleta = energia_bicicleta / Db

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
    eficiencia_energia_kWh_entre_km_auto_gas,
    eficiencia_energia_kWh_entre_km_auto_electrico,
    eficiencia_energia_kWh_entre_km_bicicleta
    ]

"""
Esta Funcion def calculo_carro_electrico(dc, ae), es para calcular, 
solo el consumo, emisiones y eficiencia del carro electrico.
"""
def calculo_carro_electrico(dc, ae):
    consumo = dc * ae
    emisiones = consumo * 0.45
    eficiencia = ae
    return [consumo, emisiones, eficiencia]

"""
Esta Funcion def calculo_carro_gasolina(dc, rg), es para calcular solo el consumo, 
emisiones y eficiencia del carro de gasolina.
"""
def calculo_carro_gasolina(dc, rg):
    litros = dc / rg
    energia = litros * 8.9
    emisiones = litros * 2.31
    eficiencia = energia / dc
    return [litros, energia, emisiones, eficiencia]

"""
Esta Funcion def calculo_bicicleta(cc, db), es para calcular solo el consumo, emisiones y 
eficiencia de la bicicleta.
"""
def calculo_bicicleta(cc, db):
    energia = cc * 0.001163
    emisiones = 0.0
    eficiencia = energia / db
    return [energia, emisiones, eficiencia]

"""
Esta funcion se usa para verificar que los valores sean mayores a 0,
y que asi se puedan usar esos numeros en las funciones para hacer los calculos.
"""
def debe_ser_mayor_a_cero (numeros):
    valor = float(input(numeros))
    while valor <= 0:
        print("El numero debe ser mayor a cero.")
        valor = float(input(numeros))
    return valor

"""
Este es el menu de opciones donde el usuario o persona que quiera usar la calculadora,
ecologica tendra que escoger dentro de las opciones cual quiere usar del 1 al 4.
La variable menu_opciones guarda las opciones en una lista que posteriormente se usa,
para que se ejecute la opcion que el usuario elegia.
"""
menu_opciones = [
    "1) Carro electrico",
    "2) Carro de gasolina",
    "3) Bicicleta", 
    "4) Las 3 opciones"
    ]

"""
Se imprime el mensaje de bienvenida para que el usuario eliga la opcion que quiera.
Aqui se hizo la modificacion de que se puedan escibir las opciones en vez de solo usar,
los numeros y asi mismo se uso el manejo de strings al modificar el input escrito,
que de el usuario para que no lo tenga que escribir de manera exacta como se menciona.
"""
print("Bienvenido, ¿Que quieres calcular?")
for opcion_menu in menu_opciones:
    print(opcion_menu)
print("Tambien puedes escribir: electrico, gasolina, bicicleta o todas.")
entrada_opcion = input("Elige una opcion: ").strip().lower()

"""
Con la ayuda de un diccionario se guarda el valor de las variables para que asi coincida,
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
Aqui dependiendo de la opcion que se haya seleccionado al inicio es que se ejecutara alguna.
La parte del print de print("............................................................."),
es solo por estetica.
"""

"""
En esta primera opcion que seria la del calculo del carro electrico se despelgan ahora,
preguntas para el usuario referentes a los datos que se tienen sobre el carro electrico,
para su calculo y asi una vez el usuario proporciona los datos se ejecuta el calculo,
devuelve el resultado en la terminal y tambien se guarda en el archivo de resultados.txt
"""
if opcion == 1:
    print(".............................................................")
    print("Aqui se calcula el carro electrico.")
    print(".............................................................")

    """
Aqui primero se pregunta cual fue la distancia total del carro electrico en Km,
una vez se obtiene pasa primero por la funcion debe_ser_mayor_a_cero que,
evalua si el valor que puso el usuario es valido para los calculos y si no lo es,
entonces se lo hace saber ya que asi no se pueden proceder con los calculos.
Una vez el valor es validado se guarda en la variable dc.
    """
    dc = debe_ser_mayor_a_cero ("¿Cual fue la distancia total en carro (km)?: ")

    """
Despues aqui se pregunta cual fue el consumo promedio del carro electrico en kWh/Km,
una vez se obtiene pasa primero por la funcion debe_ser_mayor_a_cero que,
evalua si el valor que puso el usuario es valido para los calculos y si no lo es,
entonces se lo hace saber ya que asi no se pueden proceder con los calculos.
Una vez el valor es validado se guarda en la variable ae.
    """
    ae = debe_ser_mayor_a_cero ("¿Cual es el consumo promedio del auto electrico (kWh/km)?: ")

    """
Aqui se guardan ahora los resultados de los calculos en, consumo, emisiones y eficiencia,
posteriormente pasan a ser mostrados en la termial el calculo final.
Se usa el formato f.3f para que se guarden solo 3 decimales.
    """
    consumo, emisiones, eficiencia = calculo_carro_electrico(dc, ae)
    print(".............................................................")
    print(f"El consumo de electricidad es: {consumo:.3f} kWh")
    print(f"Las emisiones de CO2 del auto electrico son: {emisiones:.3f} kg")
    print(f"La eficiencia del auto electrico es: {eficiencia:.3f} kWh/km")
    print(".............................................................")

    """ 
Con encoding="utf-8" me ayudo para mantener acentos.
Ahora para parte final de la opcion 1 paso al manejo de archivos,
donde uso with open para hacer uso de la ruta antes definida donde,
los resultados de los calculos anteriores pasaran a guardarse ahora en un arhivo de texto,
.txt, el uso de "a" de append es para que el programa pueda abrir y 
hacer los cambios necesarios al archivo para agregar los resultados, donde si el archivo,
no existe entonces lo crea, y no borra ni sobreescribe cualquier contenido anterior.
se usa el formato f.3f para que se guarden solo 3 decimales y /n para un salto de linea.
    """
    with open(RUTA_RESULTADOS, "a", encoding="utf-8") as archivo:
        archivo.write("Carro electrico:\n")
        archivo.write(f"Consumo: {consumo:.3f} kWh\n")
        archivo.write(f"CO2: {emisiones:.3f} kg\n")
        archivo.write(f"Eficiencia: {eficiencia:.3f} kWh/km\n")
        archivo.write(".............................................................\n")
    print(f"Resultado ahora guardado en {RUTA_RESULTADOS}")

    """
En esta segunda opcion que seria la del calculo del carro de gasolina se despelgan ahora,
preguntas para el usuario referentes a los datos que se tienen sobre el carro de gasolina,
para su calculo y asi una vez el usuario proporciona los datos se ejecuta el calculo,
devuelve el resultado en la terminal y tambien se guarda en el archivo de resultados.txt
    """
elif opcion == 2:
    print(".............................................................")
    print("Aqui se calcula el carro de gasolina.")
    print(".............................................................")
    """
Aqui primero se pregunta cual fue la distancia total del carro de gaslonia en Km,
una vez se obtiene pasa primero por la funcion debe_ser_mayor_a_cero que,
evalua si el valor que puso el usuario es valido para los calculos y si no lo es,
entonces se lo hace saber ya que asi no se pueden proceder con los calculos.
Una vez el valor es validado se guarda en la variable dc.
    """
    dc = debe_ser_mayor_a_cero ("¿Cual fue la distancia total en carro (km)?: ")

    """
Luego aqui se pregunta cual fue el rendimiento del carro de gasolina en Km/L,
una vez se obtiene pasa primero por la funcion debe_ser_mayor_a_cero que,
evalua si el valor que puso el usuario es valido para los calculos y si no lo es,
entonces se lo hace saber ya que asi no se pueden proceder con los calculos.
Una vez el valor es validado se guarda en la variable rg.
    """
    rg = debe_ser_mayor_a_cero ("¿Cual es el rendimiento del carro de gasolina (km/L)?: ")

    """
Aqui se guardan ahora los resultados de los calculos en, litros, energia, emisiones y 
eficiencia, posteriormente pasan a ser mostrados en la termial el calculo final.
Se usa el formato f.3f para que se guarden solo 3 decimales.
    """
    litros, energia, emisiones, eficiencia = calculo_carro_gasolina(dc, rg)
    print(".............................................................")
    print(f"El consumo de gasolina es: {litros:.3f} L")
    print(f"La energia consumida es: {energia:.3f} kWh")
    print(f"Las emisiones de CO2 del carro de gasolina son: {emisiones:.3f} kg")
    print(f"La eficiencia del auto de gasolina es: {eficiencia:.3f} kWh/km")
    print(".............................................................")

    """ 
Con encoding="utf-8" me ayudo para mantener acentos.
En la parte final de la opcion 2 paso al manejo de archivos,
donde uso with open para hacer uso de la ruta antes definida donde,
los resultados de los calculos anteriores pasaran a guardarse ahora en un arhivo de texto,
.txt, el uso de "a" de append es para que el programa pueda abrir y 
hacer los cambios necesarios al archivo para agregar los resultados, donde si el archivo,
no existe entonces lo crea, y no borra ni sobreescribe cualquier contenido anterior.
se usa el formato f.3f para que se guarden solo 3 decimales y /n para un salto de linea.
    """
    with open(RUTA_RESULTADOS, "a", encoding="utf-8") as archivo:
        archivo.write("Carro de gasolina:\n")
        archivo.write(f"Consumo: {litros:.3f} L\n")
        archivo.write(f"Energia: {energia:.3f} kWh\n")
        archivo.write(f"CO2: {emisiones:.3f} kg\n")
        archivo.write(f"Eficiencia: {eficiencia:.3f} kWh/km\n")
        archivo.write(".............................................................\n")
    print(f"Resultado ahora guardado en {RUTA_RESULTADOS}")

    """
En esta tercera opcion que seria la del calculo de la bicicleta se despelgan ahora,
preguntas para el usuario referentes a los datos que se tienen sobre la bicicleta,
para su calculo y asi una vez el usuario proporciona los datos se ejecuta el calculo,
devuelve el resultado en la terminal y tambien se guarda en el archivo de resultados.txt
    """
elif opcion == 3:
    print(".............................................................")
    print("Aqui se calcula la bicicleta.")
    print(".............................................................")

    """
En esta primer variable se pregunta cuantas kcal se quemaron al usar la bicicleta,
una vez se obtiene pasa primero por la funcion debe_ser_mayor_a_cero que,
evalua si el valor que puso el usuario es valido para los calculos y si no lo es,
entonces se lo hace saber ya que asi no se pueden proceder con los calculos.
Una vez el valor es validado se guarda en la variable cc.
    """
    cc = debe_ser_mayor_a_cero ("¿Cuantas kcal consumiste o quemaste al usar la bicicleta?: ")

    """
Luego se pregunta al usuario cual fue la distancia recorrida en bicicleta en Km,
una vez se obtiene pasa primero por la funcion debe_ser_mayor_a_cero que,
evalua si el valor que puso el usuario es valido para los calculos y si no lo es,
entonces se lo hace saber ya que asi no se pueden proceder con los calculos.
Una vez el valor es validado se guarda en la variable db.
    """
    db = debe_ser_mayor_a_cero ("¿Cual es la distancia recorrida en bicicleta (km)?: ")
    
    """
Aqui se guardan ahora los resultados de los calculos en, energia, emisiones y eficiencia,
posteriormente pasan a ser mostrados en la termial el calculo final.
Se usa el formato f.3f para que se guarden solo 3 decimales.
    """
    energia, emisiones, eficiencia = calculo_bicicleta(cc, db)
    print(".............................................................")
    print(f"El gasto especifico de la bicicleta es: {energia:.3f} kWh")
    print(f"Las emisiones de CO2 de la bicicleta son: {emisiones:.3f} kg")
    print(f"La eficiencia de la bicicleta es: {eficiencia:.3f} kWh/km")
    print(".............................................................")

    """ 
Con encoding="utf-8" me ayudo para mantener acentos.
Aqui la parte final de la opcion 3 pasa al manejo de archivos,
donde uso with open para hacer uso de la ruta antes definida donde,
los resultados de los calculos anteriores pasaran a guardarse ahora en un arhivo de texto,
.txt, el uso de "a" de append es para que el programa pueda abrir y 
hacer los cambios necesarios al archivo para agregar los resultados, donde si el archivo,
no existe entonces lo crea, y no borra ni sobreescribe cualquier contenido anterior.
se usa el formato f.3f para que se guarden solo 3 decimales y /n para un salto de linea.
    """
    with open(RUTA_RESULTADOS, "a", encoding="utf-8") as archivo:
        archivo.write("Bicicleta:\n")
        archivo.write(f"Energia: {energia:.3f} kWh\n")
        archivo.write(f"CO2: {emisiones:.3f} kg\n")
        archivo.write(f"Eficiencia: {eficiencia:.3f} kWh/km\n")
        archivo.write(".............................................................\n")
    print(f"Resultado ahora guardado en {RUTA_RESULTADOS}")

    """
En esta cuarta opcion que seria la del calculo de las 3 opciones se despelgan ahora,
preguntas para el usuario referentes a todos los datos que se tengan sobre las opciones,
para su calculo y asi una vez el usuario proporciona los datos se ejecuta el calculo,
devuelve el resultado en la terminal y tambien se guarda en el archivo de resultados.txt
    """
elif opcion == 4:
    print(".............................................................")
    print("Aqui se calculan las 3 opciones")
    print(".............................................................")

    """
En esta primer variable se pregunta cual fue la distancia total del carro en km,
una vez se obtiene pasa primero por la funcion debe_ser_mayor_a_cero que,
evalua si el valor que puso el usuario es valido para los calculos y si no lo es,
entonces se lo hace saber ya que asi no se pueden proceder con los calculos.
Una vez el valor es validado se guarda en la variable Dc.
    """
    Dc = debe_ser_mayor_a_cero ("¿Cual es la distancia total del trayecto en carro (km)?: ")

    """
En esta segunda variable se pregunta cual fue la distancia total de la bicicleta en km,
una vez se obtiene pasa primero por la funcion debe_ser_mayor_a_cero que,
evalua si el valor que puso el usuario es valido para los calculos y si no lo es,
entonces se lo hace saber ya que asi no se pueden proceder con los calculos.
Una vez el valor es validado se guarda en la variable Db.
    """
    Db = debe_ser_mayor_a_cero ("¿Cual es la distancia recorrida en bicicleta (km)?: ")

    """
En esta tercer variable se pregunta cual es el rendimiento del carro de gasolina en km,
una vez se obtiene pasa primero por la funcion debe_ser_mayor_a_cero que,
evalua si el valor que puso el usuario es valido para los calculos y si no lo es,
entonces se lo hace saber ya que asi no se pueden proceder con los calculos.
Una vez el valor es validado se guarda en la variable Rg.
    """
    Rg = debe_ser_mayor_a_cero ("¿Cual es el rendimiento del vehiculo de gasolina (km/L)?: ")

    """
En esta cuarta variable se pregunta cual es el consumo promedio del 
carro de electrico en kWh/km, una vez se obtiene pasa primero por, 
la funcion debe_ser_mayor_a_cero que evalua si el valor que puso el usuario es valido,
para los calculos y si no lo es, entonces se lo hace saber ya que asi no,
se pueden proceder con los calculos.
Una vez el valor es validado se guarda en la variable Ae.
    """
    Ae = debe_ser_mayor_a_cero ("¿Cual es el consumo promedio del auto electrico (kWh/km)?: ")

    """
En esta quinta y ultima variable se pregunta cuantas kcal se gastaron en la bicicleta,
una vez se obtiene pasa primero por la funcion debe_ser_mayor_a_cero que,
evalua si el valor que puso el usuario es valido para los calculos y si no lo es, 
entonces se lo hace saber ya que asi no, se pueden proceder con los calculos.
Una vez el valor es validado se guarda en la variable Cc.
    """
    Cc = debe_ser_mayor_a_cero ("¿Cuantas kcal se gastaron al usar la bicicleta?: ")
    print(".............................................................")

    """
Aqui se guardan ahora los resultados de los calculos en, la variable, resultados,
para despues guardarlos por separado en, B, G, E, emision_bicicleta, CO2, CO2_E, 
eficiencia_gas, eficiencia_electrico, eficiencia_bicicleta,
posteriormente pasan a una matriz y ahi se muestran en la termial en el calculo final.
Se usa el formato f.3f para que se guarden solo 3 decimales.
    """
    resultados = conversion_energia(Dc, Rg, Ae, Cc, Db)
    B, G, E, emision_bicicleta, CO2, CO2_E, eficiencia_gas, eficiencia_electrico, eficiencia_bicicleta = resultados

    print(".............................................................")
    matriz_resultados = [
        ["Gasolina", G, CO2, eficiencia_gas],
        ["Eléctrico", E, CO2_E, eficiencia_electrico],
        ["Bicicleta", B, emision_bicicleta, eficiencia_bicicleta],
    ]
    print("Vehiculo,  Energía (kWh),  CO2 (kg),  Eficiencia (kWh/km)")
    for i in matriz_resultados:
        print(i[0], f"{i[1]:.3f}, {i[2]:.3f}, {i[3]:.3f}")
    print(".............................................................")

    """ 
Con encoding="utf-8" me ayudo para mantener acentos.
Esta parte final de la opcion 4 es el manejo de archivos,
donde uso with open para hacer uso de la ruta antes definida donde,
los resultados de los calculos anteriores pasaran a guardarse ahora en un arhivo de texto,
.txt, el uso de "a" de append es para que el programa pueda abrir y 
hacer los cambios necesarios al archivo para agregar los resultados, donde si el archivo,
no existe entonces lo crea, y no borra ni sobreescribe cualquier contenido anterior.
se usa el formato f.3f para que se guarden solo 3 decimales y /n para un salto de linea.
    """
    with open(RUTA_RESULTADOS, "a", encoding="utf-8") as archivo:
        for i in matriz_resultados:
            archivo.write(
                f"{i[0]} | Energia: {i[1]:.3f} kWh | "
                f"CO2: {i[2]:.3f} kg | "
                f"Eficiencia: {i[3]:.3f} kWh/km\n"
            )
        archivo.write(".............................................................\n")
    print(f"Resultados ahora guardados en {RUTA_RESULTADOS}")

    """
Finalmente aqui es la ultima opcion donde si lo elige el usuario niguna de las 4,
o de manera escrita entonces el programa le hace saber que no hay esa opcion y eliga otra.
    """
else:
    print("No hay esa opcion, asi que elige otra del 1 al 4.")
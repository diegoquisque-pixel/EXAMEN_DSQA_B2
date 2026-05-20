
import mysql.connector

conexion = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "123456789",
    database = "restaurante_db"
)
cursor = conexion.cursor()

print("=-=-=- BIENVENIDO AL GESTOR DE -=-=-=\n        **** RESTAURANTE **** \n")
while True:
    print("Elija alguna de las siguientes opciones")
    print("1-  Agregar un Platillo")
    print("2- Eliminar un Platillo")
    print("3- Mostrar catálogo de Menú")
    print("4- Salir del programa")

    opcion = input("Ingrese la Opcion deseada:")

    if opcion == "1":
       menu = input("Ingrese el nombre del platillo a agregar: ").strip()

       if menu:
        sql = "INSERT INTO menu (nombre) VALUES (%s)"
        valores = (menu,)
        cursor.execute(sql, valores)
        conexion.commit()

        print(f"Se agrego al Menu el platillo '{menu}' agregando al catalogo. \n")

       else:
        print("NO se pudo agregar un platillo vacio \n")

    elif opcion == "2":
            menu=input("Ingrese el nombre del Platillo a eliminar: ").strip()

            sql ="DELETE FROM menu WHERE nombre = %6"
            valores = (menu,)

            cursor.execute(sql,valores)

            conexion.commit()

            if cursor.rowcount > 0:
                print(f"Menú '{menu}' Eliminando del catalogo. \n")

            else:
             print(f"El menu '{menu}' no se encuentra en el catalogo.\n")


    elif opcion == "3":
             cursor.execute("SELECT id, nombre FROM menu")
             menus = cursor.fetchall()

             if len(menus) == 0:
                 print("El catalogo esta vacio, No hay platillo registrados. \n")

             else:
                 print("\n Catalogo de menu:")

             for menu in menus:
                 # menu[0] -> id
                 # menu[1] -> nombre
                 # algo asi recuerdo que funcionaba

                 print(f"{menu}")
             print()
    elif opcion == "4":
         print("Gracias por usar el sistema de restaurante. ¡ Hasta pronto !")


else:
 print("Opcion Invalida. ingrese un numero del 1 al 4. \n")

# cierre del cursor
cursor.close()
# cierre de la conexion con MYSQL
conexion.close()












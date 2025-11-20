import random
azar = random.randint(5,7)
match(azar):
    case 1:
        dia = "lunes"
    case 2:
        dia = "martes"
    case 3:
        dia = "miercoles"
    case 4:
        dia = "jueves"
    case 5:
        dia = "viernes"
    case 6:
        dia = "sabado"
    case 7:
        dia = "domingo"
print(dia)
while True:
    print(" ")
    print("bienvenido a la renta de EcoBike")
    print("1.alquier EcoBike")
    print("2.consultar tarifas")
    print("3.pagar")
    print("4.salir")

    menu = int(input("ingrese una opcion valida: "))

    match(menu):
        case 1:
            print("que tipo de ecoBike vas a alquilar: ")
            print("1.estandar")
            print("2.premium")
            opcion_ecoBike= int(input("ingrese una opcion valida: "))
            if(opcion_ecoBike == 1):
                opcion_ecoBike = "estandar"
                while True:
                    minutos = int(input("cuantos minutos la vas a usar: "))
                    if minutos>0:
                        tarifa = 500
                        print("")
                        print("arrendamiento exitoso")
                        print("")
                        break                
                    else:
                        print("ingrese una cantidad de minutos mayor a 0")
            elif(opcion_ecoBike == 2):
                opcion_ecoBike = "premium"
                while True:
                    minutos = int(input("cuantos minutos la vas a usar: "))
                    if minutos>0:
                        tarifa = 1000
                        print("")
                        print("arrendamiento exitoso")
                        print("")
                        break
                    else:
                        print("ingrese una cantidad de minutos mayor a 0")
        case 2:
            print("1.estandar")
            print("2.premium")
            opcion_tarifa =  int(input("que tarifa desea consultar: "))  
            if opcion_tarifa == 1:
                tarifa = 500
                print(f"el precio de la bicicleta estandar por minuto es: {tarifa}")
                print("si es fin de semana tiene un valor adicional")

            elif opcion_tarifa == 2:
                tarifa = 1000
                print(f"el precio de la bicicleta premium por minuto es: {tarifa}")
                print("si es fin de semana tiene un valor adicional")
            else:
                print("ingrese una opcion valida")
        case 3:
            print("1.efectivo")
            print("2.tarjeta")
            print("3.puntos")
            opcion_pago = input("ingrese un metodo de pago: ")
            demora = input("estas devolviendo la EcoBike a tiempo? (si/no): ")
            if demora == "no":
                recargo_demora = 5000
                print(f"tienes un recargo de demora por valor de {recargo_demora}")
            else:
                recargo_demora = 0
                


            if(minutos>=60 and opcion_pago == "tarjeta"):
                precio_descuento1 = (minutos*tarifa)/10
                print(f"tienes Descuento del 10%:  {precio_descuento1}")
                print(f"el total a pagar es: {precio_descuento1*9} + {recargo_demora} de recargo por demora")
                print(f"se uso una EcoBike: {opcion_ecoBike}")
                if(dia == "sabado" or dia == "domingo"):
                    recargo = ((precio_descuento1*9)/10)*0.5
                    print(f"es fin de semana y tiene un recargo de: {recargo}")
                    total_pago = (precio_descuento1*9) + recargo
                    print(f"el precio total en el dia: {dia} es de: {total_pago} + {recargo_demora} de recargo por demora")
                    print(f"se uso una EcoBike: {opcion_ecoBike}")
            elif(minutos>=10 and opcion_pago == "puntos"):
                precio_descuento2 = (minutos*tarifa)/10
                print(f"tienes Descuento del 10%:  {precio_descuento2}")
                print(f"el total a pagar es: {precio_descuento2*9} + {recargo_demora} de recargo por demora")
                print(f"se uso una EcoBike: {opcion_ecoBike}")
                if(dia == "sabado" or dia == "domingo"):
                    recargo = ((precio_descuento2*9)/10)*0.5
                    print(f"es fin de semana y tiene un recargo de: {recargo}")
                    total_pago = (precio_descuento2*9) + recargo
                    print(f"el precio total en el dia: {dia} es de: {total_pago} + {recargo_demora} de recargo por demora")
                    print(f"se uso una EcoBike: {opcion_ecoBike}")
            else:
                precio_descuento3 = minutos*tarifa
                print("no tienes descuentos")
                print(f"el total a pagar es de: {precio_descuento3}  ")
                if(dia == "sabado" or dia == "domingo"):
                    recargo = ((precio_descuento3)/10)*0.5
                    print(f"es fin de semana y tiene un recargo de: {recargo}")
                    total_pago = (precio_descuento3) + recargo
                    print(f"el precio total en el dia: {dia} es de: {total_pago} + {recargo_demora} de recargo por demora")
                    print(f"se uso una EcoBike: {opcion_ecoBike}")
            
        case 4:
            print("gracias por utilizar nuestros servicios")
            exit()

print("Bienvenida a mi Calculadora de Palabras --")

while True:  # Bucle para que el menú se repita hasta que el usuario salga
    print("Menú de opciones:")
    print("1. Contar caracteres")
    print("2. Pasar a MAYÚSCULAS")
    print("3. Pasar a minúsculas")
    print("4. Contar cuantas veces aparece una letra")
    print("5. Reemplazar una letra por otra")
    print("6. Unir cada letra con guiones")
    print("7. Sumar la longitud de dos sentencias")
    print("8. Salir")

    opcion = input("Elige una opción (1-8): ")                              #Variable que guarda un valor de entrada referente al menu de opciones

    if opcion == "1":                                                       #si la variable "opcion" es la opcion 1 "Contar caracteres"
        frase = input("Escribe una frase: ")                                #La variable frase guardará la palabra ingresada
        print("La frase tiene", len(frase), "caracteres.")                  #Imprimir el mensaje + el valor de la funcion que nos permite leer cada letra de la variable frase

    elif opcion == "2":                                                      #Si la opcion elegida es la opcion 2 
        frase = input("Escribe una frase: ")                                 # la variable frase recibira una frase, letra o palabra
        print("En MAYÚSCULAS:", frase.upper())                               #se imprimira un mensaje + la frase ingresada convertida en mayúscula

    elif opcion == "3":                                                      # Si la opción elegida es la 3 
        frase = input("Escribe una frase: ")                                 # la variable frase recibirá una frase, letra o palabra
        print("En minúsculas:", frase.lower())                               # Se imprimirá un mensaje + la frase ingresada convertida a minúsculas
 
    elif opcion == "4":                                                       # "" ""
        frase = input("Escribe una frase: ")                                  # "" ""
        letra = input("Escribe la letra a contar: ")                           # Se ingresa la letra que desea contar 
        print("La letra aparece", frase.count(letra), "veces.")                #Imprime mensaje con el número de veces aue aparece la letra escogida en la frase ingresada

    elif opcion == "5":                                                        # "" ""
        frase = input("Escribe una frase: ")                                   # "" ""
        letra_vieja = input("Letra a reemplazar: ")                            #letra que se busca remplazar 
        letra_nueva = input("Nueva letra: ")                                    #Letra de reemplazo
        print("Frase modificada:", frase.replace(letra_vieja, letra_nueva))      #imprimir mensaje + el reemplazo de la frase vieja por la nueva 
   
    elif opcion == "6":                                                          #"" ""
        frase = input("Escribe una frase: ")                                      # "" ""
        print("-".join(frase))  # Une cada letra con guiones                       # Imprimir frase escrita con guiones entre sus letras

    elif opcion == "7":                                                            #"" ""
        frase1 = input("Escribe la primera frase: ")                              #variable que guarda la primera frase
        frase2 = input("Escribe la segunda frase: ")                              #variable que guarda la segunda frase
        total = len(frase1) + len(frase2)                                         #variable que suma la frase1 + frase2
        print("La suma de longitudes es:", total)                                  #imprimir variable "total"

    elif opcion == "8":                                                             #"" ""
        print("¡Hasta luego!")
        break                                                           # Sale del bucle y termina el programa

    else:
        print("Opción no válida, intenta de nuevo.")

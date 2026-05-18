print('1. Sumar')
print('2. Restar')
print('3. Multiplicar')
print('4. Dividir')
print('5. Salir')

opcion = int(input('Ingrese su opcion. '))

while opcion != 5:
    cantidad = 0
    resultado = 0
    match opcion:
        case 1:
            suma_exitosa = False
            while not suma_exitosa:

             try: 
                 print('Usted esta sumando')
                 cantidad = int(input('Ingrese la cantidad de numeros que desea sumar: '))
                 if cantidad < 1:
                    print('Debe ingresar al menos 1 numero')
                    continue
                  
        
                 for i in range (2, cantidad + 1):
                  numero = int(input(f'Ingrese el {i} de {cantidad} numeros: '))
                  resultado = resultado + numero
                    
                 print(f'El resultado es: {resultado} ')
                 suma_exitosa = True

             except ValueError:
                print('Valor ingresado no valido, solo permite numeros')

          

        case 2:
            
            
               
               resta_exitosa = False
            
               while not resta_exitosa:
                try:
                 

                 print('Usted esta restando.')
                 cantidad = int(input('Ingrese la cantidad de numeros que desea restar: '))

                 if cantidad < 1:
                    print('Debe ingresar al menos 1 numero')
                    continue
                 
                 primer_nummero = int (input('ingrese el primer numero: '))
                 resultado = primer_nummero

                 for i in range (2, cantidad + 1):
                   numero = int(input(f'Ingrese el {i} de {cantidad} numeros:'))
                   resultado = resultado - numero



                 print(f'El resultado es: {resultado} ')
                 resta_exitosa = True


                except ValueError:
                 
                 print('Valor ingresado no valido, solo permite numeros')
               

        case 3:
            print('Usted esta multiplicando')
            try:
                 cantidad = int(input('Ingrese la cantidad de numeros que desea multiplicar: '))

                 for i in range (cantidad):
                    numero = int(input('Ingrese un numero '))
                    resultado = resultado * numero
                    
                    print(f'El resultado es: {resultado} ')

            except ValueError:
                   print('Valor ingresado no valido, solo permite numeros')
        case 4:
            print('Usted esta dividiendo.')

            try:
                 cantidad = int(input('Ingrese la cantidad de numeros que desea dividir: '))

                 for i in range (cantidad):
                    numero = int(input('Ingrese un numero '))
                    resultado = resultado / numero
                    
                    print(f'El resultado es: {resultado} ')

            except ValueError:
                print('No se puede dividir por 0, intente nuevamente')

        

           


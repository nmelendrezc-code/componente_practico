from django.shortcuts import render

def calcular_suma(numeros):
    return sum(numeros)

def calcular_promedio(numeros):
    return sum(numeros) / len(numeros)

def obtener_mayor(numeros):
    return max(numeros)

def obtener_menor(numeros):
    return min(numeros)

def obtener_pares(numeros):
    return list(filter(lambda x: x % 2 == 0, numeros))

def obtener_impares(numeros):
    return list(filter(lambda x: x % 2 != 0, numeros))

def obtener_cuadrados(numeros):
    return list(map(lambda x: x ** 2, numeros))

def obtener_un_digito(numeros):
    return list(filter(lambda x: x < 10, numeros))

#Definir funcion para trabajar la logica del programa 
def analizador(request):
    #Detecta si el usuario envio el formulario
    if request.method == 'POST':
        numeros_raw = request.POST.get('numeros')
        try:
           numeros = list(map(int, numeros_raw.split(',')))
        except ValueError:
           return render(request, 'analizador.html', {'error': 'Ingrese solo números enteros separados por comas'})
        negativos = list(filter(lambda x: x < 0, numeros))
        if len(negativos) > 0:
          return render(request, 'analizador.html', {'error': 'Ingrese solo números positivos'})
        opcion = request.POST.get('opcion')

        if opcion == 'todos':
              context = {
             'resultado': f"Suma: {calcular_suma(numeros)} | Promedio: {calcular_promedio(numeros)} | Mayor: {obtener_mayor(numeros)} | Menor: {obtener_menor(numeros)} | Pares: {obtener_pares(numeros)} | Impares: {obtener_impares(numeros)} | Cuadrados: {obtener_cuadrados(numeros)} | divisibles_por_3: {obtener_un_digito(numeros)}"
             }
        elif opcion == 'suma':
             context = {'resultado': f"Suma: {calcular_suma(numeros)}"}
        elif opcion == 'promedio':
             context = {'resultado': f"Promedio: {calcular_promedio(numeros)}"}
        elif opcion == 'mayor':
             context = {'resultado': f"Número mayor: {obtener_mayor(numeros)}"}
        elif opcion == 'menor':
             context = {'resultado': f"Número menor: {obtener_menor(numeros)}"}
        elif opcion == 'pares':
             context = {'resultado': f"Pares: {obtener_pares(numeros)}"}
        elif opcion == 'impares':
             context = {'resultado': f"Impares: {obtener_impares(numeros)}"}
        elif opcion == 'cuadrados':
            context = {'resultado': f"Cuadrados: {obtener_cuadrados(numeros)}"}
        elif opcion == 'divisibles_por_3':
            context = {'resultado': f"Un solo dígito: {obtener_un_digito(numeros)}"}

        return render(request, 'analizador.html', context)
    
    else:
        return render(request, 'analizador.html')
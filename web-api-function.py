import requests
# pedir un numero al usuario
def number():
    number = input("Ingrese un número: ")
    print("Número ingresado: ", number)
    return number


def trivia_fetch(number):
    #realizar una peticion GET a la API de NumbersApi
    trivia_fetch = requests.get(f"http://numbersapi.com/{number}?json")

    # convertir el contenido de la respuesta a formato JSON
    # y almacenarlo en una variable
    trivia = trivia_fetch.json()

    # acceder al valor de la clave 'text' en el JSON
    print("Mensaje de la trivia:", trivia['text'])

trivia_fetch(number())
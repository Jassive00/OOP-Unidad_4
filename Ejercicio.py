# 1. ValueError: correct data type but inappropriate value

# We create a function that converts a text value into an integer.
def convertir_a_entero(texto):

    # We use try because the conversion could cause an error.
    try:

        # The int() function converts the received value into an integer.
        # We use return to return the result of the conversion.
        return int(texto)

    # This block catches the error when the text cannot
    # be converted into an integer.
    except ValueError:

        # We display a message explaining why the conversion failed.
        print(f"ValueError: '{texto}' no se puede convertir a entero.")

# We call the function with the letter A to test the exception.
# int() receives a string, but its value is not a number.
convertir_a_entero("A")


# 2. TypeError: operation applied to an inappropriate data type

# We create a function that receives two values and tries to add them.
def sumar(a, b):

    # We use try to handle possible errors during the operation.
    try:

        # We add both values and return the result.
        return a + b

    # This exception occurs when the data types are not
    # compatible with the operation.
    except TypeError:

        # The type() function identifies the data type of each value.
        # We use __name__ to obtain the name of each data type.
        # This helps us explain which types cannot be added together.
        print(f"TypeError: no se puede sumar {type(a).__name__} con {type(b).__name__}.")

# We test the function by trying to add an integer and a string.
# Python does not allow these two data types to be added directly.
sumar(5, "10")


# 3. ZeroDivisionError: division by zero

# We create a function that receives two numbers
# and divides the first number by the second one.
def dividir(a, b):

    # We use try because the division could cause an error.
    try:

        # We perform the division and return the result.
        return a / b

    # This block catches the error that occurs
    # when we try to divide a number by zero.
    except ZeroDivisionError:

        # We display a message explaining that division
        # by zero is not allowed.
        print("ZeroDivisionError: no se puede dividir entre cero.")

# We call the function with 10 and 0 to test the exception.
dividir(10, 0)


# 4. IndexError: invalid index in a list or tuple

# We create a function that receives a list and an index
# to access a specific element.
def obtener_elemento(lista, indice):

    # We use try because the requested index might not exist.
    try:

        # We access the element at the given index
        # and return its value.
        return lista[indice]

    # This block catches the error when the index
    # is outside the valid range of the list.
    except IndexError:

        # The len() function returns the number of elements in the list.
        # We include this information in the error message
        # so the user can understand why the index is invalid.
        print(f"IndexError: el índice {indice} está fuera de rango (tamaño: {len(lista)}).")

# We create a list with three elements and try to access index 10.
# Since this index does not exist, an IndexError is raised.
obtener_elemento([1, 2, 3], 10)


# 5. KeyError: nonexistent key in a dictionary

# We create a function that receives a dictionary and a key
# to obtain the value associated with that key.
def obtener_valor(diccionario, clave):

    # We use try because the requested key might not exist.
    try:

        # We search for the key in the dictionary
        # and return its corresponding value.
        return diccionario[clave]

    # This block catches the error when the requested
    # key does not exist in the dictionary.
    except KeyError:

        # We display a message indicating which key
        # could not be found.
        print(f"KeyError: la clave '{clave}' no existe en el diccionario.")

# We create a dictionary called alumno to store
# the student's name and age.
alumno = {"nombre": "Ana", "edad": 20}

# We call the function to search for the key "correo".
# Since this key does not exist in the dictionary,
# a KeyError is raised.
obtener_valor(alumno, "correo")
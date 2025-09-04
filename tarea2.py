import numpy as np

x = float(input("Ingrese el valor del eje X: "))
y = float(input("Ingrese el valor del eje Y: "))
z = float(input("Ingrese el valor del eje Z: "))

theta = float(input("Ingrese el ángulo de rotación en grados: "))
axis = input("Ingrese el eje que desea rotar (X, Y, Z): ").upper()

def rot_x(x, y, z, theta):
    '''
    Rota un vector dado alrededor del eje X un ángulo theta.

    Parameters:
        x (float): variable que representa el eje X en un plano cartesiano
        y (float): variable que representa el eje Y en un plano cartesiano
        z (float): variable que representa el eje Z en un plano cartesiano
        theta (float): ángulo de rotación en grados

    Returns:
        nuevoVector (np.array): vector rotado exitosamente
    '''
    # Convertir los ejes en un vector numpy
    vector = np.array([x, y, z])
    # Convetir el ángulo de grados a radianes
    thetaRadianes = np.radians(theta)
    # Matriz de rotación correspondiente al eje X
    matrizRotacion = np.array([[1, 0, 0],
                                [0, np.cos(thetaRadianes), -np.sin(thetaRadianes)],
                                [0, np.sin(thetaRadianes), np.cos(thetaRadianes)]])
    # Realizar la rotación multiplicando la matriz de rotación por el vector original
    # Se obtiene el producto punto entre la matriz de rotación y el vector original
    nuevoVector = np.dot(matrizRotacion, vector)
    return nuevoVector


def rot_y(x, y, z, theta):
    '''
    Rota un vector dado alrededor del eje Y un ángulo theta.

    Parameters:
        x (float): variable que representa el eje X en un plano cartesiano
        y (float): variable que representa el eje Y en un plano cartesiano
        z (float): variable que representa el eje Z en un plano cartesiano
        theta (float): ángulo de rotación en grados

    Returns:
        nuevoVector (np.array): vector rotado exitosamente
    '''
    # Convertir los ejes en un vector numpy
    vector = np.array([x, y, z])
    # Convetir el ángulo de grados a radianes
    thetaRadianes = np.radians(theta)
    # Matriz de rotación correspondiente al eje X
    matrizRotacion = np.array([[np.cos(thetaRadianes), 0, np.sin(thetaRadianes)],
                                [0, 1, 0],
                                [-np.sin(thetaRadianes), 0, np.cos(thetaRadianes)]])
    # Realizar la rotación multiplicando la matriz de rotación por el vector original
    # Se obtiene el producto punto entre la matriz de rotación y el vector original
    nuevoVector = np.dot(matrizRotacion, vector)
    return nuevoVector

def rot_z(x, y, z, theta):
    '''
    Rota un vector dado alrededor del eje Z un ángulo theta.

    Parameters:
        x (float): variable que representa el eje X en un plano cartesiano
        y (float): variable que representa el eje Y en un plano cartesiano
        z (float): variable que representa el eje Z en un plano cartesiano
        theta (float): ángulo de rotación en grados

    Returns:
        nuevoVector (np.array): vector rotado exitosamente
    '''
    # Convertir los ejes en un vector numpy
    vector = np.array([x, y, z])
    # Convetir el ángulo de grados a radianes
    thetaRadianes = np.radians(theta)
    # Matriz de rotación correspondiente al eje X
    matrizRotacion = np.array([[np.cos(AnguloRadianes), -np.sin(AnguloRadianes), 0],
                                [np.sin(AnguloRadianes), np.cos(AnguloRadianes), 0],
                                [0, 0, 1]])
    # Realizar la rotación multiplicando la matriz de rotación por el vector original
    # Se obtiene el producto punto entre la matriz de rotación y el vector original
    nuevoVector = np.dot(matrizRotacion, vector)
    return nuevoVector


def rotar(x, y, z, theta, axis):
    '''
    Unifica las funciones de rotación y añadir una estructura condicional correspondiente

    Parameters:
        x (float): variable que representa el eje X en un plano cartesiano
        y (float): variable que representa el eje Y en un plano cartesiano
        z (float): variable que representa el eje Z en un plano cartesiano
        theta (float): ángulo de rotación en grados
        axis (str): eje alrededor del cual se desea rotar (X, Y, Z)

    Returns:
        nuevoVector (np.array): vector rotado exitosamente
    '''
    if axis == 'X':
        return rot_x(x, y, z, theta)
    elif axis == 'Y':
        return rot_y(x, y, z, theta)
    elif axis == 'Z':
        return rot_z(x, y, z, theta)
    else:
        print("Eje no válido. Por favor ingrese X, Y o Z.")
        return None
'''
# Realizar la rotación según el eje que el usuario haya seleccionado
resultado = rotar(x, y, z, theta, axis)
# Imprimir el resultado si la rotación fue exitosa
if resultado is not None:
    print("El vector rotado es:", resultado)
'''
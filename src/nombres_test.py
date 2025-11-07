from nombres import *

def test_leer_frecuencias_nombres(fichero):
    print("Probando la función leer_frecuencias_nombres.")
    frecuencias = leer_frecuencias_nombres(fichero)
    print(f"Las frecuencias son: {frecuencias[:3]}.")

def test_filtrar_por_genero(fichero, genero):
    print("Probando la función filtrar_por_género.")
    filtrados = filtrar_por_genero(fichero, genero)
    print(f"Número de registros para {genero}: {len(filtrados)}")

if __name__ == "__main__":
    #test_leer_frecuencias_nombres("data/frecuencias_nombres.csv")
    test_filtrar_por_genero("data\frecuencias_nombres.csv", "Hombre")
# Archivo Principal - automation-practice

from utils.helpers import saludar, sumar, es_par
import config.settings as config

def mostrar_configuracion():
    '''Muestra la configuración del proyecto'''
    print(f"Ambiente: {config.AMBIENTE}")
    print(f"Versión: {config.VERSION}")
    print(f"Base de datos: {config.DATABASE['name']}")

def ejecutar_pruebas():
    '''Ejecuta funciones de ejemplo'''
    print(saludar("Mundo"))
    print(f"2 + 3 = {sumar(2, 3)}")
    print(f"¿El número 4 es par? {es_par(4)}")

def main():
    '''Función principal'''
    print("=== AUTOMATION PRACTICE PROJECT ===")
    mostrar_configuracion()
    print("\n--- Ejecutando pruebas ---")
    ejecutar_pruebas()
    print("\n=== Proceso completado ===")

if __name__ == "__main__":
    main()

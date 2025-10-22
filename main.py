"""
Punto de entrada principal para el Sistema de Gestión Forestal.
"""

import time
from datetime import date, timedelta

from python_forestacion.constantes import AGUA_INICIAL_PLANTACION
from python_forestacion.entidades.personal.apto_medico import AptoMedico
from python_forestacion.entidades.personal.tarea import Tarea
from python_forestacion.entidades.personal.trabajador import Trabajador
from python_forestacion.entidades.registro_forestal import RegistroForestal
from python_forestacion.entidades.terrenos.plantacion import Plantacion
from python_forestacion.entidades.terrenos.tierra import Tierra
from python_forestacion.excepciones.excepciones_negocio import (
    AptoMedicoNoVigenteError,
    SuperficieInsuficienteError,
)
from python_forestacion.riego.control.control_riego_task import ControlRiegoTask
from python_forestacion.riego.sensores.humedad_reader_task import HumedadReaderTask
from python_forestacion.riego.sensores.temperatura_reader_task import (
    TemperaturaReaderTask,
)
from python_forestacion.servicios.negocio.cosecha_service import CosechaService
from python_forestacion.servicios.negocio.fumigacion_service import FumigacionService
from python_forestacion.servicios.negocio.riego_service import RiegoService
from python_forestacion.servicios.personal.trabajador_service import TrabajadorService
from python_forestacion.servicios.terrenos.persistence_service import PersistenceService
from python_forestacion.servicios.terrenos.plantacion_service import PlantacionService


def run_example() -> None:
    """Función principal que ejecuta el ejemplo del sistema."""
    print("======================================================================")
    print("         SISTEMA DE GESTION FORESTAL - SIMULACIÓN COMPLETA")
    print("======================================================================")

    try:
        # --- Inicialización de Servicios ---
        plantacion_service = PlantacionService()
        riego_service = RiegoService()
        trabajador_service = TrabajadorService()
        fumigacion_service = FumigacionService()
        cosecha_service = CosechaService()
        persistence_service = PersistenceService()

        # --- US-001 y US-002: Crear Terreno y Plantación ---
        print("\n1. Creando Terreno y Plantación...")
        terreno = Tierra(id_padron=1, superficie=10000.0, domicilio="Agrelo, Mendoza")
        plantacion = Plantacion(
            nombre="Finca del Madero",
            superficie=terreno.get_superficie(),
            agua=AGUA_INICIAL_PLANTACION,
        )
        terreno.set_finca(plantacion)
        print(f"[OK] Plantación '{plantacion.nombre}' creada en terreno de {terreno.get_superficie()} m².")

        # --- US-004 a US-007: Plantar cultivos usando Factory ---
        print("\n2. Plantando cultivos con Factory y asignando Strategy de riego...")
        for _ in range(5):
            plantacion_service.plantar_cultivo(plantacion, "pino")
        for _ in range(3):
            plantacion_service.plantar_cultivo(plantacion, "olivo")
        for _ in range(10):
            plantacion_service.plantar_cultivo(plantacion, "lechuga")
        plantacion_service.plantar_cultivo(plantacion, "zanahoria")
        print(f"[OK] {len(plantacion.get_cultivos())} cultivos plantados. Superficie disponible: {plantacion.get_superficie_disponible():.2f} m².")

        # --- US-008: Regar la plantación (demostración manual) ---
        print("\n3. Riego manual de la plantación...")
        riego_service.regar_plantacion(plantacion)

        # --- US-010 a US-013: Sistema de Riego Automático con Observer y Threads ---
        print("\n4. Iniciando sistema de riego automático (Observer)...")
        sensor_temp = TemperaturaReaderTask()
        sensor_hum = HumedadReaderTask()
        control_riego = ControlRiegoTask(plantacion, riego_service)

        sensor_temp.attach(control_riego)
        sensor_hum.attach(control_riego)

        threads = [sensor_temp, sensor_hum, control_riego]
        for t in threads:
            t.start()

        print("   (Simulación de monitoreo por 10 segundos...)")
        time.sleep(10)
        print("   Deteniendo sistema de riego automático (Graceful Shutdown)...")
        for t in threads:
            t.stop()
        for t in threads:
            t.join(2.0)
        print("[OK] Sistema de riego automático detenido.")

        # --- US-014 a US-016: Gestión de Personal y Tareas ---
        print("\n5. Gestionando personal y tareas...")
        trabajador1 = Trabajador("Juan", "Perez", "30123456")
        trabajador1.set_apto_medico(AptoMedico(date.today(), es_apto=True))
        trabajador1.asignar_tarea(Tarea("Podar olivos", 8))
        trabajador1.asignar_tarea(Tarea("Revisar sistema de goteo", 4))
        plantacion.agregar_trabajador(trabajador1)

        trabajador2 = Trabajador("Ana", "Gomez", "32987654")
        trabajador2.set_apto_medico(AptoMedico(date.today() - timedelta(days=400), es_apto=True)) # Apto vencido
        trabajador2.asignar_tarea(Tarea("Cosechar lechugas", 6))
        plantacion.agregar_trabajador(trabajador2)

        try:
            trabajador_service.ejecutar_tareas(trabajador1)
            print(f"[OK] Tareas de {trabajador1.nombre_completo} ejecutadas.")
        except AptoMedicoNoVigenteError as e:
            print(f"[ERROR] {e}")

        try:
            trabajador_service.ejecutar_tareas(trabajador2)
        except AptoMedicoNoVigenteError as e:
            print(f"[OK] Se impidió correctamente la ejecución de tareas para {trabajador2.nombre_completo}: {e}")

        # --- US-019: Fumigar ---
        print("\n6. Fumigando la plantación...")
        fumigacion_service.fumigar(plantacion)

        # --- US-020: Cosechar y Empaquetar (usando Registry) ---
        print("\n7. Cosechando y empaquetando cultivos...")
        resultado_cosecha = cosecha_service.cosechar_y_empaquetar(plantacion)
        for tipo, paquetes in resultado_cosecha.items():
            print(f"  - Cosecha de {tipo}: {len(paquetes)} unidades.")
            print(f"    Ejemplo de empaque: {paquetes[0]}")

        # --- US-021: Persistir el estado del sistema ---
        print("\n8. Guardando el estado del sistema...")
        registro_forestal = RegistroForestal(nombre_registro=trabajador1.nombre_completo)
        registro_forestal.agregar_plantacion(plantacion)
        persistence_service.guardar(registro_forestal)

        # --- US-022: Cargar el estado del sistema ---
        print("\n9. Cargando el estado del sistema desde el archivo...")
        registro_cargado = persistence_service.cargar(trabajador1.nombre_completo)
        plantacion_cargada = registro_cargado.plantaciones[0]
        print(f"[OK] Registro '{registro_cargado.nombre_registro}' cargado.")
        print(f"   La plantación '{plantacion_cargada.nombre}' tiene {len(plantacion_cargada.get_cultivos())} cultivos.")

        print("\n======================================================================")
        print("                  SIMULACIÓN FINALIZADA CON ÉXITO")
        print("======================================================================")

    except SuperficieInsuficienteError as e:
        print(f"\n[ERROR CRÍTICO] No se pudo plantar: {e}")
    except FileNotFoundError as e:
        print(f"\n[ERROR CRÍTICO] Problema con archivos: {e}")

    except Exception as e:
        print(f"\n[ERROR INESPERADO] Ocurrió un problema: {e}")


if __name__ == "__main__":
    run_example()
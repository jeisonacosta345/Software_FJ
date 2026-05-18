import logging
from modelos import Cliente, ReservaSala, AlquilerEquipos, AsesoriaEspecializada
from reserva import Reserva
from excepciones import SoftwareFJException

def ejecutar_simulacion():
    print("=== INICIANDO SISTEMA SOFTWARE FJ ===")
    
    # "Base de datos" en memoria
    clientes = []
    servicios = [
        ReservaSala("S-1", 101, costo_base=30000),
        AlquilerEquipos("E-1", "Laptop HP", costo_base=20000, stock=1),
        AsesoriaEspecializada("A-1", "Dra. Martínez", costo_base=90000)
    ]
    reservas = []

    # --- OPERACIÓN 1: Crear Cliente Válido
    print("\n--- Op 1: Registro Cliente Exitoso ---")
    try:
        c1 = Cliente("C-01", "Carlos Pérez", "carlos@email.com")
        clientes.append(c1)
        print(c1.obtener_detalles())
    except Exception as e: print(e)

    # --- OPERACIÓN 2: Crear Cliente Inválido (Nombre Vacío)
    print("\n--- Op 2: Registro Cliente Erróneo ---")
    try:
        c_error = Cliente("C-02", "", "error@email.com")
    except Exception as e:
        logging.warning(f"Op 2 controlada: {e}")
        print(f"[Error Controlado] Capturado: {e}")

    # --- OPERACIÓN 3: Reserva de Sala Exitosa
    print("\n--- Op 3: Reserva Sala Exitosa ---")
    try:
        r1 = Reserva("RES-01", clientes[0], servicios[0], duracion=3)
        r1.procesar()
        reservas.append(r1)
    except SoftwareFJException: pass

    # --- OPERACIÓN 4: Reserva Fallida (Horas negativas)
    print("\n--- Op 4: Reserva Parámetro Inválido ---")
    try:
        r2 = Reserva("RES-02", clientes[0], servicios[0], duracion=-5)
        r2.procesar()
    except SoftwareFJException: pass

    # --- OPERACIÓN 5: Alquiler de Equipo Exitoso
    print("\n--- Op 5: Alquiler de Equipo Exitoso ---")
    try:
        r3 = Reserva("RES-03", clientes[0], servicios[1], duracion=2) # Usa la laptop (stock 1 -> 0)
        r3.procesar()
        reservas.append(r3)
    except SoftwareFJException: pass

    # --- OPERACIÓN 6: Alquiler de Equipo Fallido (Sin Stock)
    print("\n--- Op 6: Alquiler sin Disponibilidad ---")
    try:
        r4 = Reserva("RES-04", clientes[0], servicios[1], duracion=1) # Intenta rentar la misma laptop
        r4.procesar()
    except SoftwareFJException: pass

    # --- OPERACIÓN 7: Métodos sobrecargados (Cálculo manual fuera de la reserva con catering)
    print("\n--- Op 7: Prueba Polimorfismo / Sobrecarga manual ---")
    costo_con_extras = servicios[0].calcular_costo(horas=3, descuento=0.15, catering=True)
    print(f"Calculado manualmente Sala 101 (3h + catering + 15% desc): ${costo_con_extras:.2f}")

    # --- OPERACIÓN 8: Asesoría Especializada Exitosa
    print("\n--- Op 8: Asesoría Urgente Exitosa ---")
    try:
        r5 = Reserva("RES-05", clientes[0], servicios[2], duracion=2)
        # Probamos la variante de costo urgente
        costo_urgente = servicios[2].calcular_costo(horas=2, urgente=True)
        print(f"Tarifa Urgente calculada: ${costo_urgente:.2f}")
        r5.procesar()
        reservas.append(r5)
    except SoftwareFJException: pass

    # --- OPERACIÓN 9: Error Crítico por tipo de dato inválido
    print("\n--- Op 9: Inyección de tipo de dato incorrecto ---")
    try:
        r6 = Reserva("RES-06", clientes[0], servicios[2], duracion="Dos Horas")
        r6.procesar()
    except Exception:
        print("El sistema aisló el tipo de dato incorrecto y no se detuvo.")

    # --- OPERACIÓN 10: Auditoría Final de Listas
    print("\n--- Op 10: Estado de Memoria del Sistema ---")
    print(f">> Clientes totales en el sistema: {len(clientes)}")
    print(f">> Reservas totales procesadas con éxito: {len(reservas)}")
    
    print("\n=== SIMULACIÓN COMPLETADA SIN INTERRUPCIONES ===")

if __name__ == "__main__":
    ejecutar_simulacion()
"""
EJERCICIO 6.2: SISTEMA DE PERSONAL DE COCINA
----------------------------------------------------------------------------------------------------------------------
CONTEXTO:
El restaurante tiene chef ejecutivo, cocineros, ayudantes de cocina
y personal de limpieza, cada uno con funciones y salarios diferentes.

REQUERIMIENTOS:
1. Crear clase abstracta "PersonalCocina" (ABSTRACCION):
   - Atributos privados: nombre, codigo_empleado, turno, fecha_contratacion
   - Atributo protegido: _especialidades (lista)
   - Metodo abstracto: calcular_salario()
   - Metodo abstracto: asignar_tarea()
   - Metodo concreto: registrar_asistencia(fecha)

2. Clases derivadas (HERENCIA):
   - ChefEjecutivo: años_experiencia, certificaciones, crea_menu
   - Cocinero: estacion_asignada, platos_especialidad
   - AyudanteCocina: supervisor, tareas_basicas, en_capacitacion
   - PersonalLimpieza: area_asignada, turno_limpieza

3. ENCAPSULAMIENTO:
   - Salario privado con bonos
   - Metodo privado __calcular_bono_desempeño()
   - Evaluaciones protegidas

4. POLIMORFISMO:
   - calcular_salario(): Chef (alto), Cocinero (medio),
     Ayudante (basico), Limpieza (basico)
   - asignar_tarea() distribuye responsabilidades diferentes

ENTREGABLES:
- Implementar todas las clases
- Crear equipo de cocina completo
- Asignar tareas para un servicio
- Calcular nomina mensual
"""


from abc import ABC, abstractmethod
from datetime import datetime

#                    CLASE ABSTRACTA PERSONAL COCINA

class PersonalCocina(ABC):
    def __init__(self, nombre, codigo, turno, fecha_contratacion):
        self.__nombre = nombre             
        self.__codigo = codigo             
        self.__turno = turno
        self.__fecha_contratacion = fecha_contratacion
        self._especialidades = []
        self.__salario_base = 0
        self._evaluaciones = []

    # Metodo privado pedido
    def __calcular_bono_desempeno(self):
        if len(self._evaluaciones) > 0:
            promedio = sum(self._evaluaciones) / len(self._evaluaciones)
            if promedio >= 4.5:
                return self.__salario_base * 0.15
            elif promedio >= 4.0:
                return self.__salario_base * 0.10
            else:
                return self.__salario_base * 0.05
        return 0

    # Metodo concreto
    def registrar_asistencia(self, fecha):
        print(f"Asistencia registrada de {self.__nombre} el {fecha}")

    # Getter para salario con bono
    def obtener_salario_total(self):
        return self.calcular_salario() + self.__calcular_bono_desempeno()

    # Metodos abstractos
    @abstractmethod
    def calcular_salario(self):
        pass

    @abstractmethod
    def asignar_tarea(self):
        pass

#                         CHEF EJECUTIVO

class ChefEjecutivo(PersonalCocina):
    def __init__(self, nombre, codigo, turno, fecha_contratacion, 
                 anos_experiencia, certificaciones, crea_menu):
        super().__init__(nombre, codigo, turno, fecha_contratacion)
        self.anos_experiencia = anos_experiencia
        self.certificaciones = certificaciones
        self.crea_menu = crea_menu
        self._PersonalCocina__salario_base = 6000000
        self._especialidades = ["Cocina francesa", "Cocina italiana"]

    def calcular_salario(self):
        return self._PersonalCocina__salario_base

    def asignar_tarea(self):
        if self.crea_menu:
            return "Supervisar cocina, crear menú y dirigir equipo"
        else:
            return "Supervisar cocina y dirigir equipo"

#                            COCINERO
class Cocinero(PersonalCocina):
    def __init__(self, nombre, codigo, turno, fecha_contratacion,
                 estacion_asignada, platos_especialidad):
        super().__init__(nombre, codigo, turno, fecha_contratacion)
        self.estacion_asignada = estacion_asignada
        self.platos_especialidad = platos_especialidad
        self._PersonalCocina__salario_base = 3000000
        self._especialidades = platos_especialidad

    def calcular_salario(self):
        return self._PersonalCocina__salario_base

    def asignar_tarea(self):
        return f"Cocinar en estación de {self.estacion_asignada}"

#                        AYUDANTE COCINA

class AyudanteCocina(PersonalCocina):
    def __init__(self, nombre, codigo, turno, fecha_contratacion,
                 supervisor, tareas_basicas, en_capacitacion):
        super().__init__(nombre, codigo, turno, fecha_contratacion)
        self.supervisor = supervisor
        self.tareas_basicas = tareas_basicas
        self.en_capacitacion = en_capacitacion
        self._PersonalCocina__salario_base = 1500000
        self._especialidades = ["Preparación básica"]

    def calcular_salario(self):
        return self._PersonalCocina__salario_base

    def asignar_tarea(self):
        if self.en_capacitacion:
            return f"Ayudar con {self.tareas_basicas} bajo supervisión de {self.supervisor}"
        else:
            return f"Realizar {self.tareas_basicas}"

#                        PERSONAL LIMPIEZA

class PersonalLimpieza(PersonalCocina):
    def __init__(self, nombre, codigo, turno, fecha_contratacion,
                 area_asignada, turno_limpieza):
        super().__init__(nombre, codigo, turno, fecha_contratacion)
        self.area_asignada = area_asignada
        self.turno_limpieza = turno_limpieza
        self._PersonalCocina__salario_base = 1200000
        self._especialidades = ["Limpieza profunda"]

    def calcular_salario(self):
        return self._PersonalCocina__salario_base

    def asignar_tarea(self):
        return f"Limpiar {self.area_asignada} en turno {self.turno_limpieza}"


#                    SIMULACION EQUIPO DE COCINA

if __name__ == "__main__":

    print("\n=========== EQUIPO DE COCINA ===========\n")

    # Crear equipo completo
    chef = ChefEjecutivo("Carlos", "C001", "Mañana", "2020-01-15", 15, ["Master Chef", "Sommelier"], True)
    cocinero1 = Cocinero("Ana", "C002", "Mañana", "2021-03-10", "Parrilla", ["Carnes", "Asados"])
    cocinero2 = Cocinero("Miguel", "C003", "Tarde", "2022-05-20", "Pasta", ["Pastas", "Risotto"])
    ayudante1 = AyudanteCocina("Luis", "A001", "Mañana", "2023-06-01", "Ana", "cortar vegetales", True)
    ayudante2 = AyudanteCocina("Sofia", "A002", "Tarde", "2023-08-15", "Miguel", "preparar salsas", True)
    limpieza1 = PersonalLimpieza("Pedro", "L001", "Noche", "2022-02-10", "Cocina principal", "Nocturno")
    limpieza2 = PersonalLimpieza("Maria", "L002", "Mañana", "2023-01-05", "Area de preparación", "Matutino")

    equipo = [chef, cocinero1, cocinero2, ayudante1, ayudante2, limpieza1, limpieza2]

    # Agregar evaluaciones
    chef._evaluaciones = [4.8, 4.9, 5.0]
    cocinero1._evaluaciones = [4.5, 4.6, 4.7]
    cocinero2._evaluaciones = [4.2, 4.3, 4.4]
    ayudante1._evaluaciones = [4.0, 4.1]
    ayudante2._evaluaciones = [3.8, 3.9]
    limpieza1._evaluaciones = [4.5, 4.6]
    limpieza2._evaluaciones = [4.3, 4.4]

    # Asignar tareas del dia
    print("--- TAREAS DEL DIA ---\n")
    for persona in equipo:
        print(f"{type(persona).__name__}: {persona.asignar_tarea()}")

    # Registrar asistencia
    print("\n--- REGISTRO DE ASISTENCIA ---\n")
    fecha_hoy = datetime.now().strftime("%Y-%m-%d")
    for persona in equipo:
        persona.registrar_asistencia(fecha_hoy)

    # Calcular nomina mensual
    print("\n--- NOMINA MENSUAL ---\n")
    total = 0
    for persona in equipo:
        salario_base = persona.calcular_salario()
        salario_total = persona.obtener_salario_total()
        bono = salario_total - salario_base
        total += salario_total
        print(f"{type(persona).__name__}: ${salario_base:,} + Bono: ${bono:,.0f} = ${salario_total:,.0f}")

    print(f"\nTotal nomina mensual: ${total:,.0f}")


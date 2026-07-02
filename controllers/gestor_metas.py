import csv
import os
from models.objetivo import Objetivo
from models.ahorro import Ahorro

class GestorMetas:
    def __init__(self):
        """
        Al inicializar el gestor, preparamos las rutas y cargamos los datos.
        Usamos un diccionario para 'objetivos' porque buscar por ID será mucho 
        más rápido (O(1)) que recorrer una lista cada vez.
        """
        self.archivo_objetivos = 'data/objetivos.csv'
        self.archivo_ahorros = 'data/ahorros.csv'
        self.objetivos = {} 
        
        self._asegurar_entorno()
        self.cargar_datos()

    def _asegurar_entorno(self):
        """Si es la primera vez que se ejecuta, crea la carpeta y los archivos vacíos."""
        os.makedirs('data', exist_ok=True)
        if not os.path.exists(self.archivo_objetivos):
            open(self.archivo_objetivos, 'w').close()
        if not os.path.exists(self.archivo_ahorros):
            open(self.archivo_ahorros, 'w').close()

    def cargar_datos(self):
        """
        Lee los CSV y reconstruye los objetos en memoria (Requisito 16 y 17).
        """
        self.objetivos.clear()
        
        # 1. Reconstruir los Objetivos
        with open(self.archivo_objetivos, mode='r', encoding='utf-8') as file:
            reader = csv.reader(file)
            for row in reader:
                if row: # Evita procesar líneas en blanco
                    id_obj, nombre, destino, monto = row
                    # Instanciamos la clase Objetivo y la guardamos en el diccionario
                    self.objetivos[int(id_obj)] = Objetivo(int(id_obj), nombre, destino, monto)

        # 2. Reconstruir los Ahorros y asignarlos a su objetivo correspondiente
        with open(self.archivo_ahorros, mode='r', encoding='utf-8') as file:
            reader = csv.reader(file)
            for row in reader:
                if row:
                    id_obj, monto, fecha = row
                    id_obj = int(id_obj)
                    if id_obj in self.objetivos:
                        # Instanciamos la clase Ahorro y la agregamos a la lista interna del Objetivo
                        nuevo_ahorro = Ahorro(id_obj, monto, fecha)
                        self.objetivos[id_obj].agregar_ahorro(nuevo_ahorro)

    def guardar_datos(self):
        """
        Sobreescribe los CSV con el estado actual de la memoria. 
        Se llamará automáticamente tras cada cambio (Requisito 18).
        """
        # Guardar Objetivos
        with open(self.archivo_objetivos, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            for obj in self.objetivos.values():
                writer.writerow(obj.to_list())

        # Guardar Ahorros
        with open(self.archivo_ahorros, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            for obj in self.objetivos.values():
                for ahorro in obj.ahorros:
                    writer.writerow(ahorro.to_list())

    # --- MÉTODOS DE OPERACIÓN (CRUD) ---

    def nuevo_objetivo(self, nombre, destino, monto_total):
        """Crea un nuevo objetivo, genera un ID único y guarda automáticamente."""
        nuevo_id = max(self.objetivos.keys(), default=0) + 1
        nuevo_obj = Objetivo(nuevo_id, nombre, destino, monto_total)
        self.objetivos[nuevo_id] = nuevo_obj
        self.guardar_datos() # <- Actualización automática (Requisito 18)
        return nuevo_obj

    def registrar_ahorro(self, id_obj, monto):
        """Registra un ahorro en un objetivo específico y guarda automáticamente."""
        if id_obj in self.objetivos:
            nuevo_ahorro = Ahorro(id_obj, monto)
            self.objetivos[id_obj].agregar_ahorro(nuevo_ahorro)
            self.guardar_datos() # <- Actualización automática
            return True
        return False

    def modificar_objetivo(self, id_obj, nombre, destino, monto_total):
        """Requisito 12: Actualiza los datos de un objetivo existente."""
        if id_obj in self.objetivos:
            obj = self.objetivos[id_obj]
            obj.nombre = nombre
            obj.destino = destino
            obj.monto_total = float(monto_total)
            self.guardar_datos()
            return True
        return False

    def eliminar_objetivo(self, id_obj):
        """
        Requisito 13: Elimina el objetivo. 
        Al llamar a guardar_datos(), sus ahorros asociados ya no se 
        escribirán en el CSV, logrando una eliminación en cascada.
        """
        if id_obj in self.objetivos:
            del self.objetivos[id_obj]
            self.guardar_datos()
            return True
        return False

    def buscar_objetivos(self, texto):
        """Requisito 11: Busca coincidencias parciales en el nombre."""
        resultados = []
        texto = texto.lower()
        for obj in self.objetivos.values():
            if texto in obj.nombre.lower():
                resultados.append(obj)
        return resultados

    def resumen_general(self):
        """Requisito 14: Calcula estadísticas globales del sistema."""
        total_obj = len(self.objetivos)
        alcanzados = sum(1 for obj in self.objetivos.values() if obj.meta_alcanzada())
        total_ahorrado_global = sum(obj.total_ahorrado() for obj in self.objetivos.values())
        
        obj_mayor_avance = "N/A"
        max_porcentaje = -1
        
        for obj in self.objetivos.values():
            pct = obj.porcentaje_avance()
            if pct > max_porcentaje:
                max_porcentaje = pct
                obj_mayor_avance = obj.nombre
                
        return total_obj, alcanzados, total_ahorrado_global, obj_mayor_avance


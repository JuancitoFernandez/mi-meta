class Objetivo:
    def __init__(self, id_obj, nombre, destino, monto_total):
        """
        Inicializa la meta de ahorro.
        """
        self.id_obj = id_obj
        self.nombre = nombre
        self.destino = destino
        self.monto_total = float(monto_total)
        self.ahorros = []  # Lista que guardará objetos de la clase Ahorro

    def agregar_ahorro(self, ahorro):
        """Asocia un objeto Ahorro a este objetivo."""
        self.ahorros.append(ahorro)

    def total_ahorrado(self):
        """Suma todos los montos de la lista de ahorros."""
        return sum(ahorro.monto for ahorro in self.ahorros)

    def monto_faltante(self):
        """Calcula cuánto dinero falta. Si ya se pasó de la meta, devuelve 0."""
        faltante = self.monto_total - self.total_ahorrado()
        return faltante if faltante > 0 else 0

    def porcentaje_avance(self):
        """Calcula el porcentaje de progreso de 0 a 100."""
        if self.monto_total == 0: return 0
        porcentaje = (self.total_ahorrado() / self.monto_total) * 100
        return min(porcentaje, 100.0) # Evita que pase del 100% si ahorró de más

    def meta_alcanzada(self):
        """Devuelve True si el total ahorrado es igual o mayor al monto total."""
        return self.total_ahorrado() >= self.monto_total

    def mayor_ahorro(self):
        """Busca el aporte individual de mayor valor (Requisito 9)."""
        if not self.ahorros: return 0
        return max(ahorro.monto for ahorro in self.ahorros)

    def promedio_ahorros(self):
        """Calcula el promedio de los aportes realizados (Requisito 10)."""
        if not self.ahorros: return 0
        return self.total_ahorrado() / len(self.ahorros)
        
    def to_list(self):
        """Convierte los datos básicos a una lista para el archivo CSV."""
        return [self.id_obj, self.nombre, self.destino, self.monto_total]
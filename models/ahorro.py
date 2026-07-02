import datetime

class Ahorro:
    def __init__(self, id_objetivo, monto, fecha=None):
        """
        Inicializa un nuevo registro de ahorro.
        - id_objetivo: Para saber a qué meta pertenece (clave foránea para el CSV).
        - monto: La cantidad de dinero aportada.
        - fecha: Cuándo se hizo el aporte (se asigna la fecha actual si está vacío).
        """
        self.id_objetivo = id_objetivo
        self.monto = float(monto)
        self.fecha = fecha if fecha else datetime.date.today().strftime("%Y-%m-%d")

    def to_list(self):
        """Convierte el objeto a una lista para facilitar su guardado en CSV."""
        return [self.id_objetivo, self.monto, self.fecha]
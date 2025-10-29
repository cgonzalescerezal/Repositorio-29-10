class Cuota:
    def __init__(self,estado,fecha_vencimiento,periodo):
        self.__estado = estado
        self.fecha_vencimiento = fecha_vencimiento
        self.periodo = periodo 
    
    def get_estado(self):
        return estado

    def set_estado(self,estado):
        self.__estado = estado
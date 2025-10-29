class Socio:
    def __init__(self,clubes,cuotas,fecha_inscripcion,estado,usuario,contraseña):
        self.clubes = clubes
        self.cuotas = cuotas
        self.fecha_inscripcion = fecha_inscripcion
        self.estado = estado
        self.__usuario = usuario
        self.__contraseña = contraseña


    def get_usuario(self):
        return usuario
    
    def set_usuario(self,usario):
        self.__usuario = usuario

    def get_contraseña(self):
        return contraseña
    
    def set_contraseña(self,contraseña):
        self.__contraseña = contraseña

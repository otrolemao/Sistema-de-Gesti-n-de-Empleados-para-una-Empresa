import oracledb

class ConexionBD:
    def __init__(self):
        user = "GESUSU"
        password = "inacap"
        dsn = "localhost/XE"
        
        try:
            self.conexion = oracledb.connect(user=user, password=password, dsn=dsn)
            self.cursor = self.conexion.cursor()
        except:
            print("No se pudo conectar a Oracle")
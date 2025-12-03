import bcrypt
from conexion_bd import ConexionBD

class Usuario:
    id: int
    username: str
    password_hash: str
    role: str
    
    def insertar(self):
        c = ConexionBD()
        try:
            sql = "INSERT INTO usuarios (username, password_hash, role) VALUES(:1, :2, :3)"
            c.cursor.execute(sql, [self.username, self.password_hash, self.role])
            c.conexion.commit()
            print("Usuario creado")
        except Exception as e:
            print(f"Error al crear usuario: {e}")
            c.conexion.rollback()
        finally:
            c.cursor.close()
            c.conexion.close()
    
    def buscarPorUsername(self, username):
        c = ConexionBD()
        try:
            sql = "SELECT id, username, password_hash, role FROM usuarios WHERE username = :1"
            c.cursor.execute(sql, [username])
            fila = c.cursor.fetchone()
            
            if fila:
                self.id = fila[0]
                self.username = fila[1]
                self.password_hash = fila[2]
                self.role = fila[3]
                return True
            else:
                return False
        except Exception as e:
            print(f"Error al buscar usuario: {e}")
            return False
        finally:
            c.cursor.close()
            c.conexion.close()
    
    def verificarPassword(self, password_ingresado):
        try:
            password_bytes = password_ingresado.encode('utf-8')
            hash_bytes = self.password_hash.encode('utf-8')
            return bcrypt.checkpw(password_bytes, hash_bytes)
        except:
            return False
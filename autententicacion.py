import bcrypt
from usuario import Usuario

class AuthSystem:
    def __init__(self):
        self.usuario_actual = None
    
    def registrar(self, username, password, es_admin=False):
        u = Usuario()
        u.username = username
        
        if u.buscarPorUsername(username):
            return False, "El usuario ya existe"
        
        password_codificado = password.encode("utf-8")
        password_encriptado = bcrypt.hashpw(password_codificado, bcrypt.gensalt())
        u.password_hash = password_encriptado.decode("utf-8")
        
        u.role = "admin" if es_admin else "user"
        
        u.insertar()
        return True, "Usuario registrado"
    
    def iniciar_sesion(self, username, password):
        u = Usuario()
        
        if u.buscarPorUsername(username):
            if u.verificarPassword(password):
                self.usuario_actual = {
                    'id': u.id,
                    'username': u.username,
                    'role': u.role
                }
                return True, "Login correcto"
            else:
                return False, "Contraseña incorrecta"
        else:
            return False, "Usuario no existe"
    
    def es_admin(self):
        if self.usuario_actual:
            return self.usuario_actual['role'] == 'admin'
        return False
    
    def cerrar_sesion(self):
        self.usuario_actual = None
        return True, "Sesión cerrada"
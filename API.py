import requests

class APIIndicadores:
    def __init__(self):
        self.url = "https://mindicador.cl/api"
    
    def obtener_todos(self):
        respuesta = requests.get(self.url)
        if respuesta.status_code == 200:
            return respuesta.json()
        else:
            return None
    
    def obtener_indicador(self, nombre, fecha=None):
        if fecha:
            url = f"{self.url}{nombre}{fecha}"
        else:
            url = f"{self.url}{nombre}"
        
        respuesta = requests.get(url)
        if respuesta.status_code == 200:
            return respuesta.json()
        else:
            return None
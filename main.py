import os
from datetime import datetime
from autententicacion import AuthSystem
from API import APIIndicadores
from indicadores import IndicadoresService

def limpiar():
    os.system('cls' if os.name == 'nt' else 'clear')

def menu_principal():
    print("=" * 50)
    print("   SISTEMA GESTIÓN EMPLEADOS - ECOTECH")
    print("=" * 50)
    print("1. Entrar")
    print("2. Registrarse")
    print("3. Salir")

def menu_admin():
    print("\n" + "=" * 30)
    print("   MENÚ ADMIN")
    print("=" * 30)
    print("1. Ver empleados")
    print("2. Consultar indicadores")
    print("3. Ver historial de consultas")
    print("4. Salir")

def menu_normal():
    print("\n" + "=" * 30)
    print("   MENÚ USUARIO")
    print("=" * 30)
    print("1. Consultar indicadores")
    print("2. Ver mis consultas")
    print("3. Salir")

def mostrar_indicadores(api, servicio, usuario_id):
    limpiar()
    print("--- CONSULTAR INDICADORES ---\n")
    
    print("Opciones:")
    print("1. Ver todos los indicadores de hoy")
    print("2. Buscar indicador específico")
    
    op = input("\nElige: ")
    
    if op == "1":
        datos = api.obtener_todos()
        if datos:
            print("\n--- INDICADORES DE HOY ---")
            
            if 'uf' in datos:
                uf = datos['uf']['valor']
                print(f"UF: ${uf:,}")
                servicio.guardar_consulta(usuario_id, "UF", uf, datetime.now().strftime('%Y-%m-%d'))
            
            if 'ivp' in datos:
                ivp = datos['ivp']['valor']
                print(f"IVP: ${ivp:,}")
                servicio.guardar_consulta(usuario_id, "IVP", ivp, datetime.now().strftime('%Y-%m-%d'))
            
            if 'dolar' in datos:
                dolar = datos['dolar']['valor']
                print(f"Dólar: ${dolar:,}")
                servicio.guardar_consulta(usuario_id, "Dólar", dolar, datetime.now().strftime('%Y-%m-%d'))
            
            if 'euro' in datos:
                euro = datos['euro']['valor']
                print(f"Euro: €{euro:,}")
                servicio.guardar_consulta(usuario_id, "Euro", euro, datetime.now().strftime('%Y-%m-%d'))
            
            if 'ipc' in datos:
                ipc = datos['ipc']['valor']
                print(f"IPC: {ipc}%")
                servicio.guardar_consulta(usuario_id, "IPC", ipc, datetime.now().strftime('%Y-%m-%d'))
            
            if 'utm' in datos:
                utm = datos['utm']['valor']
                print(f"UTM: ${utm:,}")
                servicio.guardar_consulta(usuario_id, "UTM", utm, datetime.now().strftime('%Y-%m-%d'))
        else:
            print("No se pudieron obtener los datos")
    
    elif op == "2":
        print("\nIndicadores disponibles: uf, ivp, dolar, euro, ipc, utm")
        indicador = input("Nombre del indicador: ").lower()
        fecha = input("Fecha (YYYY-MM-DD) o Enter para hoy: ")
        
        if not fecha:
            fecha = datetime.now().strftime('%Y-%m-%d')
        
        datos = api.obtener_indicador(indicador, fecha)
        if datos and 'serie' in datos and len(datos['serie']) > 0:
            valor = datos['serie'][0]['valor']
            print(f"\n{indicador.upper()} el {fecha}: ${valor:,}")
            
            guardar = input("\n¿Guardar consulta? (s/n): ").lower()
            if guardar == 's':
                if servicio.guardar_consulta(usuario_id, indicador.upper(), valor, fecha):
                    print("Consulta guardada")
                else:
                    print("Error al guardar")
        else:
            print("No se encontró el indicador")
    
    input("\nPresiona Enter para continuar...")

def ver_historial_usuario(servicio, usuario_id):
    limpiar()
    print("--- MIS CONSULTAS ---\n")
    
    consultas = servicio.ver_historial(usuario_id)
    
    if consultas:
        print("Indicador | Fecha Consulta | Valor | Fecha Registro")
        print("-" * 60)
        for consulta in consultas:
            print(f"{consulta[0]:10} | {consulta[1]:13} | ${consulta[2]:,} | {consulta[3]}")
    else:
        print("No hay consultas registradas")
    
    input("\nPresiona Enter para continuar...")

def ver_empleados():
    limpiar()
    print("--- EMPLEADOS ---\n")
    print("(Esta función se implementará después)")
    print("Aquí irá el CRUD de empleados")
    input("\nPresiona Enter para continuar...")

def main():
    auth = AuthSystem()
    api = APIIndicadores()
    servicio = IndicadoresService()
    
    while True:
        limpiar()
        menu_principal()
        
        op = input("\nOpción: ")
        
        if op == "1":
            limpiar()
            print("INICIAR SESIÓN")
            user = input("Usuario: ")
            pwd = input("Contraseña: ")
            
            ok, msg = auth.iniciar_sesion(user, pwd)
            print(f"\n{msg}")
            
            if ok:
                input("\nEnter para continuar...")
                
                while True:
                    limpiar()
                    print(f"Usuario: {auth.usuario_actual['username']} | Rol: {auth.usuario_actual['role']}")
                    
                    if auth.es_admin():
                        menu_admin()
                        op2 = input("\nOpción: ")
                        
                        if op2 == "1":
                            ver_empleados()
                        elif op2 == "2":
                            mostrar_indicadores(api, servicio, auth.usuario_actual['id'])
                        elif op2 == "3":
                            ver_historial_usuario(servicio, auth.usuario_actual['id'])
                        elif op2 == "4":
                            auth.logout()
                            break
                        else:
                            print("Opción no válida")
                            input("Enter...")
                    
                    else:
                        menu_normal()
                        op2 = input("\nOpción: ")
                        
                        if op2 == "1":
                            mostrar_indicadores(api, servicio, auth.usuario_actual['id'])
                        elif op2 == "2":
                            ver_historial_usuario(servicio, auth.usuario_actual['id'])
                        elif op2 == "3":
                            auth.logout()
                            break
                        else:
                            print("Opción no válida")
                            input("Enter...")
        
        elif op == "2":
            limpiar()
            print("REGISTRARSE")
            user = input("Nuevo usuario: ")
            pwd = input("Contraseña: ")
            
            es_admin = input("¿Es admin? (s/n): ").lower() == 's'
            
            ok, msg = auth.registrar(user, pwd, es_admin)
            print(f"\n{msg}")
            input("\nEnter para continuar...")
        
        elif op == "3":
            print("\n¡Hasta luego!")
            break
        
        else:
            print("\nOpción no válida")
            input("Enter...")

if __name__ == "__main__":
    main()
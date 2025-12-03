from conexion_bd import ConexionBD

class IndicadoresService:
    def guardar_consulta(self, usuario_id, indicador, valor, fecha):
        try:
            usuario_id_int = int(usuario_id)
            valor_float = float(valor)
            
            c = ConexionBD()
            sql = """
                INSERT INTO consultas_indicadores 
                (usuario_id, indicador, valor, fecha_consulta, fuente)
                VALUES(:1, :2, :3, TO_DATE(:4, 'YYYY-MM-DD'), 'mindicador.cl')
            """
            
            c.cursor.execute(sql, [usuario_id_int, indicador, valor_float, fecha])
            c.conexion.commit()
            return True
            
        except Exception as e:
            print(f"Error al guardar: {e}")
            if 'c' in locals():
                c.conexion.rollback()
            return False
        finally:
            if 'c' in locals():
                c.cursor.close()
                c.conexion.close()
    
    def ver_historial(self, usuario_id):
        try:
            usuario_id_int = int(usuario_id)
            c = ConexionBD()
            
            sql = """
                SELECT indicador, TO_CHAR(fecha_consulta, 'DD/MM/YYYY'), valor, 
                       TO_CHAR(fecha_registro, 'DD/MM/YYYY HH24:MI')
                FROM consultas_indicadores 
                WHERE usuario_id = :1 
                ORDER BY fecha_registro DESC
            """
            
            c.cursor.execute(sql, [usuario_id_int])
            resultados = c.cursor.fetchall()
            return resultados
            
        except Exception as e:
            print(f"Error al obtener historial: {e}")
            return []
        finally:
            if 'c' in locals():
                c.cursor.close()
                c.conexion.close()
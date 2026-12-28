#!/usr/bin/env python3
"""Crea datos/demo.db con datos INVENTADOS. Ningún cliente es real. Uso: python3 demo.py (la recrea)."""
import datetime as dt
from pathlib import Path
import nucleo as N

def sembrar(ruta, hoy=None):
    hoy = hoy or dt.date.today()
    Path(ruta).unlink(missing_ok=True); N.iniciar(ruta)
    con = N.conectar(ruta)
    P = {x['id']: x['precio'] for x in N.NEGOCIO['precios']['paquetes']}
    d = lambda n: (hoy + dt.timedelta(days=n)).isoformat()
    g = lambda ent, **k: N.guardar(con, ent, k)
    with con:
        a = g('clientes', nombre='FICTICIO · Gestoría Demo Alfa', sector='gestorias', ciudad='Madrid', estado='activo')
        b = g('clientes', nombre='FICTICIO · Clínica Demo Beta', sector='clinicas-dentales', ciudad='Getafe', estado='activo')
        c = g('clientes', nombre='FICTICIO · Distribuciones Demo Gamma', sector='distribuidores', ciudad='Alcorcón')
        g('contactos', cliente_id=a, nombre='Persona Ficticia Uno', cargo='Gerencia', email='uno@example.com', origen='Recomendación (ficticia)')
        g('contactos', cliente_id=b, nombre='Persona Ficticia Dos', cargo='Recepción', email='dos@example.com', origen='Web (ficticio)')
        crit = lambda *v: dict(zip([x['id'] for x in N.CRITERIOS], v))
        o1 = g('oportunidades', cliente_id=a, titulo='Registro de facturas recibidas', etapa='ganada', valor=P['piloto'], probabilidad=100, ruta='B', **crit(5,3,4,4,4,4,4,2,2))
        g('oportunidades', cliente_id=b, titulo='Recordatorios de citas', etapa='propuesta', valor=P['auditoria'], probabilidad=60, ruta='A', **crit(5,2,4,3,4,3,3,2,3))
        g('oportunidades', cliente_id=c, titulo='Pedidos por correo a hoja de cálculo', etapa='conversacion', valor=P['proyecto'], probabilidad=25, ruta='A', **crit(4,3,3,3,2,1,3,4,3))
        p1 = g('proyectos', cliente_id=a, oportunidad_id=o1, nombre='Piloto de facturas', estado='en pruebas', precio=P['piloto'], horas_previstas=18, coste_variable=40, inicio=d(-30), fin_previsto=d(10))
        p2 = g('proyectos', cliente_id=b, nombre='Diagnóstico NODA', estado='cerrado', precio=P['diagnostico'], horas_previstas=6, inicio=d(-60), fin_previsto=d(-45))
        for dias, hs, txt, pr, fc in [(-28,4,'Reglas y excepciones',p1,'si'),(-21,6,'Construcción del flujo',p1,'si'),(-12,5,'Pruebas',p1,'si'),(-3,3.5,'Ajustes',p1,'si'),
                                     (-2,2,'Preparación comercial',p1,'no'),(-55,7,'Sesión e informe',p2,'si')]:
            g('horas', proyecto_id=pr, fecha=d(dias), horas=hs, concepto=txt, facturable=fc)
        g('tareas', proyecto_id=p1, titulo='Acordar qué hacer con facturas ilegibles', prioridad='alta', vence=d(-2))
        g('tareas', proyecto_id=p1, titulo='Preparar manual de uso', vence=d(6))
        g('entregables', proyecto_id=p1, nombre='Informe de pruebas', fecha_prevista=d(-1))
        g('entregables', proyecto_id=p1, nombre='Manual y formación', fecha_prevista=d(9))
        g('entregables', proyecto_id=p2, nombre='Hoja de ruta', estado='aceptado', fecha_prevista=d(-45), fecha_entrega=d(-46))
        g('incidencias', cliente_id=a, proyecto_id=p1, titulo='Un PDF escaneado no se lee', severidad='media', abierta_el=d(-4))
        g('mantenimientos', cliente_id=b, plan='Cuidado Base', cuota=120, horas_mes=1.5, inicio=d(-340), renovacion=d(25))
        g('seguimientos', cliente_id=c, asunto='Llamar tras la conversación inicial', vence=d(-5))
        g('seguimientos', cliente_id=b, asunto='Revisar propuesta', vence=d(3))
        au = g('automatizaciones', cliente_id=a, proyecto_id=p1, nombre='Facturas: del correo a la hoja', herramienta='n8n', estado='pruebas', responsable='Persona Ficticia Uno', descripcion='Extrae datos y deja las dudosas para revisión.')
        g('versiones', automatizacion_id=au, version='0.1', fecha=d(-20), cambios='Primer flujo completo', reversion='Desactivar el flujo y volver al registro manual')
        g('versiones', automatizacion_id=au, version='0.2', fecha=d(-6), cambios='Control de duplicados', reversion='Importar la versión 0.1')
        q = N.crear_presupuesto(con, a, d(-35), 30, 'Forma de pago: 50 % al aceptar y 50 % a la entrega.')
        N.anadir_linea(con, q, 'Piloto: registro de facturas recibidas', 1, P['piloto'])
        N.cambiar_estado(con, q, 'enviado'); N.cambiar_estado(con, q, 'aceptado')
        q2 = N.crear_presupuesto(con, b, d(-2), 30, '')
        N.anadir_linea(con, q2, 'Auditoría de procesos (recepción y administración)', 1, P['auditoria'])
        N.anadir_linea(con, q2, 'Sesión de formación práctica', 1, 450)
    con.close()

if __name__ == '__main__':
    r = N.AQUI/'datos'/'demo.db'; sembrar(r); print('Creada', r)

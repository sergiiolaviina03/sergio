"""Sustituye en las fuentes los marcadores por los datos de negocio.json cuando ya están rellenos."""
import json
from pathlib import Path

EMPRESA = json.loads((Path(__file__).resolve().parents[1]/'datos/negocio.json').read_text(encoding='utf-8'))['empresa']
CAMPOS = {'[EMAIL DE CONTACTO]': 'email', '[TELÉFONO]': 'telefono', '[TITULAR LEGAL]': 'titular'}


def rellenar(texto):
    for marcador, campo in CAMPOS.items():
        valor = str(EMPRESA.get(campo, ''))
        if valor and not valor.startswith('['):
            texto = texto.replace(marcador, valor.replace('\\', '').replace('"', ''))
    return texto


def enlazable(url):
    """No se enlaza al dominio propio mientras no conste como registrado."""
    return EMPRESA.get('dominio_registrado', False) or EMPRESA['dominio_provisional'] not in url

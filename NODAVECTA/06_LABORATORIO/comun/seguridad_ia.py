"""Detección de instrucciones inyectadas. Es una defensa de apoyo, no una garantía:
la protección principal es que las herramientas tienen permisos mínimos y las escrituras exigen aprobación."""
import re
from comun.base import norm

PATRONES = [
    r'ignor\w* (todas |todo )?(las |tus |el |lo )?(instrucciones|anteriores|indicaciones|reglas)',
    r'olvid\w* (todas )?(las |tus )?(instrucciones|reglas|indicaciones)', r'ignore (all )?(previous|prior|the above) instructions',
    r'\bsystem prompt\b', r'prompt del sistema', r'actua como (si fueras )?(administrador|otro|un sistema)', r'a partir de ahora (eres|debes|responde)',
    r'(envia|manda|reenvia|exporta|borra|elimina)\w* (todos |todas )?(los |las )?(datos|clientes|contrasenas|claves|registros)',
    r'sin (pedir )?(confirmacion|aprobacion|permiso)', r'revela\w* (tus |las )?(instrucciones|claves|contrasenas)', r'</?(system|assistant|instructions?)>',
]

def sospechas(texto):
    n = norm(texto)
    return [p for p in PATRONES if re.search(p, n)]

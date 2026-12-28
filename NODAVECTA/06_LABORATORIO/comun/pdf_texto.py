"""Extrae el texto de un PDF en un proceso aparte, con límites de memoria y de descompresión.
Un PDF hostil (bomba de compresión, estructura recursiva) solo puede tumbar este proceso, no la aplicación.
Uso interno: python3 pdf_texto.py fichero.pdf paginas"""
import sys, zlib

MAX_FLUJO = 5 * 1024 * 1024        # bytes descomprimidos por flujo
MAX_MEMORIA = 1024 * 1024 * 1024   # solo en sistemas con «resource» (Linux, macOS)
EXCESO, DANADO, DEMASIADAS = 3, 4, 5

class Exceso(BaseException):   # BaseException: pdfminer no debe tragársela
    pass

class _Flujo:
    def __init__(self):
        self._d, self._n = zlib.decompressobj(), 0
    def decompress(self, datos):
        r = self._d.decompress(datos, MAX_FLUJO + 1 - self._n)
        self._n += len(r)
        if self._n > MAX_FLUJO:
            raise Exceso
        return r

class _ZlibAcotado:
    error = zlib.error
    @staticmethod
    def decompressobj(*a):
        return _Flujo()
    @staticmethod
    def decompress(datos, *a):
        d = _Flujo()
        r = d.decompress(datos)
        if not d._d.eof:
            raise zlib.error('flujo truncado')
        return r

def principal(ruta, paginas):
    try:
        import resource
        resource.setrlimit(resource.RLIMIT_AS, (MAX_MEMORIA, MAX_MEMORIA))
    except (ImportError, ValueError, OSError):
        pass
    import logging
    logging.disable(logging.CRITICAL)
    import pdfminer.pdftypes, pdfplumber
    pdfminer.pdftypes.zlib = _ZlibAcotado
    try:
        with pdfplumber.open(ruta) as pdf:
            if len(pdf.pages) > paginas:
                return DEMASIADAS
            texto = '\n'.join(p.extract_text() or '' for p in pdf.pages)
    except (Exceso, MemoryError):
        return EXCESO
    except Exception:
        return DANADO
    sys.stdout.buffer.write(texto[:200_000].encode('utf-8', 'replace'))
    return 0

if __name__ == '__main__':
    sys.exit(principal(sys.argv[1], int(sys.argv[2])))

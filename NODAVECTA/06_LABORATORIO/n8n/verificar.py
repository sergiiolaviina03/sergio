"""Verifica los flujos contra un n8n REAL: importa, ejecuta los manuales y llama al webhook.
Uso: python3 n8n/verificar.py /ruta/a/node_modules/.bin/n8n     (usa un directorio temporal como N8N_USER_FOLDER)"""
import json, os, signal, subprocess, sys, tempfile, time, urllib.request, urllib.error
from datetime import datetime, timezone
from pathlib import Path
AQUI = Path(__file__).resolve().parent
ESPERADO = {'NodaCorreo000001': {'Cola de revision humana': 2, 'Preparar borrador': 2},
            'NodaAproba000001': {'Pedir decision humana': 2, 'Registrar resultado': 2}}

def main(binario):
    tmp = tempfile.mkdtemp()
    env = dict(os.environ, N8N_USER_FOLDER=tmp, N8N_DIAGNOSTICS_ENABLED='false', N8N_VERSION_NOTIFICATIONS_ENABLED='false',
               N8N_TEMPLATES_ENABLED='false', N8N_PERSONALIZATION_ENABLED='false', N8N_PORT='5699', N8N_LISTEN_ADDRESS='127.0.0.1', N8N_RUNNERS_BROKER_PORT='5697')
    def n8n(*a, t=240):
        r = subprocess.run([binario, *a], env=env, capture_output=True, text=True, timeout=t)
        return r.returncode, r.stdout + r.stderr
    informe = {'fecha': datetime.now(timezone.utc).isoformat(timespec='seconds'), 'n8n': n8n('--version')[1].strip().splitlines()[-1], 'pruebas': []}
    def anota(que, ok, detalle=''):
        informe['pruebas'].append({'prueba': que, 'ok': bool(ok), 'detalle': detalle}); print('OK ' if ok else 'MAL', que, detalle)
    for f in sorted(AQUI.glob('*.json')):
        if f.name == 'verificacion.json':
            continue
        c, out = n8n('import:workflow', f'--input={f}')
        anota(f'importar {f.name}', c == 0 and 'Successfully imported' in out, out.strip().splitlines()[-1][:150])
    for ident, nodos in ESPERADO.items():
        c, out = n8n('execute', f'--id={ident}', '--rawOutput', t=300)
        try:
            datos = json.loads(out[out.index('\n{') + 1 if not out.startswith('{') else 0:])
            run = datos['data']['resultData']['runData']
            cuenta = {n: sum(len(r or []) for r in run[n][0]['data']['main']) for n in nodos if n in run}
            anota(f'ejecutar {ident}', cuenta == nodos, f'elementos por salida: {cuenta}')
        except (ValueError, KeyError) as e:
            anota(f'ejecutar {ident}', False, f'{type(e).__name__}: {out[-300:]}')
    c, out = n8n('publish:workflow', '--id=NodaFormul000001')
    if c:
        c, out = n8n('update:workflow', '--id=NodaFormul000001', '--active=true')
    srv = subprocess.Popen([binario, 'start'], env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
    try:
        url = 'http://127.0.0.1:5699/webhook/nodavecta-formulario'
        def post(d):
            req = urllib.request.Request(url, json.dumps(d).encode(), {'Content-Type': 'application/json'})
            opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
            try:
                with opener.open(req, timeout=20) as r:
                    return r.status, json.load(r)
            except urllib.error.HTTPError as e:
                return e.code, json.loads(e.read() or b'{}')
        bueno = {'id_envio': 'W-1', 'nombre': 'Clara Prueba', 'email': 'clara@example.com', 'nif': '12345678Z', 'cp': '28013', 'consentimiento': True}
        limite = time.time() + 180
        while True:
            try:
                e1, r1 = post(bueno)
                if e1 != 404:
                    break
            except (OSError, ValueError):
                e1, r1 = 0, {}
            if time.time() > limite:
                break
            time.sleep(3)
        anota('webhook: envío válido -> 200', e1 == 200 and r1.get('valido') is True, f'{e1} {r1}')
        e2, r2 = post(dict(bueno, nif='12345678A', consentimiento=False))
        anota('webhook: envío no válido -> 422', e2 == 422 and len(r2.get('errores', [])) == 2, f'{e2} {r2}')
    finally:
        os.killpg(srv.pid, signal.SIGTERM); srv.wait(30)
    (AQUI / 'verificacion.json').write_text(json.dumps(informe, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    return 0 if all(p['ok'] for p in informe['pruebas']) else 1

if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))

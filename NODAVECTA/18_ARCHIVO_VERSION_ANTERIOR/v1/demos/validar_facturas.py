"""Demo ejecutable offline, datos sintéticos. No procesa PDFs ni sistemas reales."""
import json,csv,sys
from decimal import Decimal, InvalidOperation
from pathlib import Path
HERE=Path(__file__).resolve().parent

def validar(rows):
    seen=set(); results=[]
    for r in rows:
        k=(r.get('proveedor'),r.get('numero'))
        reason='Listo para revisar'
        if not all(k): reason='Campo obligatorio ausente'
        elif k in seen: reason='Duplicado'
        else:
            try:
                base,iva,total=[Decimal(str(r[c])) for c in ('base','iva','total')]
                if not all(x.is_finite() for x in (base,iva,total)): reason='Importe no válido'
                elif abs(base+iva-total)>Decimal('0.01'): reason='Total no cuadra'
            except (InvalidOperation,KeyError,ValueError): reason='Importe no válido'
        if all(k): seen.add(k)
        results.append({**r,'estado':reason})
    return results

def run():
    rows=json.loads((HERE/'datos_demo.json').read_text())['facturas']; result=validar(rows)
    assert [r['estado'] for r in result]==['Listo para revisar','Total no cuadra','Duplicado','Listo para revisar']
    assert validar([{'numero':'x','proveedor':'y','base':'NaN','iva':0,'total':0}])[0]['estado']=='Importe no válido'
    assert validar([{'numero':'x'}])[0]['estado']=='Campo obligatorio ausente'
    with (HERE/'resultado-demo.csv').open('w',encoding='utf-8-sig',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=['numero','proveedor','base','iva','total','estado'],delimiter=';');writer.writeheader();writer.writerows(result)
    print('6 comprobaciones correctas; 4 entradas, 2 listas para revisar, 2 excepciones, 0 pagos.')
if __name__=='__main__':run()

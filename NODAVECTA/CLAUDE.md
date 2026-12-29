# NODAVECTA — instrucciones permanentes

Consultoría de automatización, integración e IA para pymes en España. Proyecto en fase de lanzamiento.

## Reglas que no se rompen
- No inventar clientes, testimonios, certificaciones, colaboraciones, cifras reales ni casos de éxito. Lo simulado se rotula «SIMULADO» o «EJEMPLO FICTICIO».
- No publicar la web, contratar, pagar ni enviar comunicaciones sin autorización expresa del titular.
- El repositorio remoto es público: no hacer push sin autorización expresa.
- No afirmar disponibilidad legal de marca o dominio. Plantillas legales ≠ asesoramiento jurídico.
- No inventar volúmenes de búsqueda ni datos de mercado; citar fuente y fecha o declarar que no hay dato.
- Sin credenciales ni datos personales reales en el repositorio. Excepción decidida por el titular: la cara visible es Sergio Laviña Pérez (solo nombre y cargo; sin biografía, foto ni contacto que no facilite).
- Trato de tú en todo lo dirigido al lector.
- Español de España, frases claras, sin grandilocuencia.

## Fuentes únicas de verdad
- Empresa, precios, Método VECTA, Índice NODA: `_sistema/datos/negocio.json`
- Marca: `_sistema/datos/marca.json` (cobalto = automático; naranja = decisión humana)
- Contrato de rutas y formatos: `_sistema/CONTRATO.md`
- Catálogo y sectores: `05_CATALOGO_AUTOMATIZACIONES/datos/*.json`

## Generadores
- Identidad: `python3 _sistema/lib/brand.py`
- Documentos (Markdown → PDF + DOCX): `python3 _sistema/lib/docgen.py <carpeta>/fuentes/x.md`
- Presentaciones (JSON → PPTX + PDF): `python3 _sistema/lib/deckgen.py <carpeta>/fuentes/x.json --pdf`
- Todo: `python3 _sistema/construir.py`

Nunca editar a mano un PDF, DOCX, PPTX o HTML generado: se edita la fuente y se regenera.

## Para continuar tras una interrupción
Leer `PROGRESS.md` (estado y siguiente paso), `MASTER_PLAN.md` y `DECISIONS.md`. No marcar como hecho lo no verificado.

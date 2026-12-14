import sys; sys.path.insert(0,'/home/user/sergio/curso_vet_II/engine')
O='#E8741E'
BR={
 'def':('Definición','L',0,['Degenerativa idiopática','Mitral y tricúspide','Engrosamiento nodular','Nº 1 adquirida del perro']),
 'eti':('Etiología','L',1,['Desconocida','Hereditaria: Teckel, CKCS','Colágeno ↓ · elastina ↑','Prolapso mitral']),
 'epi':('Epidemiología','L',2,['Razas pequeñas, &lt;15 kg','&gt;9 a: 58 % · &gt;13 a: 85 %','CKCS: 3-4 a ♂ · 4-5 a ♀','Machos 1,5 : 1']),
 'fis':('Fisiopatología','L',3,['Regurgitación VI → AI','3 compensatorios','↑ presión AI → edema','Tricúspide → ascitis']),
 'evo':('Evolución','L',4,['Fase preclínica larga',dict(t='Estadio C: &lt;1 año',red=True),'Razas grandes: peor']),
 'com':('Complicaciones','R',0,['Tos (AI + vía aérea)','Arritmias (ESV, FA)','Hipertensión pulmonar',dict(t='Rotura AI → derrame',red=True)]),
 'sig':('Signos clínicos','R',1,['Tos seca (1.º)','Disnea, taquipnea','Intolerancia al ejercicio','Caquexia · ascitis']),
 'est':('Estadios ACVIM','R',2,['A · B1 · B2','C (Ca/Cc) · D (Da/Dc)','B2: VHS &gt;11,5','AI/Ao &gt;1,6 · LVIDDN &gt;1,7']),
 'dia':('Diagnóstico','R',3,['Soplo sistólico ápex izq.','Rx: AI, VHS','Eco + Doppler','ECG: arritmias']),
 'tto':('Tratamiento','R',4,['B2: pimobendan','C/D: furosemida','Espironolactona (Cc)','SRR &lt;30 rpm']),
}
def prev(m, keys):
    """ramas ya completadas: aparecen desde el principio"""
    for k in keys:
        t,side,slot,kids=BR[k]; m.branch(t,side,slot,kids)
def build(m, key):
    t,side,slot,kids=BR[key]; return m.branch(t,side,slot)
def kids(key): return BR[key][3]

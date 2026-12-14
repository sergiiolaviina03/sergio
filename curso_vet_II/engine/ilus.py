"""Ilustraciones educativas vectoriales propias (esquemáticas, no son imágenes clínicas reales)."""
def heart(sh, w=800):
    """Corazón en eje largo, 4 cámaras. sh: dict capa->beat. Capas: flow, jet, la_big, lv_big, lab, tric"""
    g=lambda k: f'data-show="{sh[k]}"' if k in sh else 'style="display:none"'
    return f'''<svg viewBox="0 0 800 640" width="{w}" xmlns="http://www.w3.org/2000/svg" font-family="Inter,sans-serif">
<defs><marker id="ar" viewBox="0 0 10 10" markerUnits="userSpaceOnUse" markerWidth="30" markerHeight="30" refX="6" refY="5" orient="auto"><path d="M1,1 L9,5 L1,9z" fill="#2B6CB0"/></marker>
<marker id="ao" viewBox="0 0 10 10" markerUnits="userSpaceOnUse" markerWidth="30" markerHeight="30" refX="6" refY="5" orient="auto"><path d="M1,1 L9,5 L1,9z" fill="#E8741E"/></marker></defs>
<path d="M395,255 C255,235 150,335 210,480 C250,565 335,605 398,565 Z" fill="#BFD7EA" stroke="#2c4a63" stroke-width="5"/>
<path d="M405,255 C565,235 665,335 605,478 C565,565 475,608 402,565 Z" fill="#F4C7C3" stroke="#7a2e2e" stroke-width="5"/>
<ellipse cx="255" cy="175" rx="100" ry="68" fill="#BFD7EA" stroke="#2c4a63" stroke-width="5"/>
<ellipse cx="545" cy="175" rx="102" ry="68" fill="#F4C7C3" stroke="#7a2e2e" stroke-width="5"/>
<path d="M450,248 L430,215 M640,255 L450,248" stroke="none"/>
<g stroke="#4a2020" stroke-width="6" fill="none" stroke-linecap="round"><path d="M452,250 L590,252"/></g>
<g stroke="#8a6d3b" stroke-width="2.5" fill="none"><path d="M470,252 L478,395 M520,252 L520,400 M570,252 L560,395"/></g>
<ellipse cx="478" cy="410" rx="16" ry="26" fill="#9c4a4a"/><ellipse cx="560" cy="408" rx="16" ry="26" fill="#9c4a4a"/>
<g stroke="#2c4a63" stroke-width="6" fill="none" stroke-linecap="round"><path d="M200,252 L342,252"/></g>
<g {g('la_big')} fill="none" stroke="#E8741E" stroke-width="6" stroke-dasharray="14 9"><ellipse cx="560" cy="150" rx="150" ry="105"/></g>
<g {g('lv_big')} fill="none" stroke="#E8741E" stroke-width="6" stroke-dasharray="14 9"><path d="M415,235 C610,205 745,330 665,495 C610,600 480,640 402,590"/></g>
<g {g('flow')} fill="none" stroke="#2B6CB0" stroke-width="9" marker-end="url(#ar)"><path data-draw="{sh.get('flow',0)}" d="M515,150 C515,210 495,310 478,430"/></g>
<g {g('jet')} fill="none" stroke="#E8741E" stroke-width="11" marker-end="url(#ao)"><path data-draw="{sh.get('jet',0)}" d="M575,420 C600,350 600,280 575,190"/></g>
<g {g('lab')} font-size="30" font-weight="700" text-anchor="middle" fill="#1F2A37"><text x="560" y="172">AI</text><text x="255" y="172">AD</text><text x="520" y="520">VI</text><text x="270" y="520">VD</text><text x="690" y="262" font-size="24" fill="#4a2020">mitral</text><text x="110" y="262" font-size="24" fill="#2c4a63">tricúspide</text></g>
<g {g('tric')} fill="none" stroke="#E8741E" stroke-width="10" marker-end="url(#ao)"><path data-draw="{sh.get('tric',0)}" d="M280,400 C270,340 262,280 258,200"/></g>
</svg>'''

def mitral(sh, w=900):
    """Válvula mitral: cierre normal vs. degenerada con prolapso. Capas: n (normal), d (degenerada), p (prolapso), r (rotura cuerda), lab"""
    g=lambda k: f'data-show="{sh[k]}"' if k in sh else 'style="display:none"'
    def panel(x0, kind):
        # atrio arriba, ventrículo abajo, plano valvular en y=200
        s=f'<g transform="translate({x0},0)"><rect x="10" y="20" width="400" height="160" rx="30" fill="#F4C7C3" opacity=".55"/><rect x="10" y="215" width="400" height="260" rx="30" fill="#F4C7C3" opacity=".9"/>'
        s+='<line x1="10" y1="200" x2="410" y2="200" stroke="#7a2e2e" stroke-width="3" stroke-dasharray="10 8"/>'
        s+='<ellipse cx="150" cy="440" rx="22" ry="34" fill="#9c4a4a"/><ellipse cx="270" cy="440" rx="22" ry="34" fill="#9c4a4a"/>'
        if kind=='n':
            s+='<path d="M60,200 C110,230 175,225 205,205" fill="none" stroke="#4a2020" stroke-width="11" stroke-linecap="round"/><path d="M355,200 C305,230 240,225 210,205" fill="none" stroke="#4a2020" stroke-width="11" stroke-linecap="round"/>'
            s+='<g stroke="#8a6d3b" stroke-width="3" fill="none"><path d="M120,222 L150,410 M175,225 L150,410 M245,225 L270,410 M300,222 L270,410"/></g>'
        else:
            s+='<path d="M60,200 C110,235 170,240 200,215" fill="none" stroke="#4a2020" stroke-width="22" stroke-linecap="round"/>'
            s+='<path d="M355,200 C320,150 255,120 215,160" fill="none" stroke="#4a2020" stroke-width="22" stroke-linecap="round"/>'
            s+='<g stroke="#8a6d3b" stroke-width="3" fill="none"><path d="M120,225 L150,410 M175,232 L150,410"/><path d="M300,190 L270,410" stroke-dasharray="3 7"/></g>'
        return s+'</g>'
    return f'''<svg viewBox="0 0 900 520" width="{w}" xmlns="http://www.w3.org/2000/svg" font-family="Inter,sans-serif"><defs><marker id="am" viewBox="0 0 10 10" markerUnits="userSpaceOnUse" markerWidth="30" markerHeight="30" refX="6" refY="5" orient="auto"><path d="M1,1 L9,5 L1,9z" fill="#E8741E"/></marker></defs>
<g {g('n')}>{panel(20,'n')}<text x="230" y="505" font-size="30" font-weight="700" text-anchor="middle" fill="#1F2A37">Valva normal: coapta</text></g>
<g {g('d')}>{panel(470,'d')}<text x="680" y="505" font-size="30" font-weight="700" text-anchor="middle" fill="#1F2A37">Valva degenerada</text></g>
<g {g('p')} fill="none" stroke="#E8741E" stroke-width="8" stroke-dasharray="12 8" marker-end="url(#am)"><path d="M780,225 L780,100"/></g>
<g {g('p')} font-size="26" font-weight="700" fill="#E8741E"><text x="885" y="80" text-anchor="end">prolapso</text></g>
<g {g('r')}><circle cx="768" cy="330" r="20" fill="none" stroke="#C62828" stroke-width="5"/><text x="890" y="378" font-size="24" font-weight="700" fill="#C62828" text-anchor="end">cuerda rota</text></g>
<g {g('j')} fill="none" stroke="#E8741E" stroke-width="10" marker-end="url(#am)"><path data-draw="{sh.get('j',0)}" d="M640,420 C650,330 640,240 640,120"/></g>
</svg>'''

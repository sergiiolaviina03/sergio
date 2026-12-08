import json,re,sys,collections
TOPICS=[
("C04","pericárd|pericardi|taponamiento|alternancia eléctrica"),
("C06","arritmi|electrocardiogr|fibrilaci|bloqueo av|complejos prematuros|marcapasos|holter|síncope"),
("C05","congénit|estenosis (sub)?aórtica|estenosis pulmonar|ductus|conducto arterioso|comunicación interventricular|tetral+og|burbujas|microburbujas|shunt.*(izquierda|derecha).*(card|corazón)"),
("C03","cardiomiopat|cmh|cmd|cmr|miocardi|taurina|nt-?probnp"),
("C02","valvular|endocardiosis|dvc|dvm|endocarditis|mitral|acvim|estadio b"),
("C01","insuficiencia card|mecanismos compensatorios|insuficiencia cardi|fallo card|icc|renina|frank|natriur|neurohorm|adrenérgic|tos card|caquexia card|hipertrofia (excéntrica|concéntrica)"),
("P04","pleura|quilot|piot|neumot|toracocent|hidrot"),
("P03","neumon|edema pulmonar|tromboembol|hipertensión pulmonar|parénquima|eosinofíl|dirofil|vascular pulmon|lavado broncoalveolar"),
("P02","tráque|traque|bronqu|asma|tos de las perreras|cirdc|bordetella|teofilina"),
("P01","nasal|nariz|rin(itis|orrea)|aspergil|criptoco|lar[ií]ng|complejo respiratorio|braquic|paladar|estridor|estertor|epistaxis|sangrado nasal|husky|ollos|ojos"),
("E01","cólico|caballo|equin|potro|reflujo nasogástrico"),
("R04","ternero|neonatal|calostro|ruminal drinking|destete|lactante|halofuginona|criptosporid|deshidrataci.*ternero|enrofloxacina|abomasitis"),
("R03","abomaso|ciego|\\bdai\\b|\\bdad\\b|ping|abomas"),
("R01","timpanismo|meteorismo|retículo|reticul|rpt|vagal|rumen en l|eructo|rumia|cuerpo extraño.*(vaca|rumiante|bovino)"),
("R02","indigestión|acidosis ruminal|alcalosis|ruminal|rumen"),
("D08","pancrea|tli\\b|ipe\\b|lipasa"),
("D07","shunt|portosist|lipidosis|colang|cobre|hepatitis|encefalopat|urato|biurato"),
("D06","hígado|hepát|hepatob|ácidos biliares|alt\\b|fosfatasa|ggt|bilirrub|colestas"),
("D05","diarrea crónica|enteropat|ibd|eii|cobalamina|colitis|megacolon|constip|estreñ|sobrecrecimiento|linfangiect|perdedora de prote|intestino grueso|dieta"),
("D04","diarrea aguda|diarrea|parvo|gastroenter|hemorrágica"),
("D03","gástric|estómago|gastritis|vómito|úlcera|dilatación-vólvulo|dilatación-torsión|dvg|lactulosa|gluten|celiac"),
("D02","esófag|regurgit|megaesófago"),
("D01","disfagia|orofar|deglución|faring|cavidad oral"),
]
BLOCKS_A=[(2,23,'C'),(24,49,'P'),(50,69,'D'),(70,91,'R'),(92,94,'E')]
def allowed(q):
    if q['src']!='A': return None
    for a,b,k in BLOCKS_A:
        if a<=q['page']<=b: return k
def classify(q):
    k=allowed(q)
    T=[t for t in TOPICS if k is None or t[0][0]==k or (k=='R' and t[0][0] in 'R')]
    txt=(q['stem']+' '+' '.join(o['t'] for o in q['opts'])).lower()
    stem=q['stem'].lower()
    for tid,rx in T:
        if re.search(rx,stem): return tid
    for tid,rx in T:
        if re.search(rx,txt): return tid
    return None
if __name__=='__main__':
    d=json.load(open(sys.argv[1]))
    for q in d: q['topic']=classify(q)
    json.dump(d,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
    c=collections.Counter(q['topic'] for q in d); print(sorted(c.items(),key=lambda x:str(x[0])))
    for q in d:
        if q['topic'] is None: print('NONE',q['id'],q['stem'][:100])

OVERRIDES={'A0023':'C03','B0406':'C03','A0031':'C03','B0371':'P01','A0156':'P02','B0367':'P01'}

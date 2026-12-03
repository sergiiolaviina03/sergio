"""Anexo: cálculos y gráficos del caso ModaViva (último trimestre, 90 días).
Uso: python analisis_modaviva.py   -> imprime todos los cálculos y guarda grafico1_retencion.png y grafico2_embudo_rebote.png
Dependencias: matplotlib (pip install matplotlib)
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# ---------- DATOS DEL ENUNCIADO ----------
visitas, unicos, conversiones = 180_000, 135_000, 4_500
facturacion, rebote, paginas_visita = 540_000, 0.42, 3.6
inversion = 27_000                      # 100 % atribuida a SEM (supuesto del enunciado)
mix = {"Orgánico": .55, "SEM": .30, "Social": .10, "Directo": .05}
repiten, vmp_hist = 0.18, 120

def f(x, d=2): return f"{x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")

# ---------- HITO 2: KPIs globales ----------
tc = conversiones / visitas
tc_unicos = conversiones / unicos
vmp = facturacion / conversiones
cpa = inversion / conversiones
print("== GLOBAL ==")
print(f"Tasa de conversión (sobre visitas) = {conversiones}/{visitas} = {tc:.2%}")
print(f"Tasa de conversión (sobre únicos)  = {conversiones}/{unicos} = {tc_unicos:.2%}")
print(f"VMP real = {facturacion}/{conversiones} = {vmp:.2f} EUR (histórico {vmp_hist}; desviación {vmp/vmp_hist-1:+.1%})")
print(f"CPA global = {inversion}/{conversiones} = {cpa:.2f} EUR ; ROAS global = {facturacion/inversion:.1f}")

# ---------- Por canal: ESCENARIO A (conversión proporcional al tráfico) ----------
def por_canal(tasas, titulo):
    print(f"\n== {titulo} ==")
    filas, tot = [], 0
    for c, p in mix.items():
        v = visitas * p; n = v * tasas[c]; ing = n * vmp
        inv = inversion if c == "SEM" else 0
        cpa_c = inv / n if inv else 0
        roas = ing / inv if inv else float("nan")
        filas.append((c, v, tasas[c], n, ing, inv, cpa_c, roas)); tot += n
        print(f"{c:9s} visitas={v:9,.0f} tasa={tasas[c]:.2%} conv={n:7,.0f} ingresos={ing:9,.0f} inversion={inv:7,.0f} CPA={cpa_c:5.1f} ROAS={roas:4.1f}")
    print(f"Total conversiones = {tot:,.0f} (debe ser {conversiones})")
    return filas
A = por_canal({c: tc for c in mix}, "ESCENARIO A: conversión igual en todos los canales (2,5 %)")
# Escenario B (ilustrativo, NO son datos): directo 5 %, social 1 %, SEM 2 %, orgánico = resto para cuadrar 4.500
tasas_B = {"Directo": .05, "Social": .01, "SEM": .02}
resto = conversiones - sum(visitas * mix[c] * t for c, t in tasas_B.items())
tasas_B["Orgánico"] = resto / (visitas * mix["Orgánico"])
B = por_canal(tasas_B, "ESCENARIO B (ilustrativo): conversión distinta por canal")
print(f"CPA SEM umbral de equilibrio: margen bruto mínimo por pedido = CPA/VMP = {A[1][6]/vmp:.1%} (A) y {B[1][6]/vmp:.1%} (B)")

# ---------- HITO 3: comportamiento ----------
rep = round(conversiones * repiten); nuevos = conversiones - rep
print("\n== FIDELIDAD ==")
print(f"Clientes/pedidos repetidores = {conversiones} x {repiten:.0%} = {rep} ; nuevos = {nuevos}")
print(f"Ingresos de repetidores (1 compra a VMP) = {rep*vmp:,.0f} EUR = {rep*vmp/facturacion:.0%} de la facturación")
print(f"Visitas por visitante único (trimestre) = {visitas/unicos:.2f}; % visitas de retorno = {(visitas-unicos)/visitas:.1%}")
reb = visitas * rebote; activas = visitas - reb; pv_tot = visitas * paginas_visita
pv_act = (pv_tot - reb * 1) / activas
print("\n== REBOTE ==")
print(f"Visitas rebotadas = {reb:,.0f}; visitas con navegación = {activas:,.0f}")
print(f"Páginas totales = {pv_tot:,.0f}; págs. por visita no rebotada = ({pv_tot:,.0f} - {reb:,.0f}x1)/{activas:,.0f} = {pv_act:.2f}")
print(f"Conversión sobre visitas con navegación = {conversiones}/{activas:,.0f} = {conversiones/activas:.2%}")

# ---------- HITO 4: recomendaciones (supuestos explícitos) ----------
print("\n== RECOMENDACIONES ==")
cpa_sem_obj = 16; inv_sem_nueva = 1350 * cpa_sem_obj
print(f"R1 CPA SEM 20 -> {cpa_sem_obj}: inversión {inv_sem_nueva:,} EUR (ahorro {27000-inv_sem_nueva:,}); CPA global {inv_sem_nueva/conversiones:.2f}")
reb2 = .38; conv_activa = conversiones / activas
conv2 = visitas * (1 - reb2) * conv_activa
print(f"R2 rebote 42->38 %: conversiones {conv2:,.0f} (+{conv2-conversiones:,.0f}); ingresos +{(conv2-conversiones)*vmp:,.0f} EUR; tasa global {conv2/visitas:.2%}")
extra = round(nuevos * .05)
print(f"R3 5 % de primerizos recompra: +{extra} pedidos; +{extra*vmp:,.0f} EUR; coste supuesto 1.500 -> CPA {1500/extra:.1f}; % repetidores {(rep+extra)/(conversiones+extra):.1%}")
tot_conv = conversiones + (conv2 - conversiones) + extra
tot_ing = facturacion + (conv2 - conversiones) * vmp + extra * vmp
tot_inv = inv_sem_nueva + 1500 + 3000
print(f"Conjunto (sin solapamientos): pedidos {tot_conv:,.0f}; ingresos {tot_ing:,.0f}; inversión {tot_inv:,}; CPA {tot_inv/tot_conv:.2f}; tasa {tot_conv/visitas:.2%}")

# ---------- GRÁFICOS ----------
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
verde, gris, naranja = "#2f6b4d", "#b8c2bb", "#e07a3f"
fig, ax = plt.subplots(1, 2, figsize=(7.2, 3.2))
ax[0].bar(["Primera compra", "Recompra"], [nuevos, rep], color=[gris, verde])
for i, v in enumerate([nuevos, rep]): ax[0].text(i, v + 50, f"{v:,}".replace(",", "."), ha="center", fontweight="bold")
ax[0].set_title("Pedidos por tipo de cliente"); ax[0].set_ylim(0, 4400)
ax[1].bar(["Primera compra", "Recompra"], [nuevos*vmp/1000, rep*vmp/1000], color=[gris, verde])
for i, v in enumerate([nuevos*vmp/1000, rep*vmp/1000]): ax[1].text(i, v + 6, f"{v:,.1f} mil €".replace(".", ","), ha="center", fontweight="bold")
ax[1].set_title("Ingresos (a VMP de 120 €)"); ax[1].set_ylim(0, 520)
for a in ax: a.spines[["top", "right"]].set_visible(False)
fig.suptitle("Gráfico 1. Retención y recompra: 18 % de pedidos = 18 % de ingresos", fontsize=10, y=1.0)
fig.tight_layout(); fig.savefig("grafico1_retencion.png", dpi=200); plt.close(fig)

fig, ax = plt.subplots(figsize=(7.2, 3.2))
et = ["Visitas", "Visitas con navegación\n(sin rebote)", "Compras"]
val = [visitas, activas, conversiones]
notas = ["100 % · el 42 % rebota (75.600)", "58 % de las visitas · 5,5 págs/visita", "2,5 % de las visitas · 4,3 % de las no rebotadas"]
cols = [gris, verde, naranja]
ys = [2, 1, 0]
ax.barh(ys, val, color=cols, height=.55)
for y, v, t in zip(ys, val, notas):
    ax.text(v + 3000, y, f"{v:,.0f}".replace(",", ".") + "\n" + t, va="center", fontsize=8.5)
ax.set_yticks(ys); ax.set_yticklabels(et); ax.set_xlim(0, 400_000)
ax.set_xticks([0, 100_000, 200_000]); ax.set_xticklabels(["0", "100.000", "200.000"])
ax.spines[["top", "right"]].set_visible(False)
ax.set_title("Gráfico 2. Embudo y calibración del rebote (42 % con 3,6 págs/visita)", fontsize=10)
fig.tight_layout(); fig.savefig("grafico2_embudo_rebote.png", dpi=200); plt.close(fig)

# ---------- GRÁFICOS EXTRA PARA EL INFORME VISUAL ----------
fig, ax = plt.subplots(1, 2, figsize=(7.2, 2.9))
canales = list(mix); xA = [r[3] for r in A]; xB = [r[3] for r in B]
import numpy as np
x = np.arange(4); w = .38
ax[0].bar(x - w/2, xA, w, color=gris, label="Supuesto A (2,5 % en todos)")
ax[0].bar(x + w/2, xB, w, color=verde, label="Escenario B (ilustrativo)")
ax[0].set_xticks(x); ax[0].set_xticklabels(canales, fontsize=8.5); ax[0].set_title("Conversiones por canal", fontsize=10)
ax[0].legend(fontsize=7.5, frameon=False); ax[0].spines[["top", "right"]].set_visible(False)
ax[1].bar(["CPA global", "CPA SEM (A)", "CPA SEM (B)"], [cpa, A[1][6], B[1][6]], color=[verde, naranja, naranja])
for i, v in enumerate([cpa, A[1][6], B[1][6]]): ax[1].text(i, v + .6, f"{v:.0f} €", ha="center", fontweight="bold")
ax[1].set_title("El CPA global (6 €) oculta el SEM", fontsize=10); ax[1].set_ylim(0, 30); ax[1].spines[["top", "right"]].set_visible(False)
ax[1].tick_params(axis="x", labelsize=8.5)
fig.tight_layout(); fig.savefig("grafico3_canales.png", dpi=200); plt.close(fig)

fig, ax = plt.subplots(figsize=(7.2, 2.9))
pasos = ["Hoy", "+ SEM más\neficiente", "+ Menos\nrebote", "+ Recompra\nemail", "Próximo\ntrimestre"]
inc = [0, 0, (conv2 - conversiones) * vmp / 1000, extra * vmp / 1000]
base = facturacion / 1000
vals = [base, 0, inc[2], inc[3]]
ax.bar(0, base, color=gris); ax.text(0, base + 4, "540 mil €", ha="center", fontweight="bold")
ax.bar(1, 5.4, bottom=0, color=verde, alpha=0); ax.text(1, base + 4, "ahorra 5,4 mil €\nde inversión", ha="center", fontsize=8.5, color=verde)
ax.bar(1, 0.001)
ax.bar(2, inc[2], bottom=base, color=verde); ax.text(2, base + inc[2] + 4, f"+{inc[2]:.1f} mil €", ha="center", fontweight="bold")
ax.bar(3, inc[3], bottom=base + inc[2], color=verde); ax.text(3, base + inc[2] + inc[3] + 4, f"+{inc[3]:.1f} mil €", ha="center", fontweight="bold")
ax.bar(4, base + inc[2] + inc[3], color=naranja); ax.text(4, base + inc[2] + inc[3] + 4, f"{base+inc[2]+inc[3]:.0f} mil €", ha="center", fontweight="bold")
ax.set_xticks(range(5)); ax.set_xticklabels(pasos, fontsize=8.5); ax.set_ylim(480, 640)
ax.set_title("Impacto estimado en ingresos (sin solapamientos; eje desde 480 mil €)", fontsize=10)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig("grafico4_impacto.png", dpi=200); plt.close(fig)

print("\nGráficos guardados: grafico1_retencion.png, grafico2_embudo_rebote.png, grafico3_canales.png, grafico4_impacto.png")

"""Análisis factorial 2x2 (altura x posición) de los resultados del FEM.

Lee fem/datos/resultados_fem.csv y calcula, para el caso B con tolerancia de 10 %:
efectos principales e interacción, razones multiplicativas, efecto de la altura
(sección 6 del informe) y el factor de seguridad entre capas si la torre se imprime de pie.

Uso:  python scripts/analisis_factorial.py
"""
import csv
from pathlib import Path

SIGMA_Y = 46.2   # MPa, PETG en el plano de impresión
SIGMA_Z = 19.0   # MPa, PETG entre capas
CLINICO = 1.96 / 10.0  # caso A = 0,196 x caso B (análisis lineal)

ruta = Path(__file__).resolve().parents[1] / "fem" / "datos" / "resultados_fem.csv"
filas = list(csv.DictReader(open(ruta, encoding="utf-8")))

def valor(modelo, caso, tol, campo):
    for f in filas:
        if f["modelo"] == modelo and f["caso"] == caso and f["tolerancia_pct"] == str(tol):
            return float(f[campo])
    raise KeyError((modelo, caso, tol))

s = {m: valor(m, "B", 10, "sigma_max_MPa") for m in ["T1_P1", "T1_P5", "T4_P1", "T4_P5"]}
d = {m: valor(m, "B", 10, "delta_max_mm") for m in s}

print("Tabla 2x2, caso B (MPa)")
print(f"            Agujero 1  Agujero 5")
print(f"Torre baja  {s['T1_P1']:9.2f}  {s['T1_P5']:9.2f}")
print(f"Torre alta  {s['T4_P1']:9.2f}  {s['T4_P5']:9.2f}\n")

Eh = ((s["T4_P1"] - s["T1_P1"]) + (s["T4_P5"] - s["T1_P5"])) / 2
Ep = ((s["T1_P5"] - s["T1_P1"]) + (s["T4_P5"] - s["T4_P1"])) / 2
Ehp = ((s["T4_P5"] - s["T1_P5"]) - (s["T4_P1"] - s["T1_P1"])) / 2
print(f"Efecto altura   E_h  = {Eh:.1f} MPa")
print(f"Efecto posición E_p  = {Ep:.1f} MPa")
print(f"Interacción     E_hp = {Ehp:.1f} MPa\n")

rh = (s["T4_P1"] / s["T1_P1"] + s["T4_P5"] / s["T1_P5"]) / 2
rp = (s["T1_P5"] / s["T1_P1"] + s["T4_P5"] / s["T4_P1"]) / 2
print(f"Razón altura ×{rh:.2f}, posición ×{rp:.2f}, producto ×{rh*rp:.2f}, "
      f"real ×{s['T4_P5']/s['T1_P1']:.2f}\n")

print("Modificación de la altura (torre alta / baja), caso B")
for a in ("1", "5"):
    b, t = f"T1_P{a}", f"T4_P{a}"
    fs_b, fs_t = SIGMA_Y / s[b], SIGMA_Y / s[t]
    print(f"  Agujero {a}: sigma ×{s[t]/s[b]:.1f}, delta ×{d[t]/d[b]:.1f}, "
          f"FS {fs_b:.2f} -> {fs_t:.2f} ({(fs_t-fs_b)/fs_b*100:+.0f} %)")
print(f"  Referencias: h ×{61.5/18.1:.2f}, h² ×{(61.5/18.1)**2:.1f}, h³ ×{(61.5/18.1)**3:.0f}\n")

print("Torre impresa de pie: FS entre capas = 19 / sigma")
for m in s:
    print(f"  {m}: caso B {SIGMA_Z/s[m]:5.2f}   caso A {SIGMA_Z/(s[m]*CLINICO):5.1f}")

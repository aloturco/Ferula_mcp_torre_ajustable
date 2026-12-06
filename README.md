# Férula estática progresiva de flexión MCP con torre ajustable

Trabajo final de **Biomecánica Computacional** — Programa de Bioingeniería, Facultad de Ingeniería,
Universidad de Antioquia (semestre 2026-2).

**Autores:** Alejandro Loturco Acevedo · Ruben Dario Caro Lopez
**Profesora:** Juliana Uribe Pérez

Férula para recuperar la flexión de la articulación metacarpofalángica (MCP) del dedo anular izquierdo.
Una cuerda tira de la falange proximal desde la punta de una torre; la torre se puede cambiar de
**altura** (4 torres) y de **posición lateral** (5 agujeros en una base deslizante) sin reimprimir la férula,
para mantener la tracción a 90° a medida que el dedo gana flexión.

El mecanismo de torre ajustable se inspira en una publicación de Zachary Schluger (Splintech) en LinkedIn.

![Férula sobre la mano izquierda, con la torre, la base deslizante y el anillo en el dedo anular](informe/figuras/render_ferula_mano.png)

## Contenido del repositorio

```
├── cad/                 Modelos de Fusion 360 (.f3d) y STEP
├── informe/             Informe final en LaTeX (.tex + .pdf) y sus figuras
├── fem/                 Guía del FEM en Fusion 360 y datos de las simulaciones (CSV)
├── impresion/           Plan de impresión 3D (Cura, PETG, Ender-3 V3 SE)
├── presentacion/        Presentación final (.pptx)
├── figuras_fuente/      Código TikZ de los esquemas (DCL, cinemática, geometría, canal, cargas)
└── scripts/             Análisis factorial de los resultados del FEM (Python)
```

| Archivo | Contenido |
|---|---|
| `cad/ferula_ensamble_mecanismo.f3d` / `.step` | Ensamblaje con valvas, base, pasador, las 4 torres y el anillo |
| `cad/ferula_concha.f3d` / `.step` | Concha de la férula (versión previa al mecanismo) |
| `informe/informe_ferula.pdf` | Informe completo (24 páginas): los 7 puntos del trabajo |
| `fem/guia_fem.pdf` | Guía paso a paso para montar el FEM en Fusion 360 |
| `fem/datos/resultados_fem.csv` | Resultados de los 16 estudios (σ, δ, FS, convergencia) |
| `fem/datos/fuerzas_fem.csv` | Componentes de la fuerza aplicada en la punta de la torre |
| `scripts/analisis_factorial.py` | Recalcula efectos, razones y FS entre capas desde el CSV |

## Resumen técnico

- **Requerimientos clínicos:** tensión ≤ 1,96 N (200 g), presión ≤ 50 g/cm², tracción a 90° ± 10°, FS ≥ 3.
- **Torres:** h = 18,1 · 21,5 · 31,5 · 61,5 mm; cubren de 50,5° a 92° de flexión de la MCP.
- **Mecanismo:** con la cuerda tensa la movilidad es M = 0 (Grübler–Kutzbach); ajuste discreto de 4 × 5 = 20 configuraciones.
- **FEM (Fusion 360, tensión estática):** PETG (E = 1,94 GPa, ν = 0,38, σy = 46,2 MPa), contactos unidos,
  restricción fija en la cara interna de la valva, malla parabólica con refinado adaptable.
  Diseño factorial 2 × 2 (torre baja/alta × agujero 1/5) con tres casos de carga:
  A clínico (1,96 N), B sobrecarga con la cuerda por el canal (10 N) y C cuerda amarrada (10 N).

| Modelo (caso B, 10 N) | σ máx. (MPa) | δ máx. (mm) | FS |
|---|---|---|---|
| T1_P1 · torre baja, alineada | 3,08 | 0,018 | 15,0 |
| T1_P5 · torre baja, desplazada | 7,79 | 0,065 | 5,9 |
| T4_P1 · torre alta, alineada | 10,46 | 0,244 | 4,4 |
| T4_P5 · torre alta, desplazada | 28,13 | 0,602 | 1,6 |

- **Modificación geométrica (altura de la torre):** al pasar de 18,1 a 61,5 mm (×3,4), el esfuerzo crece ×3,4
  (σ ∝ h, como predice la viga en voladizo) y el FS cae cerca de 70 %. Con la carga clínica todas las
  configuraciones tienen FS > 8.
- **Impresión:** PETG en Ender-3 V3 SE, 11 h 53 min y 147 g. Las torres altas deben imprimirse acostadas.

## Cómo compilar el informe

```bash
cd informe
pdflatex informe_ferula.tex
pdflatex informe_ferula.tex   # segunda pasada para índice y referencias
```

Las figuras TikZ de `figuras_fuente/` se compilan cada una por separado con `pdflatex`.

## Cómo correr el análisis

```bash
python scripts/analisis_factorial.py
```

## Limitaciones

Contactos unidos (singularidad en la esquina del pasador en el caso C), material isótropo y lineal,
restricción ideal en la valva. Trabajo futuro: contactos con separación, material anisótropo con fluencia
y fatiga, y validación experimental con el prototipo.

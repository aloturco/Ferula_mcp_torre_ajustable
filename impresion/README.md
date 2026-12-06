# Planeación de impresión 3D

Impresora: Creality Ender-3 V3 SE (perfil `CE3V3SE` en Ultimaker Cura), boquilla de 0,4 mm, extrusor directo.
Material: PETG para todas las piezas, incluido el pasador.

Las capturas de Cura están en `informe/figuras/cura_valvas.png` y `informe/figuras/cura_piezas.png`.

## Placas preparadas en Cura

| Placa | Piezas y orientación | Parámetros | Tiempo | Material |
|---|---|---|---|---|
| 1. Valvas | Valva volar y dorsal de pie, eje del antebrazo vertical (163,5 × 169,4 × 147 mm) | Capa 0,2 mm; relleno 20 %; soportes tipo árbol; adherencia | 10 h 39 min | 138 g · 45,2 m |
| 2. Mecanismo | Base sobre su cara inferior; torre baja de pie; pasador de pie (50,1 × 75,8 × 30 mm) | Capa 0,2 mm; relleno 30 %; soportes; borde | 1 h 14 min | 9 g · 3,06 m |
| **Total** | | | **11 h 53 min** | **147 g** |

## Parámetros recomendados para PETG (no visibles en las capturas)

| Parámetro | Valor |
|---|---|
| Temperatura de boquilla | 235–245 °C (máximo de la impresora: 260 °C) |
| Temperatura de cama | 70–80 °C |
| Ventilador | 0 % en la primera capa; 30–50 % después |
| Velocidad | 60–80 mm/s; pared exterior 40 mm/s |
| Retracción | 0,8–1,0 mm a 40 mm/s (extrusor directo) |
| Expansión horizontal de orificios | +0,1 mm |
| Filamento | Secar a 65 °C durante 4–6 h |

## Orientación de las torres

Con la torre de pie, la flexión tracciona entre capas (PETG: 19 MPa en lugar de 46,2 MPa).
Con la carga clínica (1,96 N) todas las configuraciones cumplen FS ≥ 3,4, pero con 10 N la torre alta
desplazada da FS = 0,68. Las torres de 31,5 y 61,5 mm deben imprimirse **acostadas**, con el agujero
del pasador vertical.

## Tolerancias

- Pasador Ø4,0 en agujeros Ø4,15 (holgura 0,075 mm por lado): repasar con broca de 4,2 mm.
- Canal del cable Ø2,5: repasar con broca de 2,5 mm y redondear las bocas.
- La placa 2 sirve como pieza de prueba antes de imprimir las demás torres.

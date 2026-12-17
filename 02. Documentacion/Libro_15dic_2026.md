# Libro del presupuesto IP · versión 15-12-2026 v1

Archivo: `03. Fuentes/BBDD_Dir-Consejo_2027_Presupuesto_IP_15.12.2026_v1_.xlsx`. Reemplaza a la v.5 sin tocar la consulta: su nombre contiene «Presupuesto_IP», trae la hoja «BBDD VF» con las mismas columnas (más «ESTADO NUEVO», que el BI no usa) y es el más reciente de la carpeta.

## Comparación con la v.5 (hoja BBDD VF, columna MONTO + IPC, MM$)

| Escenario | Ingresos v.5 | Ingresos nueva | Egresos v.5 | Egresos nueva | Ingresos − egresos v.5 | nueva |
|---|---|---|---|---|---|---|
| Ejecución 2025 | sin cambios | | | | | |
| Presupuesto 2026 | sin cambios | | | | | |
| Estimación cierre 2026 | 308.613,3 | 308.613,3 | 263.470,4 | 263.510,2 | 45.142,9 | 45.103,1 |
| Presupuesto 2027 | 318.516,0 | 317.742,7 | 276.813,7 | 279.075,5 | 41.702,3 | 38.667,2 |

Antes de las provisiones centrales (Beca Materiales y Plan Estratégico), que siguen fuera del libro.

- **2027, −3.035,1 MM$ en el resultado:**
  - Costo Planta +1.769,1.
  - Costo Docente +840,2.
  - Ingresos −773,3, casi todo en «04 - Descuentos» (−700, hoja nueva «700 M extra a desc»).
  - Gastos Generales −347,4.
  - Por cuenta: Sueldos +2.216,1, Servicio de Personal Externo +851,4, Servicio de Seguridad −821,3, Arriendos Inmuebles Fundación −680,7, Uniformes −450,2.
  - Por macro unidad: Sedes +1.023,2, Capellanía General −777,1, VRA +468,7, DGOEE −340,8, DGT +323,9.
- **Estimación cierre 2026:** +39,8 MM$ de gasto en Contraloría (3 filas nuevas).
- **Rectoría:** las 8 celdas #REF! de la v.5 ya vienen con valor. La corrección `CorreccionesTD` de la consulta deja de actuar sola; Rectoría 2027 queda en 433,1 MM$ (con la corrección eran 413,5).
- Siguen pendientes en el origen: NUEVA UNIDAD vacía en 4.950 filas de 2027 y Macro Unidad vacía en 121 filas de la Estimación cierre 2026.

## Efecto en el BI

- Ejecución 2025 y Presupuesto 2026 no cambian.
- Estimación cierre 2026 y Presupuesto 2027 ya no cuadran con la presentación «Primera discusión» (v.5), que es contra la que compara la página de conciliación, hasta que llegue la presentación nueva.
- Las provisiones centrales (Beca Materiales 4.500 y Plan Estratégico 6.000 en 2027) siguen a mano en la consulta.

## Provisiones centrales (17-12-2026)

- Beca Materiales 2027 pasa de 4.500 a **3.800 MM$** (consulta Presupuesto_OPEX, tabla ProvisionesCentrales). Plan Estratégico 2027 sigue en 6.000.
- Con el libro nuevo, el Resultado Operacional 2027 del IP queda en unos 28.867 MM$ (38.667,2 − 3.800 − 6.000); la lámina 6 anterior decía 31.202.
- Pendiente: cargar en Directorio_Agrupacion la lámina 6 de la presentación nueva (hoy compara contra la «Primera discusión»).
- Respaldo previo: _respaldo_antes_libro_15dic/Presupuesto_OPEX.tmdl
- Factor IPC: el libro nuevo trae el factor como fracción (0,05) en 5.516 filas de 2027 y como porcentaje (4,3) en 25; la consulta lo normaliza. La guardia del IPC ahora solo detiene la carga con más de 10 filas descuadradas: las 3 del libro (VREG_PS 06 - Arriendos +224.100 $, VREG_PS 11 - Otros Gastos Generales −24.000 $, DIST_PAST 06 - Arriendos +12 $) quedan en la página de control. El BI usa MONTO + IPC.

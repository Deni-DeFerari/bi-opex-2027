# BI OPEX 2027 · Presupuesto operacional Duoc UC

Informe Power BI, en formato proyecto `.pbip` (informe PBIR y modelo TMDL), con el **Presupuesto Operacional (OPEX) 2027** del Instituto Profesional (IP), más Liceo Politécnico Andes, Fundación Duoc UC y P&S. Lo prepara la Subdirección de Presupuesto para el directorio. Debe cuadrar con lo presentado al directorio y seguir la lógica de las presentaciones, de lo más macro a lo más micro.

- **Versión vigente:** v5. El detalle está en [`02. Documentacion/Entrega_v5.md`](02.%20Documentacion/Entrega_v5.md).
- **Fuente de verdad:** las carpetas `BI OPEX 2027.Report` y `BI OPEX 2027.SemanticModel`. Lo demás es apoyo: copias de lectura del modelo, scripts y respaldos.
- Este repositorio es un espejo de la carpeta `Escritorio/Apoyo compras/01. BI OPEX CAPEX/BI OPEX` del OneDrive.

---

## Contenido del repositorio

```
BI OPEX 2027.pbip                  proyecto Power BI (abrir este archivo)
BI OPEX 2027.Report/               informe PBIR: páginas, visuales, fondos y tema Duoc UC
BI OPEX 2027.SemanticModel/        modelo TMDL: tablas, consultas M, medidas DAX, relaciones
01. Modelo/                        copias de lectura: consultas M (.pq) y DAX (.dax)
02. Documentacion/                 Entrega_v5.md: páginas, cuadratura, criterios y pendientes
03. Fuentes/                       libro BBDD Directorio 2027 y presentaciones al directorio (IP, Fundación y Liceo)
04. Formato/                       gen_fondos_opex.py (fondos), gen_copias_modelo.py (regenera 01. Modelo) y scripts de cascadas
_respaldo_antes_*/                 copias del informe o modelo antes de cada cambio grande
```

La subcarpeta `modelo 1` (primera versión) no se incluye: está solo en la nube de OneDrive y no se pudo leer desde el equipo.

## Páginas

| # | Página | Contenido |
|---|---|---|
| 1 | Ingresos y egresos | Primera vista: cascadas de ingresos y egresos con el formato de la presentación. Selectores de base (Cierre o Ppto 2026) y de apertura (cuenta, unidad, variables, arancel teórico) |
| 2 | Resultado consolidado | Instituto Profesional, Liceo, Fundación y P&S por separado (láminas 5 y 6 · Liceo 3 · Fundación 12 · P&S 14) |
| 3 | Resultado IP por unidad y cuenta | Vicerrectoría, unidad, grupo de cuenta y cuenta (láminas 6 a 18) |
| 4 | Margen por unidad y sede | Vicerrectorías, direcciones y escuelas, y sedes, con la lámina de la selección (láminas 20 a 40 y 42 a 60) |
| 5 | Variación por unidad | Dos gráficos de cascada con la variación por unidad |
| 6 | Liceo, Fundación y P&S | Detalle por cuenta |
| 7 | Detalle de partidas | Drill-through a nivel de línea |
| 8 | Conciliación y control | Cuadratura con la lámina 6 y control de calidad |
| 9 | Guía de presentación | Página oculta para quien presenta: mensajes clave, recorrido, metodología, preguntas y control. Los montos se recalculan al actualizar |

## Modelo y fuentes

| Tabla | Origen |
|---|---|
| `Presupuesto_OPEX` | Libro «… Presupuesto_IP …» con la fecha más reciente en el nombre, de la carpeta de fuentes en el OneDrive (`SharePoint.Contents`, sitio personal), más las cifras de Liceo, Fundación y P&S de su presentación |
| `Maestro_CeCo` | Maestro de centros de costo en el sitio SharePoint `vreg-daff` (otra credencial la primera vez) |
| `Lineas_Resultado`, `Directorio_Agrupacion`, `Mapa_Cuenta_Directorio` | Estructura de las láminas del directorio |
| `Control_Calidad_OPEX`, `Diferencias_Directorio` | Cuadratura y diferencias con lo presentado |
| `Dim_Escenario`, `Comparacion_A/B`, `Eje_Comparacion`, `Cascada_Pasos`, `Abrir_*`, `Tipo_Valor` | Tablas auxiliares de escenarios, comparaciones, cascadas y aperturas |
| `Cascada_Eje`, `Base_Comparacion`, `Abrir_Ingresos`, `Abrir_Egresos` | Barras y selectores de la página Ingresos y egresos. `Cascada_Eje` guarda a mano las cifras de «Ingresos 2026 a 2027» (variables y arancel teórico), que no están en el libro |
| `Guia_Presentacion` | Textos de la página oculta Guía de presentación (se editan en la tabla) |
| `_Medidas` | Medidas DAX |

Los criterios de negocio (Rectoría con #REF!, provisiones centrales, láminas de sede sin RFID, filas sin lámina, etc.) y las diferencias aceptadas con lo presentado están en `Entrega_v5.md`.

## Cómo abrirlo

1. Abrir `BI OPEX 2027.pbip` en Power BI Desktop y pulsar **Actualizar**. La primera vez pide credenciales del OneDrive (libro del presupuesto) y del sitio `vreg-daff` (maestro de CeCo), con la cuenta Duoc.
2. Para una versión nueva del libro, dejarla en la carpeta de fuentes **con la fecha en el nombre** (`dd.mm.aaaa`): el BI toma la de fecha más reciente. El libro cargado aparece en el título de la página Conciliación y control, y el chequeo 51 avisa si otro libro se modificó después.

## Forma de trabajo

1. Antes de un cambio grande, respaldar el informe o el modelo en una carpeta `_respaldo_antes_<cambio>`.
2. Hacer los cambios en `BI OPEX 2027.Report` / `BI OPEX 2027.SemanticModel` (o desde Power BI Desktop y guardar).
3. Cerrar Power BI **sin guardar** antes de aplicar cambios hechos fuera de Power BI a los archivos, y volver a abrir.
4. Ejecutar `python "04. Formato/gen_copias_modelo.py"` para poner al día `01. Modelo`, y anotar la versión y los criterios en `02. Documentacion`.
5. Subir a este repositorio el espejo de la carpeta.

## Pendientes en el origen

1. ~~Reparar las 8 celdas #REF! de Rectoría en el libro.~~ Reparadas en el libro del 15-12-2026.
2. Incorporar al libro la base de Liceo, Fundación y P&S.
3. Confirmar si Beca Materiales y Plan Estratégico entran al libro.
4. Confirmar con Presupuestos por qué la lámina 21 (VREG) no incluye los ingresos ni el arriendo Fundación de 2026.
5. Completar NUEVA UNIDAD y Macro Unidad en Estimación cierre 2026.

## Proyectos relacionados

- [`Deni-DeFerari/bi-capex-2027`](https://github.com/Deni-DeFerari/bi-capex-2027): BI CAPEX 2027, construido a partir de este BI y con su mismo diseño y tema.

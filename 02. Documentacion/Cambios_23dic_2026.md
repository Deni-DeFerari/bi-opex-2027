# Cambios del 23-12-2026

Ningún monto existente del BI cambia con estos ajustes.

| Tema | Cambio |
|---|---|
| Margen por unidad y sede | La tabla de la derecha solo contiene egresos: su título pasa a «Egresos IP por agrupación» |
| Conciliación y control | Rectoría solo aparece si el libro trae celdas #REF!. Beca Materiales y Plan Estratégico muestran la lámina, el BI y la diferencia. Las láminas 12 y 21 distinguen «error de la lámina» de «libro posterior a la lámina» |
| Elección del libro | Manda la fecha escrita en el nombre (dd.mm.aaaa), no la fecha de modificación. Los libros sin fecha quedan después de los que la tienen |
| Libro cargado | Nombre del libro y fecha de actualización en el título de la conciliación. Chequeo 51 nuevo: avisa si otro libro de la carpeta se modificó después del cargado |
| Diagnóstico Python | Página oculta para los lectores |
| 01. Modelo | Regenerada desde el modelo con `04. Formato/gen_copias_modelo.py` |

## Pendiente

- Cargar en `Directorio_Agrupacion` la lámina 6 de la presentación nueva: hasta entonces la conciliación compara contra la «Primera discusión».
- Definir los nombres formales de tres áreas responsables que el libro trae con rótulos internos.

## Página nueva: Ingresos y egresos

Reúne en una sola vista las láminas de la presentación «Ingresos 2026 a 2027» y su equivalente de egresos.

| Lámina | Dónde queda |
|---|---|
| Ingresos por cuenta | Abrir ingresos por: Cuenta |
| Ingresos desde Forecast 2026 | Abrir ingresos por: Variables |
| Ingresos desde aranceles teóricos (dos láminas) | Abrir ingresos por: Arancel teórico, con subtotal «Aranceles 2027» |
| Egresos por agrupación y por cuenta | Abrir egresos por: Agrupación o Cuenta |
| Resultado y margen | Tarjetas inferiores |

Correcciones respecto de la presentación:

- Colores únicos: amarillo aumento, gris disminución, negro total. En la lámina desde Forecast 2026, los cuatro primeros pasos venían en negro.
- Orden de la apertura por variables: alumnos, reajuste IPC, brechas de IPC, precios y descuentos.
- Aranceles teóricos: los pasos sumaban 321.411 y el total decía 321.728. Se agrega «Intereses por mora» (+316), que viene en la segunda lámina.

Criterios: egresos en positivo; eje sin partir de cero; por unidad, 9 pasos propios y el resto en «Otras unidades». Las cifras de Variables y Arancel teórico se mantienen a mano en `Cascada_Eje` y no responden a los filtros. El subtítulo avisa si el libro cargado deja de cerrar en el mismo total.

import sys
p=sys.argv[1]; s=open(p,'rb').read().decode('utf-8'); nl='\r\n' if '\r\n' in s else '\n'; s=s.replace('\r\n','\n')
a='            factor  = fnNumero(Campo(f, "FACTOR IPC AJUSSTE")) ?? 0,\n'
b=('            // Libro 15-12-2026: el factor viene como fracción (0,05 = 5 %) en casi todo 2027 y\n'
   '            // como porcentaje (4,3) en unas pocas filas; la v.5 lo traía como porcentaje.\n'
   '            // Se normaliza a porcentaje: un valor entre −1 y 1 (distinto de 0) es fracción.\n'
   '            factor  = let f0 = fnNumero(Campo(f, "FACTOR IPC AJUSSTE")) ?? 0\n'
   '                      in if f0 <> 0 and Number.Abs(f0) < 1 then f0 * 100 else f0,\n')
assert s.count(a)==1; s=s.replace(a,b)
a2='    Final = if Descuadres > 0 then\n'
b2=('    // Hasta 10 filas sueltas se cargan igual y quedan a la vista en la página de\n'
    '    // control (Control_Calidad_OPEX). Más que eso indica que cambió la regla.\n'
    '    // Libro 15-12-2026: 3 filas (VREG_PS 06 - Arriendos y 11 - Otros Gastos Generales,\n'
    '    // DIST_PAST 06 - Arriendos con 12 pesos).\n'
    '    Final = if Descuadres > 10 then\n')
assert s.count(a2)==1; s=s.replace(a2,b2)
# las líneas nuevas van con la sangría de la partición (4 tabulaciones)
L=s.split('\n'); a=next(k for k,l in enumerate(L) if l.startswith('\tpartition Presupuesto_OPEX'))
for k in range(a+1,len(L)):
    if L[k].startswith('\tannotation'): break
    if L[k] and not L[k].startswith('\t'): L[k]='\t\t\t\t'+L[k]
s='\n'.join(L)
open(p,'wb').write(s.replace('\n',nl).encode('utf-8')); print('ok')

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generador del Excel de costos para Ke'Nachos - Tacos con Actitud.
Crea un libro con formulas vivas: cambia un precio en 'Insumos' y todo se recalcula.
"""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side, NamedStyle
from openpyxl.utils import get_column_letter

# ---------- Paleta de marca ----------
NEGRO   = "0D0D0D"
CREMA   = "F2E2C4"
DORADO  = "E8B53A"
DORADO2 = "F2A900"
ROJO    = "C8202E"
VERDE   = "4E9A2E"
GRIS_IN = "FFF6E6"  # celdas de entrada (editar)
BLANCO  = "FFFFFF"

MXN = u'"$"#,##0.00'
PCT = '0.0%'

# ---------- Estilos reutilizables ----------
def fill(color):
    return PatternFill("solid", fgColor=color)

thin = Side(style="thin", color="BFBFBF")
border_all = Border(left=thin, right=thin, top=thin, bottom=thin)

title_font  = Font(name="Arial Black", size=16, color=DORADO2, bold=True)
sub_font    = Font(name="Arial", size=10, color="FFFFFF", italic=True)
header_font = Font(name="Arial", size=10, color=NEGRO, bold=True)
cell_font   = Font(name="Arial", size=10, color="000000")
input_font  = Font(name="Arial", size=10, color="7A3E00", bold=True)
note_font   = Font(name="Arial", size=9, color="555555", italic=True)

center = Alignment(horizontal="center", vertical="center", wrap_text=True)
left   = Alignment(horizontal="left", vertical="center", wrap_text=True)
right  = Alignment(horizontal="right", vertical="center")

def style_header_row(ws, row, first_col, last_col, fillcolor=DORADO):
    for c in range(first_col, last_col + 1):
        cell = ws.cell(row=row, column=c)
        cell.fill = fill(fillcolor)
        cell.font = header_font
        cell.alignment = center
        cell.border = border_all

def banner(ws, text, subtitle, last_col):
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=last_col)
    c = ws.cell(row=1, column=1, value=text)
    c.fill = fill(NEGRO); c.font = title_font
    c.alignment = Alignment(horizontal="left", vertical="center")
    ws.row_dimensions[1].height = 34
    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=last_col)
    c2 = ws.cell(row=2, column=1, value=subtitle)
    c2.fill = fill(NEGRO); c2.font = sub_font
    c2.alignment = Alignment(horizontal="left", vertical="center")
    ws.row_dimensions[2].height = 18

wb = Workbook()

# =====================================================================
# HOJA 1: INICIO / INSTRUCCIONES
# =====================================================================
ws = wb.active
ws.title = "Inicio"
ws.sheet_view.showGridLines = False
banner(ws, "KE'NACHOS  —  TACOS CON ACTITUD", "Sistema de costos y precios  ·  Sabor que enamora · Birria que conquista", 6)
ws.column_dimensions['A'].width = 3
ws.column_dimensions['B'].width = 60
for col in "CDEF":
    ws.column_dimensions[col].width = 14

instrucciones = [
    ("", ""),
    ("COMO USAR ESTE ARCHIVO", "h"),
    ("1. Ve a la hoja 'Insumos' y captura TUS precios reales (columna amarilla).", "t"),
    ("2. En 'Sub-Recetas' verifica las mermas (% que se pierde al cocinar).", "t"),
    ("3. 'Costeo Platillos' calcula solo el costo y el precio sugerido de cada producto.", "t"),
    ("4. Ajusta el 'Precio final' (columna amarilla) al redondeo que quieras cobrar.", "t"),
    ("5. En 'Plan y Compra' pon cuantas ordenes esperas vender: te calcula los kilos a comprar y el costo.", "t"),
    ("6. Llena 'Gastos Fijos' con tu renta, sueldos, servicios, etc.", "t"),
    ("7. En 'Punto Equilibrio' y 'Proyeccion' ve cuanto necesitas vender para ganar.", "t"),
    ("", ""),
    ("REGLA DE ORO", "h"),
    ("El costo de insumos (food cost) de cada platillo debe estar entre 28% y 35% del precio.", "t"),
    ("Si tu food cost real (en rojo) supera 35%, sube el precio o ajusta la porcion.", "t"),
    ("", ""),
    ("CODIGO DE COLORES", "h"),
    ("Amarillo claro = celdas que TU editas.   Lo demas se calcula automaticamente.", "t"),
    ("", ""),
    ("Moneda: MXN (editable). Todos los numeros son de referencia: ajustalos a tu realidad.", "n"),
]
r = 4
for text, kind in instrucciones:
    cell = ws.cell(row=r, column=2, value=text)
    if kind == "h":
        cell.font = Font(name="Arial", size=11, bold=True, color=ROJO)
    elif kind == "n":
        cell.font = note_font
    else:
        cell.font = cell_font
    cell.alignment = left
    r += 1

# =====================================================================
# HOJA 2: INSUMOS
# =====================================================================
ws = wb.create_sheet("Insumos")
ws.sheet_view.showGridLines = False
banner(ws, "INSUMOS", "Captura tus precios reales en la columna amarilla. Todo lo demas se actualiza solo.", 3)
ws.column_dimensions['A'].width = 42
ws.column_dimensions['B'].width = 16
ws.column_dimensions['C'].width = 20

ws.cell(row=3, column=1, value="Insumo")
ws.cell(row=3, column=2, value="Unidad")
ws.cell(row=3, column=3, value="Precio unitario (MXN)")
style_header_row(ws, 3, 1, 3)

insumos = [
    ("Maciza de cerdo (carnitas)", "kg", 120),
    ("Arrachera de res", "kg", 220),
    ("Res para birria (chambarete/espaldilla)", "kg", 150),
    ("Pierna de cerdo (pastor)", "kg", 110),
    ("Queso para fundir (oaxaca/asadero)", "kg", 140),
    ("Tortilla de harina pequena (tacos)", "pieza", 1.5),
    ("Tortilla de trigo mediana (quesadillas)", "pieza", 2.5),
    ("Tortilla de trigo pequena (quesabirria)", "pieza", 1.5),
    ("Cebolla", "kg", 25),
    ("Cilantro", "manojo", 10),
    ("Limon", "kg", 30),
    ("Chiles y especias (adobo/salsa) por kg de mezcla", "kg", 150),
    ("Manteca / aceite", "kg", 60),
    ("Empaque orden tacos/quesabirria (caja+vaso+salsa)", "juego", 6),
    ("Empaque orden quesadilla", "juego", 5),
]
row = 4
for nombre, unidad, precio in insumos:
    ws.cell(row=row, column=1, value=nombre).font = cell_font
    ws.cell(row=row, column=1).alignment = left
    ws.cell(row=row, column=2, value=unidad).font = cell_font
    ws.cell(row=row, column=2).alignment = center
    pc = ws.cell(row=row, column=3, value=precio)
    pc.font = input_font; pc.fill = fill(GRIS_IN); pc.number_format = MXN
    pc.alignment = right; pc.border = border_all
    ws.cell(row=row, column=1).border = border_all
    ws.cell(row=row, column=2).border = border_all
    row += 1

# Mapa de filas de insumos (para referencias)
I = {  # nombre corto -> fila en hoja Insumos
    "carnitas_cruda": 4, "arrachera_cruda": 5, "birria_cruda": 6, "pastor_cruda": 7,
    "queso": 8, "tort_harina_peq": 9, "tort_trigo_med": 10, "tort_trigo_peq": 11,
    "cebolla": 12, "cilantro": 13, "limon": 14, "chiles": 15, "manteca": 16,
    "emp_taco": 17, "emp_ques": 18,
}

# =====================================================================
# HOJA 3: SUB-RECETAS (costo por kg de carne lista)
# =====================================================================
ws = wb.create_sheet("Sub-Recetas")
ws.sheet_view.showGridLines = False
banner(ws, "SUB-RECETAS (GUISOS BASE)", "Costo real por kilo de carne LISTA, ya considerando la merma por coccion.", 6)
widths = [22, 20, 12, 22, 20, 22]
for i, w in enumerate(widths, start=1):
    ws.column_dimensions[get_column_letter(i)].width = w

headers = ["Guiso", "Carne cruda $/kg", "Merma %", "Costo carne $/kg listo",
           "Sazon/condimento $/kg", "COSTO TOTAL $/kg listo"]
for i, h in enumerate(headers, start=1):
    ws.cell(row=3, column=i, value=h)
style_header_row(ws, 3, 1, 6)

# (nombre, fila insumo carne cruda, merma, sazon $/kg)
subrecetas = [
    ("Carnitas", I["carnitas_cruda"], 0.35, 18),
    ("Arrachera", I["arrachera_cruda"], 0.30, 12),
    ("Birria",   I["birria_cruda"],   0.36, 20),
    ("Pastor",   I["pastor_cruda"],   0.28, 22),
]
SR = {}  # nombre -> fila en Sub-Recetas
row = 4
for nombre, fila_insumo, merma, sazon in subrecetas:
    ws.cell(row=row, column=1, value=nombre).font = cell_font
    ws.cell(row=row, column=1).alignment = left
    b = ws.cell(row=row, column=2, value="=Insumos!C%d" % fila_insumo)
    b.number_format = MXN; b.font = cell_font; b.alignment = right
    c = ws.cell(row=row, column=3, value=merma)
    c.number_format = PCT; c.font = input_font; c.fill = fill(GRIS_IN); c.alignment = center
    d = ws.cell(row=row, column=4, value="=B%d/(1-C%d)" % (row, row))
    d.number_format = MXN; d.font = cell_font; d.alignment = right
    e = ws.cell(row=row, column=5, value=sazon)
    e.number_format = MXN; e.font = input_font; e.fill = fill(GRIS_IN); e.alignment = right
    f = ws.cell(row=row, column=6, value="=D%d+E%d" % (row, row))
    f.number_format = MXN; f.font = Font(name="Arial", size=10, bold=True); f.alignment = right
    for col in range(1, 7):
        ws.cell(row=row, column=col).border = border_all
    SR[nombre] = row
    row += 1

ws.cell(row=row+1, column=1,
        value="Nota: el consome de la birria es un subproducto del mismo guiso (sin costo extra de carne).").font = note_font

# =====================================================================
# HOJA 4: COSTEO DE PLATILLOS
# =====================================================================
ws = wb.create_sheet("Costeo Platillos")
ws.sheet_view.showGridLines = False
banner(ws, "COSTEO DE PLATILLOS", "Costo exacto por porcion y precio sugerido. Edita solo las celdas amarillas.", 17)

# Parametros (celdas de entrada)
ws.cell(row=3, column=1, value="Food cost objetivo (meta % de insumos sobre precio):").font = header_font
fc = ws.cell(row=3, column=3, value=0.32); fc.number_format = PCT
fc.font = input_font; fc.fill = fill(GRIS_IN); fc.alignment = center; fc.border = border_all
ws.cell(row=4, column=1, value="Costo guarnicion por orden (cebolla+cilantro+limon+salsa):").font = header_font
gn = ws.cell(row=4, column=3, value=4); gn.number_format = MXN
gn.font = input_font; gn.fill = fill(GRIS_IN); gn.alignment = right; gn.border = border_all
ws.cell(row=5, column=1, value="Costo consome por orden (birria/quesabirria):").font = header_font
cs = ws.cell(row=5, column=3, value=3); cs.number_format = MXN
cs.font = input_font; cs.fill = fill(GRIS_IN); cs.alignment = right; cs.border = border_all

PARAM_FC = "$C$3"
PARAM_GN = "$C$4"
PARAM_CS = "$C$5"

cols = ["Platillo", "Carne $/kg", "g carne", "$ Carne", "# Tortillas", "$/Tortilla",
        "$ Tortillas", "g Queso", "$ Queso", "Guarnicion", "Consome", "Empaque",
        "COSTO TOTAL", "Precio sugerido", "Precio final", "Food cost real", "Margen $"]
hrow = 7
for i, h in enumerate(cols, start=1):
    ws.cell(row=hrow, column=i, value=h)
style_header_row(ws, hrow, 1, len(cols))
# anchos
anchos = [22,12,8,11,10,10,11,8,10,11,10,10,13,14,13,13,11]
for i, w in enumerate(anchos, start=1):
    ws.column_dimensions[get_column_letter(i)].width = w

def carne_ref(nombre):
    return "='Sub-Recetas'!F%d" % SR[nombre]

# (Platillo, ref carne $/kg(formula o avg), g carne, #tort, fila insumo tortilla,
#  g queso, lleva_consome, fila insumo empaque)
platillos = [
    ("Tacos de Carnitas",   carne_ref("Carnitas"),  200, 4, I["tort_harina_peq"], 0,   False, I["emp_taco"]),
    ("Tacos de Arrachera",  carne_ref("Arrachera"), 200, 4, I["tort_harina_peq"], 0,   False, I["emp_taco"]),
    ("Tacos de Birria",     carne_ref("Birria"),    200, 4, I["tort_harina_peq"], 0,   True,  I["emp_taco"]),
    ("Tacos al Pastor",     carne_ref("Pastor"),    200, 4, I["tort_harina_peq"], 0,   False, I["emp_taco"]),
    ("Tacos Surtidos",
        "=AVERAGE('Sub-Recetas'!F%d:F%d)" % (SR["Carnitas"], SR["Pastor"]),
        200, 4, I["tort_harina_peq"], 0, True, I["emp_taco"]),
    ("Quesadilla de Carnitas",  carne_ref("Carnitas"),  140, 2, I["tort_trigo_med"], 100, False, I["emp_ques"]),
    ("Quesadilla de Arrachera", carne_ref("Arrachera"), 140, 2, I["tort_trigo_med"], 100, False, I["emp_ques"]),
    ("Quesadilla al Pastor",    carne_ref("Pastor"),    140, 2, I["tort_trigo_med"], 100, False, I["emp_ques"]),
    ("Quesabirria (4 pz)",      carne_ref("Birria"),    180, 4, I["tort_trigo_peq"], 140, True,  I["emp_taco"]),
]

r = hrow + 1
first_data = r
for (nombre, refcarne, gcarne, ntort, fila_tort, gqueso, consome, fila_emp) in platillos:
    ws.cell(row=r, column=1, value=nombre).font = cell_font
    ws.cell(row=r, column=1).alignment = left
    # B carne $/kg
    b = ws.cell(row=r, column=2, value=refcarne); b.number_format = MXN; b.alignment = right
    # C g carne
    cc = ws.cell(row=r, column=3, value=gcarne); cc.alignment = center
    # D $ carne = B*C/1000
    d = ws.cell(row=r, column=4, value="=B%d*C%d/1000" % (r, r)); d.number_format = MXN; d.alignment = right
    # E # tortillas
    e = ws.cell(row=r, column=5, value=ntort); e.alignment = center
    # F $/tortilla
    f = ws.cell(row=r, column=6, value="=Insumos!C%d" % fila_tort); f.number_format = MXN; f.alignment = right
    # G $ tortillas = E*F
    g = ws.cell(row=r, column=7, value="=E%d*F%d" % (r, r)); g.number_format = MXN; g.alignment = right
    # H g queso
    h = ws.cell(row=r, column=8, value=gqueso); h.alignment = center
    # I $ queso = H/1000*Insumos!C8
    iq = ws.cell(row=r, column=9, value="=H%d/1000*Insumos!C%d" % (r, I["queso"])); iq.number_format = MXN; iq.alignment = right
    # J guarnicion
    j = ws.cell(row=r, column=10, value="=%s" % PARAM_GN); j.number_format = MXN; j.alignment = right
    # K consome
    k = ws.cell(row=r, column=11, value=("=%s" % PARAM_CS) if consome else 0); k.number_format = MXN; k.alignment = right
    # L empaque
    l = ws.cell(row=r, column=12, value="=Insumos!C%d" % fila_emp); l.number_format = MXN; l.alignment = right
    # M COSTO TOTAL
    m = ws.cell(row=r, column=13, value="=D%d+G%d+I%d+J%d+K%d+L%d" % (r,r,r,r,r,r))
    m.number_format = MXN; m.font = Font(name="Arial", size=10, bold=True); m.alignment = right
    # N precio sugerido = M/FC, redondeado a 1
    n = ws.cell(row=r, column=14, value="=MROUND(M%d/%s,5)" % (r, PARAM_FC)); n.number_format = MXN; n.alignment = right
    # O precio final (editable, arranca = sugerido)
    o = ws.cell(row=r, column=15, value="=N%d" % r); o.number_format = MXN
    o.font = input_font; o.fill = fill(GRIS_IN); o.alignment = right
    # P food cost real = M/O
    p = ws.cell(row=r, column=16, value="=IF(O%d=0,0,M%d/O%d)" % (r, r, r)); p.number_format = PCT; p.alignment = center
    # Q margen $ = O - M
    q = ws.cell(row=r, column=17, value="=O%d-M%d" % (r, r)); q.number_format = MXN; q.alignment = right
    for col in range(1, 18):
        ws.cell(row=r, column=col).border = border_all
    r += 1
last_data = r - 1

# Formato condicional manual ya no: dejamos nota
ws.cell(row=r+1, column=1, value="Tip: si 'Food cost real' supera 35%, sube el precio final o revisa la porcion.").font = note_font
ws.cell(row=r+2, column=1, value="MROUND redondea el precio sugerido al multiplo de $5 mas cercano (ajustable).").font = note_font

# =====================================================================
# HOJA 5: PLAN Y COMPRA (auto-calcula kilos a comprar y costo)
# =====================================================================
ws = wb.create_sheet("Plan y Compra")
ws.sheet_view.showGridLines = False
banner(ws, "PLAN Y COMPRA", "Pon cuantas ordenes esperas vender (amarillo). El archivo calcula solo los kilos a comprar y el costo.", 10)

# Encabezados de la tabla de plan
hdr = ["Producto", "Ordenes\nesperadas", "g Carnitas/\norden", "g Arrachera/\norden",
       "g Birria/\norden", "g Pastor/\norden", "g Queso/\norden",
       "Tort. harina\npeq/orden", "Tort. trigo\nmed/orden", "Tort. trigo\npeq/orden"]
hrow = 4
for i, h in enumerate(hdr, start=1):
    ws.cell(row=hrow, column=i, value=h)
style_header_row(ws, hrow, 1, len(hdr))
anchos_pc = [24, 11, 11, 11, 11, 11, 11, 11, 11, 11]
for i, w in enumerate(anchos_pc, start=1):
    ws.column_dimensions[get_column_letter(i)].width = w
ws.row_dimensions[hrow].height = 42

# (Producto, ordenes_default, gCarn, gArr, gBir, gPas, gQueso, tHpeq, tTmed, tTpeq)
plan = [
    ("Tacos de Carnitas",      6, 200,   0,   0,   0,   0, 4, 0, 0),
    ("Tacos de Arrachera",     3,   0, 200,   0,   0,   0, 4, 0, 0),
    ("Tacos de Birria",        8,   0,   0, 200,   0,   0, 4, 0, 0),
    ("Tacos al Pastor",        5,   0,   0,   0, 200,   0, 4, 0, 0),
    ("Tacos Surtidos",         4,  50,  50,  50,  50,   0, 4, 0, 0),
    ("Quesadilla de Carnitas", 3, 140,   0,   0,   0, 100, 0, 2, 0),
    ("Quesadilla de Arrachera",3,   0, 140,   0,   0, 100, 0, 2, 0),
    ("Quesadilla al Pastor",   3,   0,   0,   0, 140, 100, 0, 2, 0),
    ("Quesabirria (4 pz)",     7,   0,   0, 180,   0, 140, 0, 0, 4),
]
r = hrow + 1
first = r
for fila in plan:
    nombre = fila[0]
    ws.cell(row=r, column=1, value=nombre).font = cell_font
    ws.cell(row=r, column=1).alignment = left
    b = ws.cell(row=r, column=2, value=fila[1])  # ordenes INPUT
    b.font = input_font; b.fill = fill(GRIS_IN); b.alignment = center
    for col in range(3, 11):
        c = ws.cell(row=r, column=col, value=fila[col-1])
        c.font = cell_font; c.alignment = center
    for col in range(1, 11):
        ws.cell(row=r, column=col).border = border_all
    r += 1
last = r - 1

# Fila de totales (gramos/piezas necesarios)
ws.cell(row=r, column=1, value="TOTALES NECESARIOS").font = Font(bold=True, color="FFFFFF")
ws.cell(row=r, column=1).fill = fill(NEGRO); ws.cell(row=r, column=1).alignment = right
tb = ws.cell(row=r, column=2, value="=SUM(B%d:B%d)" % (first, last))
tb.font = Font(bold=True, color="FFFFFF"); tb.fill = fill(NEGRO); tb.alignment = center
for col in range(3, 11):
    L = get_column_letter(col)
    cell = ws.cell(row=r, column=col,
                   value="=SUMPRODUCT($B$%d:$B$%d,%s%d:%s%d)" % (first, last, L, first, L, last))
    cell.font = Font(bold=True, color="FFFFFF"); cell.fill = fill(NEGRO); cell.alignment = center
    cell.number_format = "#,##0"
TROW = r  # fila de totales
# referencias a celdas de totales
T = {"carn": "C%d" % TROW, "arr": "D%d" % TROW, "bir": "E%d" % TROW, "pas": "F%d" % TROW,
     "queso": "G%d" % TROW, "thp": "H%d" % TROW, "ttm": "I%d" % TROW, "ttp": "J%d" % TROW,
     "ordenes": "B%d" % TROW}

# ---- Seccion: LISTA DE COMPRA CALCULADA ----
r += 2
ws.cell(row=r, column=1, value="LISTA DE COMPRA CALCULADA (segun el plan de arriba)").font = Font(bold=True, size=12, color=ROJO)
r += 1
ch = ["Insumo", "Necesario", "Comprar (sugerido)", "Costo (MXN)"]
for i, h in enumerate(ch, start=1):
    ws.cell(row=r, column=i, value=h)
style_header_row(ws, r, 1, 4)
crow = r + 1

# merma desde Sub-Recetas: Carnitas C4, Arrachera C5, Birria C6, Pastor C7
def add_compra(label, necesario_formula, necesario_fmt, comprar_formula, costo_formula):
    global crow
    ws.cell(row=crow, column=1, value=label).font = cell_font
    ws.cell(row=crow, column=1).alignment = left
    n = ws.cell(row=crow, column=2, value=necesario_formula); n.number_format = necesario_fmt; n.alignment = right
    c = ws.cell(row=crow, column=3, value=comprar_formula); c.number_format = necesario_fmt
    c.alignment = right; c.font = Font(bold=True)
    co = ws.cell(row=crow, column=4, value=costo_formula); co.number_format = MXN; co.alignment = right
    for col in range(1, 5):
        ws.cell(row=crow, column=col).border = border_all
    crow += 1

KG = '#,##0.00 "kg"'
PZ = '#,##0 "pz"'
# Carnes: necesario = carne LISTA (kg); comprar = cruda con merma, redondeada a 0.5 kg arriba
add_compra("Carne cerdo carnitas",
           "=%s/1000/(1-'Sub-Recetas'!C4)" % T["carn"], KG,
           "=CEILING(%s/1000/(1-'Sub-Recetas'!C4),0.5)" % T["carn"],
           "=CEILING(%s/1000/(1-'Sub-Recetas'!C4),0.5)*Insumos!C%d" % (T["carn"], I["carnitas_cruda"]))
add_compra("Arrachera de res",
           "=%s/1000/(1-'Sub-Recetas'!C5)" % T["arr"], KG,
           "=CEILING(%s/1000/(1-'Sub-Recetas'!C5),0.5)" % T["arr"],
           "=CEILING(%s/1000/(1-'Sub-Recetas'!C5),0.5)*Insumos!C%d" % (T["arr"], I["arrachera_cruda"]))
add_compra("Res para birria",
           "=%s/1000/(1-'Sub-Recetas'!C6)" % T["bir"], KG,
           "=CEILING(%s/1000/(1-'Sub-Recetas'!C6),0.5)" % T["bir"],
           "=CEILING(%s/1000/(1-'Sub-Recetas'!C6),0.5)*Insumos!C%d" % (T["bir"], I["birria_cruda"]))
add_compra("Pierna de cerdo (pastor)",
           "=%s/1000/(1-'Sub-Recetas'!C7)" % T["pas"], KG,
           "=CEILING(%s/1000/(1-'Sub-Recetas'!C7),0.5)" % T["pas"],
           "=CEILING(%s/1000/(1-'Sub-Recetas'!C7),0.5)*Insumos!C%d" % (T["pas"], I["pastor_cruda"]))
add_compra("Queso para fundir",
           "=%s/1000" % T["queso"], KG,
           "=CEILING(%s/1000,0.5)" % T["queso"],
           "=CEILING(%s/1000,0.5)*Insumos!C%d" % (T["queso"], I["queso"]))
add_compra("Tortilla harina pequena",
           "=%s" % T["thp"], PZ,
           "=CEILING(%s,10)" % T["thp"],
           "=CEILING(%s,10)*Insumos!C%d" % (T["thp"], I["tort_harina_peq"]))
add_compra("Tortilla trigo mediana",
           "=%s" % T["ttm"], PZ,
           "=CEILING(%s,10)" % T["ttm"],
           "=CEILING(%s,10)*Insumos!C%d" % (T["ttm"], I["tort_trigo_med"]))
add_compra("Tortilla trigo pequena",
           "=%s" % T["ttp"], PZ,
           "=CEILING(%s,10)" % T["ttp"],
           "=CEILING(%s,10)*Insumos!C%d" % (T["ttp"], I["tort_trigo_peq"]))
# Guarnicion (cebolla/cilantro/limon/salsa) estimada por orden
add_compra("Guarnicion + salsa (estimado)",
           "=%s" % T["ordenes"], PZ,
           "=%s" % T["ordenes"],
           "=%s*'Costeo Platillos'!$C$4" % T["ordenes"])
# Empaque: tacos/quesabirria (filas 5-9 y 13) vs quesadillas (10-12)
emp_taco_orders = "(SUM(B%d:B%d)+B%d)" % (first, first+4, last)  # tacos(5) + quesabirria
emp_ques_orders = "SUM(B%d:B%d)" % (first+5, first+7)
add_compra("Empaque (cajas/vasos/contenedores)",
           "=%s" % T["ordenes"], PZ,
           "=%s" % T["ordenes"],
           "=%s*Insumos!C%d+%s*Insumos!C%d" % (emp_taco_orders, I["emp_taco"], emp_ques_orders, I["emp_ques"]))

# Gran total de compra
ws.cell(row=crow, column=1, value="TOTAL COMPRA ESTIMADA").font = Font(bold=True, color="FFFFFF")
ws.cell(row=crow, column=1).fill = fill(ROJO); ws.cell(row=crow, column=1).alignment = right
ws.cell(row=crow, column=3, value="").fill = fill(ROJO)
gt = ws.cell(row=crow, column=4, value="=SUM(D%d:D%d)" % (r+1, crow-1))
gt.number_format = MXN; gt.font = Font(bold=True, color="FFFFFF"); gt.fill = fill(ROJO); gt.alignment = right
ws.cell(row=crow, column=2).fill = fill(ROJO)
for col in range(1, 5):
    ws.cell(row=crow, column=col).border = border_all
crow += 2
ws.cell(row=crow, column=1, value="Cambia las 'Ordenes esperadas' (amarillo) o los precios en 'Insumos' y todo se recalcula solo.").font = note_font
ws.cell(row=crow+1, column=1, value="'Comprar' redondea hacia arriba (carne a 0.5 kg, tortillas a 10 pz) para que alcance.").font = note_font

# =====================================================================
# HOJA 6: GASTOS FIJOS
# =====================================================================
ws = wb.create_sheet("Gastos Fijos")
ws.sheet_view.showGridLines = False
banner(ws, "GASTOS FIJOS MENSUALES", "Captura tus gastos reales (columna amarilla). Estos NO dependen de cuanto vendas.", 2)
ws.column_dimensions['A'].width = 42
ws.column_dimensions['B'].width = 20
ws.cell(row=3, column=1, value="Concepto"); ws.cell(row=3, column=2, value="Monto mensual (MXN)")
style_header_row(ws, 3, 1, 2)
gastos = [
    ("Renta del local / espacio", 12000),
    ("Sueldos (cocina + servicio)", 24000),
    ("Energia electrica", 2500),
    ("Gas", 2500),
    ("Agua", 800),
    ("Internet / telefono", 600),
    ("Marketing y redes", 2000),
    ("Mantenimiento y equipo", 1000),
    ("Permisos / contabilidad", 1500),
    ("Otros / imprevistos", 1500),
]
row = 4
for concepto, monto in gastos:
    ws.cell(row=row, column=1, value=concepto).font = cell_font
    ws.cell(row=row, column=1).alignment = left; ws.cell(row=row, column=1).border = border_all
    mc = ws.cell(row=row, column=2, value=monto); mc.number_format = MXN
    mc.font = input_font; mc.fill = fill(GRIS_IN); mc.alignment = right; mc.border = border_all
    row += 1
gf_first, gf_last = 4, row - 1
ws.cell(row=row, column=1, value="TOTAL GASTOS FIJOS").font = Font(bold=True, color="FFFFFF")
ws.cell(row=row, column=1).fill = fill(ROJO); ws.cell(row=row, column=1).alignment = right
tot = ws.cell(row=row, column=2, value="=SUM(B%d:B%d)" % (gf_first, gf_last))
tot.number_format = MXN; tot.font = Font(bold=True, color="FFFFFF"); tot.fill = fill(ROJO); tot.alignment = right
GF_TOTAL_ROW = row

# =====================================================================
# HOJA 6: PUNTO DE EQUILIBRIO
# =====================================================================
ws = wb.create_sheet("Punto Equilibrio")
ws.sheet_view.showGridLines = False
banner(ws, "PUNTO DE EQUILIBRIO", "Cuantas ordenes necesitas vender para no perder dinero.", 3)
ws.column_dimensions['A'].width = 48
ws.column_dimensions['B'].width = 20

rows_pe = [
    ("Ticket promedio por orden (precio venta)", 95, True, MXN),
    ("Costo de insumos promedio por orden", 33, True, MXN),
    ("Dias de operacion al mes", 26, True, "0"),
]
row = 4
for concepto, val, editable, fmt in rows_pe:
    ws.cell(row=row, column=1, value=concepto).font = cell_font
    ws.cell(row=row, column=1).alignment = left; ws.cell(row=row, column=1).border = border_all
    c = ws.cell(row=row, column=2, value=val); c.number_format = fmt
    c.font = input_font; c.fill = fill(GRIS_IN); c.alignment = right; c.border = border_all
    row += 1
# referencias
TICKET = "B4"; CVAR = "B5"; DIAS = "B6"
# margen contribucion
ws.cell(row=row, column=1, value="Margen de contribucion por orden (ticket - costo)").font = cell_font
ws.cell(row=row, column=1).alignment = left; ws.cell(row=row, column=1).border = border_all
mcg = ws.cell(row=row, column=2, value="=%s-%s" % (TICKET, CVAR)); mcg.number_format = MXN; mcg.alignment = right; mcg.border = border_all
MC = "B%d" % row
row += 1
ws.cell(row=row, column=1, value="Gastos fijos mensuales (de hoja Gastos Fijos)").font = cell_font
ws.cell(row=row, column=1).alignment = left; ws.cell(row=row, column=1).border = border_all
gfc = ws.cell(row=row, column=2, value="='Gastos Fijos'!B%d" % GF_TOTAL_ROW); gfc.number_format = MXN; gfc.alignment = right; gfc.border = border_all
GFc = "B%d" % row
row += 1
# resultados
ws.cell(row=row, column=1, value="PUNTO DE EQUILIBRIO (ordenes/mes)").font = Font(bold=True, color="FFFFFF")
ws.cell(row=row, column=1).fill = fill(VERDE); ws.cell(row=row, column=1).alignment = right
pe = ws.cell(row=row, column=2, value="=IF(%s<=0,0,ROUNDUP(%s/%s,0))" % (MC, GFc, MC))
pe.number_format = "0"; pe.font = Font(bold=True, color="FFFFFF"); pe.fill = fill(VERDE); pe.alignment = right
PEmes = "B%d" % row
row += 1
ws.cell(row=row, column=1, value="Equivalente por dia (ordenes/dia)").font = Font(bold=True)
ws.cell(row=row, column=1).alignment = right; ws.cell(row=row, column=1).border = border_all
ped = ws.cell(row=row, column=2, value="=IF(%s=0,0,ROUNDUP(%s/%s,0))" % (DIAS, PEmes, DIAS))
ped.number_format = "0"; ped.font = Font(bold=True); ped.alignment = right; ped.border = border_all
row += 2
ws.cell(row=row, column=1, value="Significa: a partir de esa cantidad de ordenes vendidas, empiezas a generar utilidad.").font = note_font

# =====================================================================
# HOJA 7: PROYECCION MENSUAL
# =====================================================================
ws = wb.create_sheet("Proyeccion")
ws.sheet_view.showGridLines = False
banner(ws, "PROYECCION MENSUAL", "Escenario de ventas, costos y utilidad. Edita las celdas amarillas.", 3)
ws.column_dimensions['A'].width = 48
ws.column_dimensions['B'].width = 20

inputs = [
    ("Ordenes vendidas por dia", 60, "0"),
    ("Dias de operacion al mes", 26, "0"),
    ("Ticket promedio por orden", 95, MXN),
    ("Food cost promedio (% insumos sobre venta)", 0.33, PCT),
    ("Comision apps de delivery (% sobre venta)", 0.10, PCT),
]
row = 4
for concepto, val, fmt in inputs:
    ws.cell(row=row, column=1, value=concepto).font = cell_font
    ws.cell(row=row, column=1).alignment = left; ws.cell(row=row, column=1).border = border_all
    c = ws.cell(row=row, column=2, value=val); c.number_format = fmt
    c.font = input_font; c.fill = fill(GRIS_IN); c.alignment = right; c.border = border_all
    row += 1
ORD="B4"; DIASp="B5"; TICKp="B6"; FCp="B7"; COMp="B8"

def res_row(ws, row, label, formula, fmt, strong=False, color=None):
    ws.cell(row=row, column=1, value=label)
    ws.cell(row=row, column=1).alignment = right
    ws.cell(row=row, column=1).border = border_all
    c = ws.cell(row=row, column=2, value=formula); c.number_format = fmt; c.alignment = right; c.border = border_all
    if strong:
        ws.cell(row=row, column=1).font = Font(bold=True, color="FFFFFF")
        ws.cell(row=row, column=1).fill = fill(color or NEGRO)
        c.font = Font(bold=True, color="FFFFFF"); c.fill = fill(color or NEGRO)
    else:
        ws.cell(row=row, column=1).font = cell_font
        c.font = cell_font
    return "B%d" % row

row += 1
VENTAS = res_row(ws, row, "Ventas mensuales (ingresos)", "=%s*%s*%s" % (ORD, DIASp, TICKp), MXN, True, DORADO); row+=1
CINS   = res_row(ws, row, "(-) Costo de insumos", "=-%s*%s" % (VENTAS, FCp), MXN); row+=1
CCOM   = res_row(ws, row, "(-) Comision apps delivery", "=-%s*%s" % (VENTAS, COMp), MXN); row+=1
CGF    = res_row(ws, row, "(-) Gastos fijos", "=-'Gastos Fijos'!B%d" % GF_TOTAL_ROW, MXN); row+=1
UTIL   = res_row(ws, row, "UTILIDAD MENSUAL ESTIMADA", "=%s+%s+%s+%s" % (VENTAS, CINS, CCOM, CGF), MXN, True, VERDE); row+=1
MARGEN = res_row(ws, row, "Margen de utilidad (%)", "=IF(%s=0,0,%s/%s)" % (VENTAS, UTIL, VENTAS), PCT, True, NEGRO); row+=2
ws.cell(row=row, column=1, value="Juega con 'ordenes por dia' y 'ticket promedio' para ver distintos escenarios.").font = note_font
ws.cell(row=row+1, column=1, value="Si la utilidad sale negativa: sube ventas/precio, baja food cost o reduce gastos fijos.").font = note_font

# Guardar
out = "/projects/sandbox/Ke-Nachos/excel/KeNachos_Costos.xlsx"
wb.save(out)
print("Excel generado:", out)
print("Hojas:", wb.sheetnames)

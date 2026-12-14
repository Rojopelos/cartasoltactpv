#!/usr/bin/env python3
"""Validar un XLSX de soltac sin modificarlo y sin dependencias externas."""
import argparse
import json
import math
import posixpath
import re
import xml.etree.ElementTree as ET
from collections import defaultdict
from zipfile import ZipFile

HEADERS = ['CODIGO','DESCRIPCION','DEPARTAMENTO','PVP1','IMPUESTO','PVP2','PVP3','PR. COMPRA','STOCK','STOCK MIN.','STOCK MAX.','FORMATO','PVP1 FORMATO','PVP2 FORMATO','PVP3 FORMATO','Descripcion L1','Descripcion L2','Descripcion L3','Descripcion Bajo Boton']
NS = {'s': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}

def leer(path):
    with ZipFile(path) as z:
        wb = ET.fromstring(z.read('xl/workbook.xml'))
        sheet = next((s for s in wb.find('s:sheets', NS) if s.get('name') == 'Articulos'), None)
        if sheet is None:
            raise ValueError('Falta la hoja Articulos')
        rid = sheet.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id')
        rels = ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))
        target = next(r.get('Target') for r in rels if r.get('Id') == rid)
        part = target.lstrip('/') if target.startswith('/') else posixpath.normpath('xl/' + target)
        strings = []
        if 'xl/sharedStrings.xml' in z.namelist():
            strings = [''.join(t.text or '' for t in s.iter('{'+NS['s']+'}t')) for s in ET.fromstring(z.read('xl/sharedStrings.xml'))]
        rows = []
        for row in ET.fromstring(z.read(part)).findall('s:sheetData/s:row', NS):
            cells = {}
            for c in row.findall('s:c', NS):
                col = 0
                for letter in re.match(r'[A-Z]+', c.get('r')).group():
                    col = col * 26 + ord(letter) - 64
                typ = c.get('t'); v = c.find('s:v', NS)
                if typ == 'inlineStr':
                    value = ''.join(t.text or '' for t in c.iter('{'+NS['s']+'}t'))
                elif v is None:
                    value = None
                elif typ == 's':
                    value = strings[int(v.text)]
                elif typ in ('str', 'e'):
                    value = v.text
                elif typ == 'b':
                    value = bool(int(v.text))
                else:
                    value = float(v.text)
                cells[col] = value
            if any(v is not None and v != '' for v in cells.values()):
                rows.append((int(row.get('r')), [cells.get(i) for i in range(1, max(19, max(cells, default=19))+1)]))
        return rows

def validar(rows, inicio=1):
    errors = []
    if not rows or rows[0][0] != 1 or rows[0][1] != HEADERS:
        return ['Cabeceras A-S incorrectas o fuera de la primera fila']
    groups = defaultdict(list); seen = []
    number = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)
    empty = lambda x: x is None or x == ''
    for line, r in rows[1:]:
        fail = lambda m: errors.append(f'Fila {line}: {m}')
        if len(r) != 19:
            fail('datos fuera de A-S'); continue
        code = r[0]
        if not number(code) or int(code) != code:
            fail('CODIGO debe ser entero'); continue
        if not seen or seen[-1] != code:
            if code in seen: fail('formatos no contiguos')
            seen.append(code)
        groups[code].append((line, r))
        for col in (1, 2):
            if not isinstance(r[col], str) or not r[col].strip(): fail('descripcion/departamento vacio o no textual')
            elif r[col] != r[col].upper() or re.search('[ÁÉÍÓÚÜ]', r[col]): fail('texto sin normalizar')
        for col in (3, 4):
            if not number(r[col]): fail(f'{HEADERS[col]} no numerico')
        for col in (5, 6, 7, 8, 9, 10, 12, 13, 14):
            if not empty(r[col]) and not number(r[col]): fail(f'{HEADERS[col]} no numerico')
        if not empty(r[11]):
            if not isinstance(r[11], str) or not number(r[12]) or r[3] != 0: fail('formato requiere L textual, D=0 y precio numerico en M')
        elif any(not empty(v) for v in r[12:15]):
            fail('precios de formato sin FORMATO')
        for label in r[15:18]:
            if not empty(label) and (not isinstance(label, str) or len(label) > 7 or not re.fullmatch(r'[A-ZÑ0-9 .+\-]+', label)): fail('etiqueta P-R invalida')
        if all(empty(v) for v in r[15:18]): fail('boton sin etiqueta')
        if not empty(r[18]): fail('S debe quedar vacia salvo encargo expreso')
    if seen != list(range(inicio, inicio + len(seen))):
        errors.append(f'Codigos no correlativos desde {inicio}')
    for code, entries in groups.items():
        if len(entries) > 8: errors.append(f'Codigo {int(code)}: mas de 8 formatos')
        if len(entries) == 1 and not empty(entries[0][1][11]): errors.append(f'Codigo {int(code)}: formato unico innecesario')
        if len(entries) > 1:
            variants = [r[11] for _, r in entries]
            if any(empty(f) for f in variants) or len(set(variants)) != len(variants): errors.append(f'Codigo {int(code)}: formatos vacios o repetidos')
            if len({(r[1], r[2], *r[15:18]) for _, r in entries}) != 1: errors.append(f'Codigo {int(code)}: descripcion, departamento o boton cambian entre formatos')
    return errors

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archivo'); parser.add_argument('--inicio', type=int, default=1)
    args = parser.parse_args()
    try:
        data = leer(args.archivo); issues = validar(data, args.inicio)
    except Exception as exc:
        issues = [str(exc)]; data = []
    print(json.dumps({'correcto': not issues, 'filas': max(0, len(data)-1), 'errores': issues}, ensure_ascii=False))
    raise SystemExit(1 if issues else 0)

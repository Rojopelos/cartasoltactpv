# Importaciones de otros programas

## DOSCAR

Leer las cuatro columnas del origen en este orden:

1. Descripcion del articulo.
2. Departamento: quitar la numeracion inicial y los espacios delanteros. Si queda vacio o no existe, usar OTRO. No quitar numeros que formen parte real del nombre del departamento.
3. Tipo de IVA.
4. Importe.

Conservar los importes y cualquier impuesto expresamente identificado. Si el tipo de IVA es un codigo interno sin equivalencia conocida, preguntar por su correspondencia; no tratarlo automaticamente como un porcentaje ni sustituirlo por el valor predeterminado 10. Aplicar despues la normalizacion y el esquema A-S de la habilidad.

No confundir esta distribucion con el esquema del Excel de destino ni aplicar esta disposicion a exportaciones BDP de otras estructuras.

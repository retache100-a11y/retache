ruta = 'pagos.py'
with open(ruta, 'r', encoding='utf-8') as f:
    codigo = f.read()

viejo = 'CONEKTA_API_KEY = "key_o2pOyk863t04xcvxeZtDXyz"'
nuevo = 'CONEKTA_API_KEY = os.environ.get("CONEKTA_API_KEY", "")'

if 'os.environ.get("CONEKTA_API_KEY"' in codigo:
    print("Ya esta en variable de entorno. Sin cambios.")
elif viejo in codigo:
    codigo = codigo.replace(viejo, nuevo, 1)
    with open(ruta, 'w', encoding='utf-8') as f:
        f.write(codigo)
    print("pagos.py actualizado: la llave de Conekta ahora viene de variable de entorno")
else:
    print("NO se encontro la linea. Revisar manual.")
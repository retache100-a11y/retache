ruta = 'auth.py'
with open(ruta, 'r', encoding='utf-8') as f:
    codigo = f.read()

viejo = 'SECRET_KEY = "retache-secret-key-2025-zamora-michoacan"'
nuevo = 'SECRET_KEY = os.environ.get("SECRET_KEY", "clave-local-solo-para-desarrollo")'

if 'os.environ.get("SECRET_KEY"' in codigo:
    print("Ya esta en variable de entorno. Sin cambios.")
elif viejo in codigo:
    codigo = codigo.replace(viejo, nuevo, 1)
    with open(ruta, 'w', encoding='utf-8') as f:
        f.write(codigo)
    print("auth.py actualizado: SECRET_KEY ahora viene de variable de entorno")
else:
    print("NO se encontro la linea. Revisar manual.")
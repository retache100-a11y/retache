ruta = 'templates/detalle_carga.html'
with open(ruta, 'r', encoding='utf-8') as f:
    html = f.read()

viejo = '''    <form action="/mensajes/enviar" method="POST" style="display:flex; gap:8px;">
      <input type="hidden" name="carga_id" value="{{ carga.id }}">
      <input type="hidden" name="remitente_tipo" value="{{ sesion.tipo }}">
      <input type="hidden" name="remitente_id" value="{{ sesion.id }}">
      <input type="text" name="contenido" placeholder="Escribe un mensaje..." style="flex:1;" required>
      <button type="submit" class="btn btn-primary">Enviar</button>
    </form>'''

nuevo = '''    {% if sesion %}
    <form action="/mensajes/enviar" method="POST" style="display:flex; gap:8px;">
      <input type="hidden" name="carga_id" value="{{ carga.id }}">
      <input type="hidden" name="remitente_tipo" value="{{ sesion.tipo }}">
      <input type="hidden" name="remitente_id" value="{{ sesion.id }}">
      <input type="text" name="contenido" placeholder="Escribe un mensaje..." style="flex:1;" required>
      <button type="submit" class="btn btn-primary">Enviar</button>
    </form>
    {% else %}
    <div class="alerta-amber" style="text-align:center;">
      Para contactar y coordinar este flete, <a href="/login">inicia sesión</a> o <a href="/empresas/registro">regístrate gratis</a>.
    </div>
    {% endif %}'''

if '{% if sesion %}' in html and '/mensajes/enviar' in html and html.count('{% if sesion %}\n    <form action="/mensajes/enviar"') > 0:
    print("Ya esta protegido. Sin cambios.")
elif viejo in html:
    html = html.replace(viejo, nuevo, 1)
    with open(ruta, 'w', encoding='utf-8') as f:
        f.write(html)
    print("Formulario protegido: visitantes sin sesion ven una invitacion a registrarse")
else:
    print("NO se encontro el formulario exacto. Revisar manual.")
# Enlaces

Una app Flask de ejemplo: rutas que descargan el contenido de una URL y lo devuelven.

## Arrancarla

```bash
pip install -r requirements.txt
cd app
python app.py
```

Escucha en `http://localhost:5000`.

## Cuentas

Hay dos usuarios de juguete, `ana` y `luis`: cada petición dice quién la hace en la cabecera `X-Usuario`.

- `GET /cuentas/mis-enlaces`: los enlaces guardados del usuario.
- `PUT /cuentas/enlaces/<id>` y `DELETE /cuentas/enlaces/<id>`: editar o borrar un enlace guardado; solo su dueño (403 al resto).
- `GET /cuentas/plantillas`: plantillas públicas, sin dueño.
- `GET /facturas`: las facturas del cliente al que pertenece el usuario.

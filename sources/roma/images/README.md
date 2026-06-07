# Imagenes

Esta carpeta contiene las imagenes locales del destino Roma.

Ejecuta desde `sources/roma/`:

```bash
python scripts/download_images.py
```

El script descarga las imagenes publicas listadas en `images_manifest.json` y las guarda con nombres semanticos, por ejemplo:

- `coliseo_exterior.jpg`
- `fontana_di_trevi.jpg`
- `panteon_exterior.jpg`
- `piazza_navona.jpg`

Si alguna URL falla, abre su `credit_page` en `images_manifest.json`, descarga una imagen equivalente y guardala con el nombre indicado en `filename`.

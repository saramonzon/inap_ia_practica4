# Roma source package

Material fuente para la guia de Roma.

## Archivos principales

- `roma.md`: contenido en Markdown con itinerario, restaurantes, hoteles, mapas y free tours.
- `data/roma.json`: resumen estructurado para reutilizar o transformar.
- `site.yaml`: version estructurada y canonica para publicar este destino en Hugo.
- `images_manifest.json`: lista de imagenes previstas, nombres locales, texto alternativo y URL de origen.
- `scripts/download_images.py`: script para descargar imagenes en la carpeta `images/`.
- `images/README.md`: notas sobre la carpeta de imagenes.

## Relacion con Hugo

La regla recomendada es:

1. Editar el contenido fuente en `sources/roma/`.
2. Mantener `site.yaml` como la version estructurada de este destino.
3. Sincronizar a `data/rome.yaml` con `scripts/sync-source-data.ps1`.

## Descargar imagenes

Desde `sources/roma/`:

```bash
python scripts/download_images.py
```

Despues de ejecutarlo, la carpeta `images/` contendra los JPG definidos en el manifiesto.

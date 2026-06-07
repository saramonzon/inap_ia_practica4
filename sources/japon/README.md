# Japón web content package

Paquete preparado para una práctica de página web de destinos de viaje.

## Contenido

```text
japon_package/
├── japon.md
├── README.md
├── images_manifest.json
├── data/
│   └── japon.json
├── images/
│   └── README.md
└── scripts/
    ├── download_images.py
    └── download_images.sh
```

## Uso recomendado con Codex

Pedir a Codex que:

1. Lea `japon.md` como contenido editorial.
2. Use `data/japon.json` como fuente estructurada.
3. Descargue las imágenes ejecutando:

```bash
python scripts/download_images.py
```

4. Monte una página con:
   - hero;
   - itinerario por días;
   - tarjetas de restaurantes;
   - hoteles candidatos;
   - enlaces a Google Maps;
   - galería de imágenes.

## Nota sobre imágenes

Las imágenes se descargan desde URLs públicas listadas en `images_manifest.json`. Revisa la licencia concreta en la página fuente de cada imagen si la práctica se va a publicar fuera de un entorno académico/personal.

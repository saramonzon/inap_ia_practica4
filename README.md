# inap_ia_practica4

Web de viajes con Hugo.

## Estructura recomendada

- `sources/`: materiales fuente por destino
- `sources/roma/`: markdown original, manifiesto de imagenes y scripts de descarga para Roma
- `sources/japon/`: materiales fuente equivalentes para Japon
- `scripts/sync-source-data.ps1`: sincroniza datos estructurados desde `sources/` hacia `data/`
- `data/planned_destinations.yaml`: indice de destinos para el buscador de portada
- `data/rome.yaml`: guia estructurada de Roma
- `data/japan.yaml`: guia estructurada de Japon
- `layouts/index.html`: home con buscador y guia destacada
- `layouts/_default/single.html`: plantilla de pagina individual para cada destino
- `static/css/site.css`: estilos
- `static/js/site.js`: buscador en cliente
- `static/images/`: imagenes publicadas por Hugo

## Sobre `sources/`

Si vas a trabajar con varios destinos, `sources/` es la estructura correcta. La idea es separar claramente:

- `sources/`: material bruto o semiestructurado
- `data/`: contenido limpio y listo para Hugo
- `static/`: assets ya publicados en la web

Ya he creado `sources/roma/` como ubicacion canonica para el material fuente de Roma.

## Flujo recomendado

Trabaja asi:

1. Guarda materiales crudos en `sources/<destino>/`.
2. Mantiene `sources/<destino>/site.yaml` como version estructurada canonica del destino.
3. Sincroniza hacia `data/` con `scripts/sync-source-data.ps1`.
3. Publica solo lo necesario en `static/`.

## Entorno micromamba

El proyecto usa el entorno local `.micromamba/hugo`.

## Como verla

1. Desde WSL ejecuta:
   `/home/smonzon/.local/bin/micromamba run -p "/mnt/c/Users/smonzon/OneDrive - Instituto de Salud Carlos III/Documentos/curso_ia_generativa/inap_ia_practica4-1/.micromamba/hugo" hugo server`
2. Abre `http://localhost:1313`

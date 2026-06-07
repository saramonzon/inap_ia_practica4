# Travel planner

Travel planner website built with Hugo.

## Table Of Contents

- [Travel planner](#travel-planner)
  - [Table Of Contents](#table-of-contents)
  - [Project Overview](#project-overview)
  - [Site Structure](#site-structure)
  - [User Guide](#user-guide)
  - [Local Development](#local-development)
  - [Deployment](#deployment)
  - [Content Workflow](#content-workflow)
  - [Add A New Destination](#add-a-new-destination)
    - [1. Create the source folder](#1-create-the-source-folder)
    - [2. Add the structured source file](#2-add-the-structured-source-file)
    - [3. Sync the new source into Hugo data](#3-sync-the-new-source-into-hugo-data)
    - [4. Add the destination page](#4-add-the-destination-page)
    - [5. Add the destination card to the home page data](#5-add-the-destination-card-to-the-home-page-data)
    - [6. Add images](#6-add-images)
    - [7. Rebuild locally](#7-rebuild-locally)
  - [Useful Commands](#useful-commands)

## Project Overview

This repo separates source material from Hugo-ready data:

- `sources/` stores raw or semi-structured destination material
- `data/` stores structured content consumed by Hugo
- `content/` defines destination pages
- `layouts/` contains templates
- `static/` contains published assets

This keeps the editorial workflow cleaner when adding more destinations.

## Site Structure

Key files and folders:

- `hugo.toml`: Hugo site configuration
- `netlify.toml`: Netlify build configuration
- `content/destinations/`: one content file per destination page
- `data/planned_destinations.yaml`: cards shown on the search home
- `data/rome.yaml`: Hugo-ready data for Rome
- `data/japan.yaml`: Hugo-ready data for Japan
- `layouts/index.html`: landing page with search and KPIs
- `layouts/_default/single.html`: destination page template
- `layouts/_default/list.html`: section list template
- `layouts/_default/baseof.html`: site shell and menu
- `static/css/site.css`: styles
- `static/js/site.js`: search interactions
- `static/images/`: published images used by the website
- `scripts/sync-source-data.ps1`: copies canonical structured source files into `data/`
- `sources/roma/`: Rome source package
- `sources/japon/`: Japan source package

## User Guide

What the site currently does:

- Home page: search destinations by name, country, interests, or status
- Minimal top menu: `Buscar`, `Roma`, `Japon`
- Rome page: complete itinerary, restaurants, hotels, tours, gallery
- Japan page: complete itinerary, restaurants, hotels, tours, gallery
- Scotland: visible from search as an idea-stage destination

Main routes:

- `/`
- `/destinations/rome/`
- `/destinations/japan/`

## Local Development

The project uses a local micromamba Hugo environment at:

- `.micromamba/hugo`

Run the local dev server from WSL:

```bash
/home/smonzon/.local/bin/micromamba run -p "/mnt/c/Users/smonzon/OneDrive - Instituto de Salud Carlos III/Documentos/curso_ia_generativa/inap_ia_practica4-1/.micromamba/hugo" hugo server
```

Open:

```text
http://localhost:1313
```

Build the production site locally:

```bash
/home/smonzon/.local/bin/micromamba run -p "/mnt/c/Users/smonzon/OneDrive - Instituto de Salud Carlos III/Documentos/curso_ia_generativa/inap_ia_practica4-1/.micromamba/hugo" hugo --gc --minify
```

## Deployment

Netlify is configured through [netlify.toml](netlify.toml):

```toml
[build]
  command = "hugo --gc --minify"
  publish = "public"

[build.environment]
  HUGO_VERSION = "0.162.1"
  HUGO_ENV = "production"
```

Expected Netlify behavior:

- build command: `hugo --gc --minify`
- publish directory: `public`
- Hugo version: `0.162.1`

## Content Workflow

Recommended rule:

1. Keep original materials in `sources/<destino>/`
2. Maintain `sources/<destino>/site.yaml` as the canonical structured version
3. Sync that file into Hugo `data/`
4. Publish only needed assets into `static/`
5. Create or update the destination page in `content/destinations/`

Current canonical structured source files:

- `sources/roma/site.yaml`
- `sources/japon/site.yaml`

Current synced Hugo data files:

- `data/rome.yaml`
- `data/japan.yaml`

## Add A New Destination

Example below uses `escocia`.

### 1. Create the source folder

Create:

```text
sources/escocia/
```

Suggested structure:

```text
sources/escocia/
├── site.yaml
├── escocia.md
├── images_manifest.json
├── data/
├── images/
└── scripts/
```

### 2. Add the structured source file

Create:

```text
sources/escocia/site.yaml
```

Use the same shape as `sources/roma/site.yaml` or `sources/japon/site.yaml`.

Minimum expected sections:

- `destination`
- `country`
- `author`
- `recommended_days`
- `hero_title`
- `hero_subtitle`
- `summary`
- `trip_facts`
- `best_for`
- `hero_image`
- `hero_image_alt`
- `day_plan`
- `restaurants`
- `hotels`
- `free_tours`
- `gallery`
- `travel_tips`

### 3. Sync the new source into Hugo data

Update [scripts/sync-source-data.ps1](scripts/sync-source-data.ps1) by adding a new mapping:

```powershell
@{
  Source = Join-Path $root "sources\escocia\site.yaml"
  Target = Join-Path $root "data\scotland.yaml"
}
```

Then run:

```powershell
powershell -ExecutionPolicy Bypass -File scripts\sync-source-data.ps1
```

### 4. Add the destination page

Create:

```text
content/destinations/scotland.md
```

Example:

```toml
+++
title = "Escocia"
data_key = "scotland"
menu_weight = 3
+++
```

Important:

- `data_key` must match the Hugo data file name without extension
- `data/scotland.yaml` means `data_key = "scotland"`

### 5. Add the destination card to the home page data

Update:

```text
data/planned_destinations.yaml
```

Add a new item with:

- `slug`
- `name`
- `country`
- `summary`
- `best_for`
- `duration`
- `status`
- `accent`
- `image`
- `cta_label`
- `cta_href`
- `page_ready`

If the destination already has a page:

```yaml
cta_href: "/destinations/scotland/"
page_ready: true
```

If it is still only an idea:

```yaml
page_ready: false
```

### 6. Add images

If the source package already includes image scripts, run them from the destination folder.

Example for Japan:

```bash
cd "sources/japon"
python3 scripts/download_images.py
```

Then copy valid JPG assets into `static/images/`.

Example in PowerShell:

```powershell
New-Item -ItemType Directory -Force -Path static\images | Out-Null
Get-ChildItem sources\escocia\images -File | Where-Object { $_.Extension -eq '.jpg' -and $_.Length -gt 10000 } | Copy-Item -Destination static\images -Force
```

### 7. Rebuild locally

Sync data:

```powershell
powershell -ExecutionPolicy Bypass -File scripts\sync-source-data.ps1
```

Build:

```bash
/home/smonzon/.local/bin/micromamba run -p "/mnt/c/Users/smonzon/OneDrive - Instituto de Salud Carlos III/Documentos/curso_ia_generativa/inap_ia_practica4-1/.micromamba/hugo" hugo --gc --minify
```

Serve:

```bash
/home/smonzon/.local/bin/micromamba run -p "/mnt/c/Users/smonzon/OneDrive - Instituto de Salud Carlos III/Documentos/curso_ia_generativa/inap_ia_practica4-1/.micromamba/hugo" hugo server
```

## Useful Commands

Sync source data into Hugo data:

```powershell
powershell -ExecutionPolicy Bypass -File scripts\sync-source-data.ps1
```

Start local server:

```bash
/home/smonzon/.local/bin/micromamba run -p "/mnt/c/Users/smonzon/OneDrive - Instituto de Salud Carlos III/Documentos/curso_ia_generativa/inap_ia_practica4-1/.micromamba/hugo" hugo server
```

Create production build:

```bash
/home/smonzon/.local/bin/micromamba run -p "/mnt/c/Users/smonzon/OneDrive - Instituto de Salud Carlos III/Documentos/curso_ia_generativa/inap_ia_practica4-1/.micromamba/hugo" hugo --gc --minify
```

Check git status:

```powershell
git status --short
```

Review staged changes:

```powershell
git diff --cached --stat
```

Commit changes:

```powershell
git add .
git commit -m "your meaningful message"
```

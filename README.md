# Studio KSAA — Portafolio

Sitio estático publicado con GitHub Pages.

## Cómo se actualiza
1. Textos, orden y selecciones: `content/projects.json`.
2. Imágenes: `assets/img/<proyecto>/NN.jpg` (JPG, máximo 2400 px de ancho).
3. Ejecutar `python3 build.py` (requiere Pillow) para regenerar las páginas.
4. Hacer commit y push a `main`.

## Selecciones para compartir
- Todos: `/`
- Solo Chiloé: `/?seleccion=chiloe`
- Vivienda: `/?seleccion=vivienda`
- Concursos: `/?seleccion=concursos`

Las selecciones se definen en `selections` dentro de `content/projects.json`.

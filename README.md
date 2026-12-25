# JOURNAL — Ética, IA y Sociedad

EVANAVAS.DEV · Creative Data & AI Lab

Blog estático en castellano, escrito principalmente en Markdown. Jekyll transforma los artículos en páginas; el CSS es deliberadamente mínimo. No requiere instalar Ruby en Windows para publicar desde GitHub Pages.

## Publicación inicial

1. Crea un repositorio público llamado `journal` en tu cuenta de GitHub (vacío, sin README inicial).
2. Clónalo con `git clone https://github.com/evanavas/journal.git`.
3. Extrae el ZIP dentro de la carpeta clonada `journal`, no en una subcarpeta adicional. Conserva los archivos ocultos.
4. Lee y revisa los cuatro artículos en `_posts/`. En caso de no querer publicar uno todavía, muévelo a `notas-locales/`.
5. En la terminal integrada de VS Code, dentro de journal:

   ```powershell
   git status
   git add .
   git status
   git commit -m "docs: initialize journal and Heart of the Lake series"
   git push -u origin main
   ```

   Confirma en git status que no aparecen archivos de notas-locales. Las notas son ignoradas por Git desde el inicio. No las subas mediante la interfaz web de GitHub, que no aplica tu .gitignore local.

   Si tu rama local se llama master, ejecuta `git branch -M main` antes del push.

6. En GitHub: Settings → Pages → Build and deployment → Deploy from a branch → main → / (root) → Save.
7. Espera al despliegue. GitHub mostrará la dirección de la web. Si no has configurado otro dominio, se espera `https://evanavas.github.io/journal/`. Si tienes dominio personalizado, usa la URL que indique Pages.

## ¿Por qué _posts con barra baja?

Jekyll reserva ese nombre y lo procesa durante la compilación. No se navega a /_posts/... directamente. Las entradas usan /articulos/slug/ y el índice genera automáticamente sus enlaces. Los enlaces y el CSS incluyen el filtro relative_url para respetar /journal.

No añadir .nojekyll: ese archivo desactiva el procesamiento de Jekyll. Si Pages apunta a una carpeta distinta de la raíz, los archivos no se encontrarán.

## Añadir un artículo

Copia la plantilla de notas-locales a _posts y nombra el archivo YYYY-MM-DD-titulo.md. Cambia la fecha, título, descripción, orden y etiquetas. Guardar, git add, commit y push.

La fecha debe ser actual o anterior para que Jekyll lo publique por defecto. Conserva borradores privados localmente. El sitio y los archivos del repositorio público pueden verse por cualquiera; no incluyas información privada.

## Alcance

Cuatro ensayos editoriales para revisar antes de publicar, tres líneas futuras, un carrusel y una plantilla de artículo. Las interpretaciones filosóficas están separadas de los hechos observados. No hay imágenes externas, plugins, dependencias extra ni JavaScript.

Documentación: https://docs.github.com/es/pages/setting-up-a-github-pages-site-with-jekyll

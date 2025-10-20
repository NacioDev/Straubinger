# La Sagrada Biblia - Versión Straubinger (EPUB Optimizado)

> [English version](README.en.md)

## 📖 Descripción General

Este repositorio contiene una versión optimizada de **La Sagrada Biblia** traducida por Monseñor Juan Straubinger. El EPUB original tenía un problema de rendimiento significativo: un único archivo masivo de notas al pie que contenía más de 13,000 notas, lo que causaba tiempos de carga extremadamente lentos al acceder al comentario en lectores digitales.

**Problema:** Abrir las notas al pie en lectores digitales podía tomar unos 10 segundos debido al archivo único de más de 4 MB de notas al pie.

**Solución:** Esta versión optimizada divide las notas al pie en 131 archivos más pequeños (~40-65 KB cada uno), resultando en una carga casi instantánea de las notas.

## 📥 Descargar

**[Descarga el EPUB optimizado aquí](../../releases/latest)**

O usa el archivo: `SagradaBibliaStraubinger.epub` de este repositorio.

## ✨ Beneficios

- ⚡ **Acceso instantáneo a las notas** - Ya no hay que esperar a que carguen las notas al pie
- 📱 **Mejor rendimiento del lector** - Menor uso de memoria y navegación más fluida
- ✅ **100% compatible** - Funciona con todos los lectores EPUB (Calibre, Apple Books, Kindle, etc.)
- 🔗 **Todos los enlaces preservados** - Cada referencia cruzada y enlace de nota funciona perfectamente
- 📚 **Contenido completo** - Nada eliminado, solo reorganizado para mejor rendimiento

## 🛠️ Detalles Técnicos

### Qué se Hizo

#### 1. Respaldo Creado
- Archivo original: `SagradaBibliaStraubinger.epub` → renombrado a `SagradaBibliaStraubinger_original.epub`

#### 2. Notas al Pie Divididas

El archivo grande de notas (`file85.xhtml`) que contenía **13,090 notas** fue dividido en **131 archivos más pequeños**:

- `file85.xhtml` - Notas 1-99 (100 notas)
- `file85_01.xhtml` - Notas 100-199 (100 notas)
- `file85_02.xhtml` - Notas 200-299 (100 notas)
- ... (continúa en grupos de 100)
- `file85_130.xhtml` - Notas 12997-13086 (90 notas)

#### 3. Referencias Actualizadas

Total de **13,086 referencias** fueron actualizadas en **73 archivos XHTML**:

Cada referencia fue cambiada de:
```html
<a href="file85.xhtml#f1234">
```

Al archivo dividido apropiado:
```html
<a href="file85_12.xhtml#f1234">
```

#### 4. Manifiesto Actualizado

El archivo `content.opf` fue actualizado para incluir los 131 nuevos archivos de notas en:
- Sección `<manifest>` (declaraciones de archivos)
- Sección `<spine>` (orden de lectura)

#### 5. Tabla de Contenidos

Los archivos TOC (`toc.ncx` y `toc.xhtml`) fueron verificados y **NO necesitaron actualización** porque:
- La referencia apunta al encabezado: `file85.xhtml#acr86` 
- Este ancla permanece en el primer archivo dividido
- El encabezado "COMENTARIO BÍBLICO" está preservado

## 📊 Estadísticas

### Tamaños de Archivo
Cada archivo de notas dividido ahora es aproximadamente de **40-65 KB** en lugar del archivo masivo original, lo que mejora significativamente el rendimiento al abrir notas al pie en lectores digitales.

### Archivos Modificados
- 73 archivos XHTML de capítulos/libros (referencias actualizadas)
- 1 archivo content.opf (manifiesto y spine actualizados)
- 131 archivos de notas creados (1 original + 130 nuevos)
- **Total de referencias actualizadas:** 13,086 en todos los archivos

## 🧰 Scripts para recrear el EPUB optimizado

Si deseas reproducir esta optimización o aplicarla a EPUBs similares:

### Scripts Incluidos
- `split_footnotes.py` - Script principal que realiza la división y actualiza todas las referencias
- `update_content_opf.py` - Actualiza el manifiesto y spine del EPUB con los nuevos archivos
- `repack_epub.py` - Reempaqueta el EPUB desde la carpeta extraída
- `validate_epub.py` - Valida la estructura del EPUB

### Cómo Usar

1. **Extraer el EPUB original:**
   ```bash
   unzip SagradaBibliaStraubinger_original.epub -d SagradaBibliaStraubinger_extracted
   ```

2. **Ejecutar el script de división:**
   ```bash
   python3 split_footnotes.py
   ```

3. **Actualizar content.opf:**
   ```bash
   python3 update_content_opf.py
   ```

4. **Reempaquetar el EPUB:**
   ```bash
   python3 repack_epub.py
   ```

5. **Validar el resultado:**
   ```bash
   python3 validate_epub.py
   ```

## 📝 Notas
- Estructura y formato originales preservados
- Todas las referencias cruzadas entre notas mantenidas
- La navegación por la tabla de contenidos funciona correctamente
- Cada archivo de notas contiene el mismo encabezado y pie de página que el original
- **Validación:** El EPUB pasa todas las comprobaciones de validación con 0 errores y 0 advertencias

## 📜 Licencia y Atribución

Esta es una optimización de la obra de dominio público "La Sagrada Biblia" traducida por Monseñor Juan Straubinger.

**Fuente Original:** [Internet Archive - Sagrada Biblia Straubinger](https://archive.org/details/SagradaBibliaStraubinger)

Los scripts de optimización y esta documentación se proporcionan bajo la [Licencia MIT](LICENSE).

## 🙏 Agradecimientos

- **Traducción Original:** Monseñor Juan Straubinger
- **Fuente del EPUB Original:** [Internet Archive](https://archive.org/details/SagradaBibliaStraubinger)
- **Optimización:** Realizada para mejorar la accesibilidad y experiencia de usuario para lectores digitales

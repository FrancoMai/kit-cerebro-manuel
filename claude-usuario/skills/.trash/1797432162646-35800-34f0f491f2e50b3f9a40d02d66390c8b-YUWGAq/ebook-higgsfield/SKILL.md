---
name: ebook-higgsfield
description: "Genera ebooks infoproducto profesionales de nivel editorial usando Higgsfield (Nano Banana Pro 2K) para crear cada página como imagen de alta calidad. Usar SIEMPRE que el usuario pida crear un ebook, infoproducto, PDF de patrones, guía visual, kit digital, libro de recetas, manual de instrucciones o cualquier producto digital con páginas visuales. También usar cuando el usuario mencione \"prompts para ebook\", \"páginas para Higgsfield\", \"generar infoproducto\", \"kit de patrones\", \"ebook de [cualquier nicho]\" o pida crear contenido visual para vender digitalmente. Esta skill produce prompts listos para pegar en Higgsfield Nano Banana Pro 2K que generan páginas de calidad revista, y también construye el PDF final ensamblando las imágenes.\n"
---

# Skill: Generador de Ebooks con Higgsfield

## Qué hace esta skill

Genera ebooks infoproducto completos de calidad editorial. Cada página del ebook es una imagen
generada con Higgsfield Nano Banana Pro 2K — exactamente como el ebook brasileño de referencia
que supera los 59 anuncios activos en Meta Ads.

**Resultado:** PDF de nivel revista con fotos reales de producto, gráficos técnicos, tablas,
paso a paso visual y estrategia de venta — todo integrado como imagen por página.

---

## Flujo de trabajo obligatorio

### PASO 1 — Relevamiento del nicho (siempre primero)

Antes de generar nada, obtener del usuario:

```
1. NICHO: ¿De qué trata el ebook? (crochet, cocina, fitness, carpintería, etc.)
2. AVATAR: ¿A quién le vende? (ama de casa, emprendedora, hobbyista, profesional)
3. PROMESA: ¿Qué resultado concreto obtiene quien compra?
4. PRODUCTO: ¿Cuántos patrones/recetas/ejercicios/capítulos tiene?
5. PRECIO: ¿Cuánto va a valer el ebook?
6. PALETA: ¿Colores de la marca? (si no tiene, sugerir según nicho)
7. NOMBRE: ¿Cómo se llama el ebook y la marca?
```

Si el usuario ya dio esta info en la conversación, extraerla directamente sin preguntar.

### PASO 2 — Definir estructura del ebook

Cada ebook tiene esta arquitectura base (adaptar según nicho):

```
PORTADA (1 pág)
ÍNDICE + BIENVENIDA (2 págs)
[SEPARADOR CATEGORÍA] × cant. categorías (1 pág c/u)
[ÍTEM/PATRÓN/RECETA] × cantidad total:
  └── Pág 1/3: Presentación + foto producto
  └── Pág 2/3: Instrucciones paso a paso
  └── Pág 3/3: Gráfico/diagrama + aplicaciones/usos
SISTEMA DE NEGOCIO (3-5 págs) — si el ebook es para vender
CIERRE (1 pág)
```

### PASO 3 — Generar prompts para Higgsfield

Para cada página generar un prompt siguiendo los templates de `/references/prompt-templates.md`.

**Regla de oro de los prompts:**
- Siempre especificar: `A4 vertical format, 2:3 ratio`
- Siempre incluir: `professional magazine quality, editorial layout`
- Siempre dar paleta de colores en hex
- Nunca más de 120 palabras por prompt
- Modelo siempre: `nano_banana_pro` resolución `2k`

### PASO 4 — Ensamblar el PDF

Una vez que el usuario tiene las imágenes descargadas de Higgsfield:

```python
# Script base para ensamblar — ver /references/assembly-script.md
from PIL import Image
from pypdf import PdfWriter, PdfReader
import io

writer = PdfWriter()
for image_path in image_paths:  # lista de rutas en orden
    img = Image.open(image_path).convert("RGB")
    buf = io.BytesIO()
    img.save(buf, format="PDF", resolution=150)
    buf.seek(0)
    writer.add_page(PdfReader(buf).pages[0])

with open("ebook_final.pdf", "wb") as f:
    writer.write(f)
```

---

## Estructura de 3 páginas por ítem (universal)

Esta estructura funciona para CUALQUIER nicho. Adaptar el lenguaje pero mantener el esquema:

### Página 1/3 — PRESENTACIÓN

**Componentes fijos (izquierda 40%):**
- Header con nombre de marca
- Badge numerado del ítem
- Título grande en 2-3 líneas
- Descripción corta (2-3 líneas)
- Ficha técnica con 5 datos clave (íconos)
- Box de precio/valor con color de acento

**Componentes fijos (derecha 60%):**
- Foto del producto/resultado terminado (generada con Higgsfield)
- Crédito de foto en pie

### Página 2/3 — INSTRUCCIONES

**Componentes fijos (izquierda 40%):**
- Lista de materiales/ingredientes/herramientas numerada
- Box de abreviaturas/términos clave
- Medida/tiempo/porción final

**Componentes fijos (derecha 60%):**
- Miniatura de la foto (esquina superior)
- Pasos numerados en cards alternando colores (V1, V2... o Paso 1, Paso 2...)
- Box de acabado/consejo final

### Página 3/3 — GRÁFICO + APLICACIONES

**Componentes fijos (izquierda 40%):**
- Diagrama técnico (ver tipos en references/)
- Leyenda de símbolos/colores
- Vistas frontal y lateral con medidas

**Componentes fijos (derecha 60%):**
- Tabla de variantes/talles/porciones
- 4 aplicaciones/usos/contextos de venta
- Box de precio con margen

---

## Paletas por nicho (referencias rápidas)

| Nicho | Principal | Acento | Fondo |
|-------|-----------|--------|-------|
| Crochet/tejido | #1A3A6B navy | #C8973A dorado | #F4F7FB |
| Cocina/repostería | #8B1A1A bordo | #F5A623 naranja | #FFF8EC |
| Fitness/yoga | #1A4A2E verde oscuro | #7EC8A4 verde claro | #F0F7F4 |
| Carpintería/DIY | #3D2B1F marrón | #D4A853 madera | #F5F0E8 |
| Belleza/skincare | #6B2D5E violeta | #F5C6D0 rosa | #FFF5F8 |
| Pet care | #1A3D6B azul | #FF8C42 naranja | #F0F7FF |
| Jardinería | #2D5A1B verde | #C8973A dorado | #F4F9F0 |
| Finanzas | #0A2540 azul marino | #00D4AA teal | #F0F8FF |

---

## Tipos de diagrama para Página 3/3 por nicho

**Crochet/tejido:** Esquema de puntos circular o rectangular con símbolos X
**Cocina:** Diagrama de montaje del plato, corte de ingredientes, temperaturas
**Fitness:** Diagrama corporal con músculos activados, ángulos de ejercicio
**Carpintería:** Plano técnico con medidas, cortes, ensamble
**Belleza:** Diagrama de aplicación, zonas del rostro, capas del producto
**Repostería:** Diagrama de capas del postre, decoración, temperaturas
**Jardinería:** Diagrama de plantación, espaciado, profundidad

---

## Reglas de calidad no negociables

1. **Nunca generar más de 6 prompts a la vez** — el usuario necesita tiempo para correrlos en Higgsfield
2. **Siempre empezar con 3 páginas de muestra** (1 ítem completo) antes del ebook completo
3. **Esperar aprobación** del usuario sobre el estilo visual antes de continuar
4. **Cada prompt debe ser autocontenido** — no referenciar otras páginas
5. **Incluir siempre el número de ítem** en el prompt para tracking
6. **Los textos en los prompts deben estar en el idioma del ebook** (español/portugués/inglés)

---

## Cómo manejar los créditos de Higgsfield

Nano Banana Pro 2K = **2 créditos por imagen**

Calcular siempre antes de empezar:
```
Total imágenes = (ítems × 3) + portada + separadores + sistema de negocio + cierre
Total créditos = total imágenes × 2
```

Informar al usuario antes de empezar para que recargue si es necesario.

---

## Archivos de referencia

- `/references/prompt-templates.md` — Templates de prompts por tipo de página y nicho
- `/references/nicho-examples.md` — Ejemplos completos de 3 páginas para 5 nichos distintos
- `/references/assembly-script.md` — Script Python completo para ensamblar PDFs
- `/references/quality-checklist.md` — Checklist de calidad antes de entregar el ebook

Leer el archivo de referencia relevante según la tarea específica.

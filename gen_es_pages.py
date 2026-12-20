#!/usr/bin/env python3
"""Generate ToolNova Spanish (/es/) pages from the proven English toolboxes.

REPEATABLE MULTILINGUAL SYSTEM — how to add the 6th Spanish tool:
  1. Add one entry to ES_TOOLS below (en_slug, name, h1, title, desc, lead,
     sections, faqs, related). Write natural Spanish copy — never machine-
     translate the English page word-for-word.
  2. If the tool's toolbox/buttons show NEW English strings, add their
     Spanish replacements to UI_MAP[en_slug] (exact strings, longest first).
  3. Run:  python3 gen_es_pages.py
     This regenerates every /es/ page from the current English toolboxes
     (so tool logic stays identical) plus the /es/ hub page. Nothing in
     the English pages is touched.
  4. Push the new file(s) + updated sitemap.xml with gh_push.py, verify
     HTTP 200 live, and POST the new URLs to IndexNow.

Paths inside /es/<slug>/ pages: ../../style.css, ../../ (home),
../<other-es-slug>/ (related Spanish tools). English equivalents live at
../../<en-slug>/ and are linked via hreflang + the "English" switcher.
"""
import re, json, os, html as ihtml, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_pages import extract, GA_HEAD, BASE

BASEURL = "https://trytoolnova.com/"

def strip_tags(t):
    return ihtml.unescape(re.sub(r"<[^>]+>", "", t)).strip()

# ---------------------------------------------------------------- UI strings
# Exact-string replacements applied to the English toolbox HTML first, then
# to the page's inline scripts. Order matters: longest/most specific first.
UI_MAP = {
"word-counter": [
    ("Start typing or paste your text here…", "Escribe o pega tu texto aquí…"),
    ("Chars (no spaces)", "Caracteres (sin espacios)"),
    ("Speaking time", "Tiempo de exposición"),
    ("Reading time", "Tiempo de lectura"),
    ("Longest word", "Palabra más larga"),
    ("Paragraphs", "Párrafos"),
    ("Sentences", "Oraciones"),
    ("Characters", "Caracteres"),
    ("Clear text", "Limpiar texto"),
    ("Your text", "Tu texto"),
    ("<span>Words</span>", "<span>Palabras</span>"),
    ("[^A-Za-z0-9'-]", "[^A-Za-z0-9áéíóúñÁÉÍÓÚÑ'-]"),
],
"password-generator": [
    ("Generate New Password", "Generar nueva contraseña"),
    ("Copy Password", "Copiar contraseña"),
    ("Please tick at least one character type.", "Marca al menos un tipo de carácter."),
    ("Generate a password first.", "Genera una contraseña primero."),
    ("Copied to clipboard ✔", "Copiado al portapapeles ✔"),
    ("Your new password", "Tu nueva contraseña"),
    ("about ", "unos "),
    (" bits of entropy", " bits de entropía"),
    ("'Weak'", "'Débil'"),
    ("'Fair'", "'Aceptable'"),
    ("'Strong'", "'Fuerte'"),
    ("'Very strong'", "'Muy fuerte'"),
    ("lowercase (a–z)", "minúsculas (a–z)"),
    ("UPPERCASE (A–Z)", "MAYÚSCULAS (A–Z)"),
    ("Numbers (0–9)", "Números (0–9)"),
    ("Symbols (!@#$…)", "Símbolos (!@#$…)"),
    ("Length: ", "Longitud: "),
    (" characters", " caracteres"),
    ("Strength:", "Seguridad:"),
    ("Include", "Incluir"),
],
"qr-code-generator": [
    ("Please enter some text or a URL first.", "Escribe primero un texto o una URL."),
    ("The QR library could not load. Check your connection and try again.", "No se pudo cargar la librería QR. Revisa tu conexión e inténtalo de nuevo."),
    ("Generate a QR code first, then download it.", "Genera primero un código QR y luego descárgalo."),
    ("PNG downloaded ✔", "PNG descargado ✔"),
    ("Generate QR Code", "Generar código QR"),
    ("Download PNG", "Descargar PNG"),
    ("Text or URL", "Texto o URL"),
    ('<label for="qrSize">Size</label>', '<label for="qrSize">Tamaño</label>'),
],
"transparent-qr-code-generator": [
    # NOTE: span/label tag forms used for Size/Dimensions/Modules/Format so the
    # replaces never touch the JS ids qrSize/statSize/statDims/statModules/statFormat.
    ('<label for="qrSize">Size</label>', '<label for="qrSize">Tamaño</label>'),
    ("Text or URL", "Texto o URL"),
    ("Square colour", "Color de los cuadros"),
    ("Black", "Negro"),
    ("Teal", "Verde azulado"),
    ("Slate", "Pizarra"),
    ("Rust", "Óxido"),
    ("Preview on a transparency checkerboard — the grey squares are empty space, not part of the image.", "Vista previa sobre un fondo de damero: los cuadros grises son espacio vacío, no forman parte de la imagen."),
    ("<span>PNG file size</span>", "<span>Tamaño del archivo PNG</span>"),
    ("<span>Dimensions</span>", "<span>Dimensiones</span>"),
    ("<span>Modules</span>", "<span>Módulos</span>"),
    ("<span>Format</span>", "<span>Formato</span>"),
    ("Generate QR Code", "Generar código QR"),
    ("Download Transparent PNG", "Descargar PNG transparente"),
    ("Please enter some text or a URL first.", "Escribe primero un texto o una URL."),
    ("The QR library could not load. Check your connection and try again.", "No se pudo cargar la librería QR. Revisa tu conexión e inténtalo de nuevo."),
    ("Generate a QR code first, then download it.", "Genera primero un código QR y luego descárgalo."),
    ("Transparent QR code ready", "Código QR transparente listo"),
    (" modules, ", " módulos, "),
    (" px PNG. The grey checkerboard is empty space, not part of the image.", " px PNG. El damero gris es espacio vacío, no forma parte de la imagen."),
    ("Transparent PNG downloaded \\u2714", "PNG transparente descargado ✔"),
],
"remove-duplicate-lines": [
    ("Paste your list (one item per line)", "Pega tu lista (un elemento por línea)"),
    ("apple&#10;banana&#10;apple&#10;orange&#10;banana", "manzana&#10;plátano&#10;manzana&#10;naranja&#10;plátano"),
    ("Your unique lines will appear here…", "Tus líneas únicas aparecerán aquí…"),
    ("Nothing to copy yet — remove duplicates first.", "Nada que copiar todavía: primero elimina los duplicados."),
    ("Clean list copied ✔", "Lista limpia copiada ✔"),
    ("Done ✔ ", "Hecho ✔ "),
    (" unique lines.", " líneas únicas."),
    ("Remove Duplicates", "Eliminar duplicados"),
    ("Copy Result", "Copiar resultado"),
    ("Remove blank lines", "Eliminar líneas vacías"),
    ("Duplicates removed", "Duplicados eliminados"),
    ("Lines before", "Líneas antes"),
    ("Unique lines", "Líneas únicas"),
    ("Ignore case", "Ignorar mayúsculas y minúsculas"),
    ("Trim spaces", "Quitar espacios"),
    ("Sort A → Z", "Ordenar A → Z"),
    ("Clean list", "Lista limpia"),
    ("Clear", "Limpiar"),
],
"case-converter": [
    ("Type or paste your text here…", "Escribe o pega tu texto aquí…"),
    ("There is nothing to copy yet.", "No hay nada que copiar todavía."),
    ("Copied to clipboard ✔", "Copiado al portapapeles ✔"),
    ("Capitalize Each Word", "Capitalizar cada palabra"),
    ("Remove Extra Spaces", "Quitar espacios extra"),
    ("Copy Result", "Copiar resultado"),
    ("Sentence case", "Tipo oración"),
    ("Title Case", "Tipo título"),
    ("UPPERCASE", "MAYÚSCULAS"),
    ("lowercase", "minúsculas"),
    ("aLtErNaTiNg", "aLtErNaTiVo"),
    (" words · ", " palabras · "),
    (" characters", " caracteres"),
    ("Your text", "Tu texto"),
    ("Clear", "Limpiar"),
    # Spanish title-case: small connector words + accented-letter regexes.
    ("var small=['a','an','the','and','but','or','nor','for','so','yet','at','by','in','of','on','to','up','via','as'];",
     "var small=['de','la','el','en','y','o','a','con','por','para','un','una','los','las','su','sus','es','al','del'];"),
    ("if(!/^[a-z]/.test(word))", "if(!/^[a-záéíóúñ]/.test(word))"),
    ("([.!?]\\s+[a-z])", "([.!?]\\s+[a-záéíóúñ])"),
    ("[a-zA-Z]", "[a-zA-ZáéíóúñÁÉÍÓÚÑ]"),
],
"wifi-qr-code-generator": [
    ('Enter the WiFi password, or choose "No password (open network)".', 'Escribe la contraseña del WiFi o elige "Sin contraseña (red abierta)".'),
    ("Enter your WiFi network name (SSID) first.", "Escribe primero el nombre de tu red WiFi (SSID)."),
    ("Your WiFi password", "Tu contraseña del WiFi"),
    ("WiFi network name (SSID)", "Nombre de la red WiFi (SSID)"),
    ("WiFi password", "Contraseña del WiFi"),
    ("No password (open network)", "Sin contraseña (red abierta)"),
    ("Security type", "Tipo de seguridad"),
    ("WPA / WPA2 (most home &amp; business routers)", "WPA / WPA2 (la mayoría de routers domésticos y de empresa)"),
    ("WEP (older routers)", "WEP (routers antiguos)"),
    ("Show password", "Mostrar contraseña"),
    ("Hidden network (SSID not broadcast)", "Red oculta (SSID no difundido)"),
    ("Download size", "Tamaño de descarga"),
    ("1024 × 1024 (best for print)", "1024 × 1024 (ideal para imprimir)"),
    ("📶 Generate WiFi QR Code", "📶 Generar código QR de WiFi"),
    ("⬇️ Download PNG", "⬇️ Descargar PNG"),
    ("The QR library could not load. Check your connection and try again.", "No se pudo cargar la librería QR. Revisa tu conexión e inténtalo de nuevo."),
    ("Encoded: ", "Codificado: "),
    ("WiFi QR code ready — scan it with your phone camera to test it.", "Código QR de WiFi listo — escanéalo con la cámara de tu móvil para probarlo."),
    ("Generate a WiFi QR code first, then download it.", "Genera primero un código QR de WiFi y luego descárgalo."),
    ("PNG downloaded ✔", "PNG descargado ✔"),
    ("e.g. CafeLuna_Guest", "p. ej. CafeLuna_Guest"),
],
"vcard-qr-code-generator": [
    ("Enter a phone number or an email, or the saved contact would be empty.", "Escribe un teléfono o un correo electrónico, o el contacto guardado quedaría vacío."),
    ("Enter your name first.", "Escribe primero tu nombre."),
    ("Company / organization (optional)", "Empresa u organización (opcional)"),
    ("Job title (optional)", "Cargo (opcional)"),
    ("Phone number", "Teléfono"),
    ("Website (optional)", "Sitio web (opcional)"),
    ("First name", "Nombre"),
    ("Last name", "Apellidos"),
    ("Download size", "Tamaño de descarga"),
    ("1024 × 1024 (best for print)", "1024 × 1024 (ideal para imprimir)"),
    ("👤 Generate vCard QR Code", "👤 Generar código QR vCard"),
    ("⬇️ Download PNG", "⬇️ Descargar PNG"),
    ("The QR library could not load. Check your connection and try again.", "No se pudo cargar la librería QR. Revisa tu conexión e inténtalo de nuevo."),
    ("Encoded: ", "Codificado: "),
    ("vCard QR code ready — scan it with your phone camera to test it.", "Código QR vCard listo — escanéalo con la cámara de tu móvil para probarlo."),
    ("Generate a vCard QR code first, then download it.", "Genera primero un código QR vCard y luego descárgalo."),
    ("PNG downloaded ✔", "PNG descargado ✔"),
    ("e.g. +1 555 014 8820", "p. ej. +34 612 345 678"),
    ("Real Estate Agent", "Agente inmobiliario"),
    ("e.g. ", "p. ej. "),
    ("Email", "Correo electrónico"),
],
"instagram-character-counter": [
    ("Feed preview (before \"… more\"):", "Vista previa (antes de \"… más\"):"),
    ("<em>more</em>", "<em>más</em>"),
    ("the whole caption shows — it is under the ~125-character fold.", "se muestra toda la descripción: está por debajo del corte de ~125 caracteres."),
    ("Caption — 2,200 character limit", "Descripción — límite de 2.200 caracteres"),
    ("Bio — 150 character limit", "Biografía — límite de 150 caracteres"),
    ("What are you writing?", "¿Qué estás escribiendo?"),
    ("Type or paste your Instagram caption here… e.g. Sunset sourdough, fresh out of the oven 🍞 Our Saturday bake is live — order before 6pm and skip the queue! Link in bio. #sourdough #bakery #freshbread #weekendbakes", "Escribe o pega aquí tu descripción de Instagram… p. ej. Pan de masa madre al atardecer, recién salido del horno 🍞 ¡Nuestra hornada del sábado ya está lista! Pide antes de las 18:00 y evita la cola. Enlace en la bio. #masamadre #panaderia #panfresco #hornadas"),
    ("Your draft", "Tu borrador"),
    ("Characters left", "Caracteres restantes"),
    ("Hashtags (max 30)", "Hashtags (máx. 30)"),
    ("Characters", "Caracteres"),
    ("Mentions", "Menciones"),
    ("Words", "Palabras"),
    ("📋 Copy draft", "📋 Copiar borrador"),
    ("🗑️ Clear", "🗑️ Limpiar"),
    ("Fits ✔ — ", "Cabe ✔ — "),
    (" characters left of ", " caracteres restantes de "),
    ("Over the limit by ", "Te pasas del límite por "),
    (" characters — shorten it before posting.", " caracteres — acórtalo antes de publicar."),
    ("Too many hashtags: ", "Demasiados hashtags: "),
    (" (Instagram allows 30 per post).", " (Instagram permite 30 por publicación)."),
    ("Feed preview:", "Vista previa:"),
    ("Nothing to copy yet.", "No hay nada que copiar todavía."),
    ("Draft copied ✔", "Borrador copiado ✔"),
],
"twitter-character-counter": [
    ("Type or paste your tweet here… e.g. Our new guide is live! Read how to compress images without losing quality: https://trytoolnova.com/guides/compress-images-without-losing-quality/ #photography", "Escribe o pega aquí tu tuit… p. ej. ¡Nuestra nueva guía ya está disponible! Aprende a comprimir imágenes sin perder calidad: https://trytoolnova.com/guides/compress-images-without-losing-quality/ #fotografía"),
    ("Your post draft", "Tu borrador de publicación"),
    ("X characters (links = 23)", "Caracteres en X (enlaces = 23)"),
    ("Characters left", "Caracteres restantes"),
    ("Characters typed", "Caracteres escritos"),
    ("Hashtags", "Hashtags"),
    ("Mentions", "Menciones"),
    ("Words", "Palabras"),
    ("🧵 Split into a thread", "🧵 Dividir en un hilo"),
    ("📋 Copy draft", "📋 Copiar borrador"),
    ("🗑️ Clear", "🗑️ Limpiar"),
    ("Fits on X ✔ — ", "Cabe en X ✔ — "),
    (" characters left (links counted as 23 each).", " caracteres restantes (cada enlace cuenta como 23)."),
    ("Over the limit by ", "Te pasas del límite por "),
    (" characters — trim it or split it into a thread below.", " caracteres — recórtalo o divídelo en un hilo abajo."),
    ("Type or paste a draft first.", "Escribe o pega primero un borrador."),
    ("This draft already fits in a single post — no thread needed.", "Este borrador ya cabe en una sola publicación: no necesitas un hilo."),
    ("Nothing to copy yet.", "No hay nada que copiar todavía."),
    ("Draft copied ✔", "Borrador copiado ✔"),
],
"hex-to-rgb": [
    ("That does not look like a hex code — try #0e7c86, FF5733, or a 3-digit code like #F53.", "Eso no parece un código hex: prueba con #0e7c86, FF5733 o un código de 3 dígitos como #F53."),
    ("Each RGB value must be a whole number from 0 to 255.", "Cada valor RGB debe ser un número entero entre 0 y 255."),
    ("Copy not supported in this browser — select the value manually.", "La copia no es compatible con este navegador: selecciona el valor manualmente."),
    ("HEX color code", "Código de color HEX"),
    ("#0e7c86 or FF5733", "#0e7c86 o FF5733"),
    ("Or pick a color:", "O elige un color:"),
    ("HEX (normalized)", "HEX (normalizado)"),
    ("Reverse: RGB → HEX", "Inverso: RGB → HEX"),
    ("📋 Copy RGB", "📋 Copiar RGB"),
    ("📋 Copy CSS", "📋 Copiar CSS"),
    ("RGB copied ✔", "RGB copiado ✔"),
    ("CSS copied ✔", "CSS copiado ✔"),
],
"rgb-to-hsl": [
    # NOTE: label-tag forms used for Red/Green/Blue so the replaces never
    # touch the JS ids rVal/gVal/bVal (same class of catch as the Oct 31 /
    # Nov 6 id-rename bugs). "RGB (input)" likewise via its span tag form.
    ("Each RGB value must be a whole number from 0 to 255.", "Cada valor RGB debe ser un número entero entre 0 y 255."),
    ("Hue must be 0–360 and saturation and lightness 0–100.", "El tono debe estar entre 0 y 360, y la saturación y la luminosidad entre 0 y 100."),
    ("Copy not supported in this browser — select the value manually.", "La copia no es compatible con este navegador: selecciona el valor manualmente."),
    ("RGB color", "Color RGB"),
    ('<label for="rRange" style="display:block;margin:0 0 4px">Red ', '<label for="rRange" style="display:block;margin:0 0 4px">Rojo '),
    ('<label for="gRange" style="display:block;margin:0 0 4px">Green ', '<label for="gRange" style="display:block;margin:0 0 4px">Verde '),
    ('<label for="bRange" style="display:block;margin:0 0 4px">Blue ', '<label for="bRange" style="display:block;margin:0 0 4px">Azul '),
    ("Or pick a color:", "O elige un color:"),
    ("<span>RGB (input)</span>", "<span>RGB (entrada)</span>"),
    ("Reverse: HSL → RGB", "Inverso: HSL → RGB"),
    ("📋 Copy HSL", "📋 Copiar HSL"),
    ("📋 Copy CSS", "📋 Copiar CSS"),
    ("HSL copied ✔", "HSL copiado ✔"),
    ("CSS copied ✔", "CSS copiado ✔"),
],
"rgb-to-hex": [
    ("Each RGB value must be a whole number from 0 to 255.", "Cada valor RGB debe ser un número entero entre 0 y 255."),
    ("That does not look like a hex code — try #FF5733, 0e7c86, or a 3-digit code like #F53.", "Eso no parece un código hex: prueba con #FF5733, 0e7c86 o un código de 3 dígitos como #F53."),
    ("Copy not supported in this browser — select the value manually.", "La copia no es compatible con este navegador: selecciona el valor manualmente."),
    ("RGB values (0–255)", "Valores RGB (0–255)"),
    ("Or pick a color:", "O elige un color:"),
    ("Reverse: HEX → RGB", "Inverso: HEX → RGB"),
    ("#FF5733 or 0e7c86", "#FF5733 o 0e7c86"),
    ("📋 Copy HEX", "📋 Copiar HEX"),
    ("📋 Copy CSS", "📋 Copiar CSS"),
    ("HEX copied ✔", "HEX copiado ✔"),
    ("CSS copied ✔", "CSS copiado ✔"),
],
}

def translate_toolbox(en_slug):
    ex = extract(os.path.join(BASE, en_slug, "index.html"))
    tb, sc = ex["toolbox"], ex["scripts"]
    for old, new in UI_MAP[en_slug]:
        tb = tb.replace(old, new)
        sc = sc.replace(old, new)
    return tb, sc, ex["head_srcs"]

# ---------------------------------------------------------------- chrome
def header_es(en_slug):
    return f"""<header class="site"><div class="wrap">
  <a class="logo" href="../../">⚡ Tool<span>Nova</span></a>
  <nav class="main"><a href="../">Inicio</a><a href="../../guides/">Guías</a><a href="../acerca-de/">Acerca de</a><a href="../contacto/">Contacto</a><a href="../privacidad/">Privacidad</a><a href="../../{en_slug}/">🌐 English</a></nav>
</div></header>"""

FOOTER_ES = """<footer class="site"><div class="wrap">
  <div class="cols">
    <div><h4>⚡ ToolNova</h4><p style="color:var(--muted);font-size:.92rem;max-width:260px">Herramientas online gratuitas para tareas de todos los días. Rápidas, privadas y sin registro.</p></div>
    <div><h4>Herramientas en español</h4><a href="../contador-de-palabras/">Contador de palabras</a><a href="../generador-de-contrasenas/">Generador de contraseñas</a><a href="../generador-codigo-qr/">Generador de código QR</a><a href="../eliminar-lineas-duplicadas/">Eliminar líneas duplicadas</a><a href="../conversor-mayusculas-minusculas/">Conversor de mayúsculas y minúsculas</a><a href="../generador-qr-wifi/">Generador de código QR WiFi</a><a href="../generador-qr-vcard/">Generador de código QR vCard</a><a href="../contador-caracteres-instagram/">Contador de caracteres de Instagram</a><a href="../contador-caracteres-twitter/">Contador de caracteres de X (Twitter)</a><a href="../hex-a-rgb/">Conversor de HEX a RGB</a></div>
    <div><h4>Guías</h4><a href="../../guides/strong-password-you-can-remember/">Strong Passwords You Can Remember</a><a href="../../guides/bmi-explained/">BMI Explained</a><a href="../../guides/compress-images-without-losing-quality/">Compress Images Without Losing Quality</a><a href="../../guides/how-to-create-strong-memorable-passwords/">How to Create Strong Memorable Passwords</a></div>
    <div><h4>Sitio</h4><a href="../acerca-de/">Acerca de</a><a href="../contacto/">Contacto</a><a href="../privacidad/">Política de privacidad</a><a href="../terminos/">Términos de uso</a><a href="../../disclaimer/">Aviso legal</a></div>
  </div>
  <p class="copy">© 2026 ToolNova. Todos los derechos reservados.</p>
</div></footer>"""

def json_ld(es_slug, en_slug, data):
    canon = BASEURL + "es/" + es_slug + "/"
    wa = {"@context": "https://schema.org", "@type": "WebApplication",
          "name": data["name"], "url": canon,
          "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any",
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList",
          "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Inicio",
               "item": BASEURL + "es/"},
              {"@type": "ListItem", "position": 2, "name": data["name"],
               "item": canon}]}
    fq = {"@context": "https://schema.org", "@type": "FAQPage",
          "mainEntity": [{"@type": "Question", "name": q,
                          "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}}
                         for q, a in data["faqs"]]}
    return wa, bc, fq

def build_es_page(es_slug, data):
    en_slug = data["en_slug"]
    toolbox, scripts, head_srcs = translate_toolbox(en_slug)
    wa, bc, fq = json_ld(es_slug, en_slug, data)
    faq_html = "\n    ".join(
        f'<div class="faq"><h3>{q}</h3><p>{a}</p></div>' for q, a in data["faqs"])
    related = "".join(
        f'<a href="../{s}/">{label}</a>' for s, label in data["related"])
    related += '<a href="../">🌐 Ver todas las herramientas en español</a>'
    sections = "\n    ".join(
        f"<h2>{h}</h2>\n    {body}" for h, body in data["sections"])
    head_srcs_html = "\n".join(head_srcs)
    canon = BASEURL + "es/" + es_slug + "/"
    en_canon = BASEURL + en_slug + "/"
    page = f"""<!DOCTYPE html>
<html lang="es">
<head>
{GA_HEAD}
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{data['title']}</title>
<meta name="description" content="{data['desc']}">
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="es" href="{canon}">
<link rel="alternate" hreflang="en" href="{en_canon}">
<link rel="alternate" hreflang="x-default" href="{en_canon}">
<link rel="stylesheet" href="../../style.css">
{head_srcs_html}
<script type="application/ld+json">
{json.dumps(wa, indent=0, ensure_ascii=False)}
</script>
<script type="application/ld+json">
{json.dumps(bc, indent=0, ensure_ascii=False)}
</script>
<script type="application/ld+json">
{json.dumps(fq, indent=0, ensure_ascii=False)}
</script>
<meta name="google-adsense-account" content="ca-pub-6536173144627720">
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-6536173144627720" crossorigin="anonymous"></script>
</head>
<body>
{header_es(en_slug)}

<div class="wrap">
  <p class="crumb"><a href="../">Inicio</a> › {data['name']}</p>
  <div class="pagehead">
    <h1>{data['h1']}</h1>
    <p class="lead">{data['lead']}</p>
  </div>

  {toolbox}

  <section class="block">
    {sections}
  </section>

  <section class="block">
    <h2>Preguntas frecuentes</h2>
    {faq_html}
    <h2>Herramientas relacionadas</h2>
    <div class="related">{related}</div>
  </section>
</div>

{FOOTER_ES}

{scripts}
</body>
</html>
"""
    out = os.path.join(BASE, "es", es_slug, "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(page)
    words = len(strip_tags(data["lead"] + " " + " ".join(b for _, b in data["sections"]) + " " + " ".join(q + a for q, a in data["faqs"])).split())
    print(f"es/{es_slug}: content words ≈ {words}")
    return out

# ---------------------------------------------------------------- content
# Natural Spanish copy written for Spanish-speaking users. NOT translations
# of the English pages: examples, questions and phrasing follow how people
# actually search and write in Spanish.
ES_TOOLS = {}

ES_TOOLS["contador-de-palabras"] = {
"en_slug": "word-counter",
"name": "Contador de palabras", "h1": "Contador de palabras",
"title": "Contador de palabras online gratis | ToolNova",
"desc": "Cuenta palabras, caracteres, oraciones y párrafos al instante, con tiempo de lectura y de exposición. Gratis, sin registro y sin subir tu texto a ningún servidor.",
"lead": "Pega o escribe cualquier texto y observa cómo se actualizan los números en vivo: palabras, caracteres, oraciones, párrafos, tiempo de lectura, tiempo de exposición y hasta la palabra más larga. Es el contador al que acudir cuando un ensayo tiene un límite estricto, una publicación se está alargando o una presentación debe caber en cinco minutos.",
"sections": [
("Más que un simple conteo de palabras",
"""<p>Un simple conteo de palabras es solo la mitad de la historia. Este contador muestra ocho estadísticas en vivo a la vez: <strong>palabras, caracteres, caracteres sin espacios, oraciones, párrafos, tiempo de lectura estimado, tiempo de exposición estimado</strong> y la palabra más larga de tu texto. Cada una responde a una pregunta distinta. Los caracteres importan cuando un formulario, un tuit o una descripción recortan tu texto a una longitud fija. El tiempo de lectura le dice a un bloguero cuánto retendrá su artículo a un visitante. El tiempo de exposición — calculado a un ritmo más lento de 130 palabras por minuto, porque hablar es más lento que leer — es el que de verdad necesitan presentadores y creadores de video.</p>
<p>¿Quién lo usa más? Estudiantes que trabajan con límites de 500, 1.500 o 3.000 palabras. Redactores y traductores que cobran por palabra y necesitan una cifra en la que ambas partes confíen. Personas que buscan trabajo y ajustan una carta de presentación a una sola página. Gestores de redes sociales que revisan una publicación antes de que se corte. Y oradores de todo tipo — profesores, estudiantes que defienden una tesis, cualquiera que grabe una locución — que planifican en minutos, no en palabras.</p>"""),
("Cómo usar el contador de palabras",
"""<ol>
<li>Haz clic en el cuadro y empieza a escribir, o pega texto desde Word, Google Docs, un correo — desde donde sea.</li>
<li>Lee las estadísticas bajo el cuadro. Se actualizan al instante con cada tecla; no hay ningún botón de "contar" que pulsar.</li>
<li>Edita directamente en el cuadro para recortar o ampliar tu texto hasta que los números coincidan con tu objetivo.</li>
<li>Usa "Limpiar texto" cuando termines: todo desaparece, porque nada se guardó nunca.</li>
</ol>"""),
("Ejemplo práctico",
"""<div class="example"><p>Imagina que escribes un ensayo para una beca con un límite de <strong>1.200 palabras</strong>. Pegas tu borrador y el contador muestra <strong>1.247 palabras, 7.480 caracteres, 52 oraciones, 6 minutos de lectura y 10 minutos de exposición</strong>.</p>
<p>Dos cosas saltan a la vista. Primero, te pasas por 47 palabras: unas cuatro oraciones promedio que recortar. Segundo, 1.247 palabras en 52 oraciones son unas 24 palabras por oración, lo que se lee un poco pesado; dividir las oraciones más largas hace que el ensayo se sienta más ligero sin cambiar su longitud. Diez minutos después has recortado el relleno, el contador muestra 1.196 palabras y estás dentro del límite con margen de sobra.</p></div>"""),
("Consejos para que los números trabajen para ti",
"""<ul>
<li><strong>Planifica artículos por tiempo de lectura.</strong> Muchos lectores terminan con gusto un artículo de 5 a 7 minutos, pero abandonan uno de 20. Revisar el tiempo de lectura antes de publicar te dice cuál de los dos has escrito.</li>
<li><strong>Revisa los caracteres antes de pegar en un formulario.</strong> Los portales de solicitudes y las plataformas de anuncios cuentan caracteres — normalmente incluyendo espacios — y cortan en silencio todo lo que sobra.</li>
<li><strong>Recorta por oraciones, no por palabras.</strong> Eliminar una oración débil quita 20 palabras sin dolor. Recortar palabras sueltas de cuarenta oraciones solo hace que el texto suene entrecortado.</li>
<li><strong>Vuelve a contar después de cada edición seria.</strong> Una "pequeña" reescritura añade habitualmente un 10% a un borrador. El contador en vivo te mantiene honesto.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Suponer que todas las herramientas cuentan igual.</strong> Este contador trata como palabra cualquier cosa separada por espacios: "bienvenido" es una palabra, "2026" es una palabra, y también lo es un enlace suelto. Los procesadores de texto a veces suman además cuadros de texto, notas al pie y notas finales, por eso los totales pueden diferir ligeramente.</li>
<li><strong>Olvidar que los espacios cuentan como caracteres.</strong> Si un límite dice 160 caracteres, los espacios forman parte de él. Por eso este contador muestra ambas cifras lado a lado.</li>
<li><strong>Pegar texto confidencial en herramientas que lo suben a un servidor.</strong> Algunos contadores envían tu texto a un servidor. Este cuenta localmente en tu navegador — pero es un hábito que vale la pena revisar en cualquier sitio.</li>
</ul>"""),
],
"faqs": [
("¿Cómo decide el contador qué cuenta como palabra?", "Cualquier secuencia de caracteres separada por espacios cuenta como una palabra: «bienvenido» es una palabra, «2026» es una palabra, y también lo es un enlace suelto. Es la misma regla simple que aplican la mayoría de editores y profesores, por eso el total coincide con lo que la gente espera."),
("¿Cómo se calculan el tiempo de lectura y el tiempo de exposición?", "El tiempo de lectura supone una velocidad media de lectura silenciosa de 200 palabras por minuto. El tiempo de exposición usa 130 palabras por minuto, un ritmo natural y claro para presentaciones y locuciones. Un guion de 650 palabras dura, por tanto, unos 5 minutos hablado en voz alta."),
("¿Mi texto se sube o se guarda en algún sitio?", "No. El conteo ocurre en tu navegador con JavaScript en el momento en que escribes. Cierra la pestaña y el texto desaparece: nada se transmite ni se guarda en ningún servidor."),
("¿Por qué mi conteo difiere ligeramente del de Word o Google Docs?", "Los procesadores de texto pueden contar también palabras en cuadros de texto, encabezados, notas al pie y notas finales, y tratan de forma distinta algunas frases con guiones y símbolos. Diferencias de unas pocas palabras en un documento largo son normales; para un límite estricto, deja siempre un pequeño margen de seguridad."),
("¿Hay una longitud máxima de texto?", "No hay un límite establecido. Incluso textos de la longitud de un libro se cuentan al instante, aunque en un teléfono muy antiguo un pegado enorme podría tardar un momento en procesarse."),
("¿Puedo usarlo para tuits y publicaciones en redes sociales?", "Sí: observa la cifra de Caracteres. Por ejemplo, una publicación estándar en X permite 280 caracteres; el contador se actualiza en vivo para que puedas recortar antes de publicar, no después."),
],
"related": [("contador-de-palabras-para-ensayos", "Contador de palabras para ensayos"), ("generador-de-contrasenas", "Generador de contraseñas"), ("generador-codigo-qr", "Generador de código QR"), ("eliminar-lineas-duplicadas", "Eliminar líneas duplicadas"), ("conversor-mayusculas-minusculas", "Conversor de mayúsculas y minúsculas"), ("ordenar-lineas-alfabeticamente", "Ordenar líneas alfabéticamente"), ("eliminar-saltos-de-linea", "Eliminar saltos de línea")],
}

ES_TOOLS["generador-de-contrasenas"] = {
"en_slug": "password-generator",
"name": "Generador de contraseñas", "h1": "Generador de contraseñas",
"title": "Generador de contraseñas seguras online gratis | ToolNova",
"desc": "Crea contraseñas fuertes y realmente aleatorias con la longitud y la mezcla de caracteres que elijas, generadas en tu propio dispositivo y sin enviarse a ningún servidor.",
"lead": "Crea contraseñas fuertes y realmente aleatorias con la longitud y la mezcla de caracteres que elijas, generadas en tu propio dispositivo y sin enviarse jamás a ningún servidor. Si todavía reutilizas una o dos contraseñas en todas tus cuentas (la mayoría de la gente lo hace), esta es la solución de cinco segundos.",
"sections": [
("Por qué lo aleatorio vence a lo ingenioso",
"""<p>Las personas somos terribles siendo aleatorias. Pide a cien personas que inventen una contraseña "ingeniosa" y obtendrás estaciones del año, equipos de fútbol, recorridos de teclado como <em>qwerty123</em> y una mayúscula al inicio con un número y un signo de exclamación al final. Los atacantes lo saben. Su software de descifrado prueba exactamente esos patrones primero, miles de millones de veces por segundo, usando listas de contraseñas reales filtradas en brechas anteriores. Los informes de brechas del sector llevan años atribuyendo la mayoría de los accesos no autorizados a credenciales débiles, robadas o reutilizadas: la contraseña ingeniosa se siente segura y no lo es.</p>
<p>Una contraseña generada por máquina no tiene ningún patrón que adivinar. No se basa en tu cumpleaños, tu mascota ni en ninguna palabra de diccionario, y el generador de esta página usa el generador aleatorio criptográficamente seguro de tu navegador — la misma clase de aleatoriedad en la que confían los sistemas operativos — en lugar de matemáticas simples y predecibles. Lo único que se interpone entre un atacante y una cuenta protegida así es la fuerza bruta: probar todas las combinaciones posibles. Haz la contraseña lo bastante larga y eso dejará de ser una amenaza realista.</p>"""),
("Cómo usar el generador de contraseñas",
"""<ol>
<li>Elige una longitud. Dieciséis caracteres es el valor por defecto y un buen mínimo; usa 20 o más para el correo, la banca y todo aquello que odiarías perder.</li>
<li>Marca los tipos de caracteres que quieres: minúsculas, mayúsculas, números y símbolos. Déjalos todos activos a menos que un sitio web rechace los símbolos.</li>
<li>Haz clic en "Generar nueva contraseña". ¿No te gusta? Genera otra: cada clic es un resultado nuevo e independiente, realmente aleatorio.</li>
<li>Copia la contraseña directamente en el formulario de registro y en tu gestor de contraseñas al mismo tiempo. Nunca la dejes solo en el portapapeles.</li>
</ol>"""),
("Ejemplo práctico: por qué gana la longitud",
"""<div class="example"><p>Compara dos contraseñas. Una contraseña de 8 caracteres usando solo minúsculas tiene 26<sup>8</sup> combinaciones posibles: unos 200.000 millones. Suena mucho hasta que sabes que un equipo moderno de descifrado prueba alrededor de 10.000 millones de intentos por segundo: se agota en unos <strong>20 segundos</strong>.</p>
<p>Ahora toma una contraseña de 16 caracteres de este generador con todos los tipos de caracteres activos (unos 95 caracteres posibles por posición). Eso es aproximadamente 2<sup>105</sup> combinaciones: la herramienta lo muestra como unos 105 bits de entropía. Al mismo ritmo de 10.000 millones de intentos por segundo, descifrarla llevaría del orden de <strong>100 billones de años</strong>. Duplicar la longitud no duplicó la seguridad; la multiplicó por un factor astronómico. Por eso todos los expertos dan el mismo consejo: primero la longitud, todo lo demás después.</p></div>"""),
("Consejos para contraseñas que de verdad te protejan",
"""<ul>
<li><strong>Una contraseña por cuenta, sin excepciones.</strong> Cuando un sitio filtra datos, solo esa cuenta queda expuesta. Reutilizar es como una cuenta olvidada de un foro se convierte en una cuenta de correo hackeada.</li>
<li><strong>Usa un gestor de contraseñas.</strong> Nunca se pensó que memorizaras 60 contraseñas aleatorias. Un gestor las recuerda; tú recuerdas una sola contraseña maestra fuerte.</li>
<li><strong>Activa la autenticación en dos pasos (2FA)</strong> para el correo, la banca y las redes sociales. Una contraseña robada por sí sola ya no bastará para entrar.</li>
<li><strong>Cambia una contraseña cuando haya un motivo</strong>: un aviso de brecha, una cuenta compartida, un dispositivo perdido. Los cambios forzados por rutina empujan a la gente de vuelta a patrones predecibles.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>"Personalizar" una contraseña generada.</strong> Cambiarla por tus iniciales o tu año de nacimiento reintroduce exactamente los patrones que los atacantes prueban primero. Úsala tal como se generó.</li>
<li><strong>Guardarla en una app de notas o en una foto.</strong> Las notas simples no están cifradas y se sincronizan en todas partes. Si aún no está en un gestor de contraseñas, escríbela en papel guardado en un lugar seguro, nunca en un mensaje de chat para ti mismo.</li>
<li><strong>Generarla y perderla.</strong> Guarda la contraseña en la cuenta y en tu gestor en la misma sesión. Una contraseña brillante que no puedes recuperar es solo una puerta cerrada.</li>
<li><strong>Usar la contraseña de tu correo en cualquier otro sitio.</strong> Tu bandeja de entrada es la llave maestra: allí llegan los restablecimientos de todo lo demás. Dale tu contraseña más larga y única de todas.</li>
</ul>"""),
],
"faqs": [
("¿Las contraseñas son realmente aleatorias?", "Sí. El generador construye cada contraseña con el generador de números aleatorios criptográficamente seguro de tu navegador (la API Web Crypto), no con Math.random. Ningún par de clics produce resultados relacionados, y nada se elige de una lista."),
("¿ToolNova ve o guarda mi contraseña?", "No. La generación ocurre por completo en tu dispositivo. La contraseña nunca se transmite, se registra ni se guarda: cierra la pestaña y solo existirá donde tú la guardaste."),
("¿Qué longitud debo elegir?", "Dieciséis caracteres es un buen mínimo para el día a día. Usa de 20 a 24 para tu correo, tu banca y tus cuentas principales. Algunos sistemas antiguos limitan las contraseñas a 16 o incluso 12 caracteres: en ese caso usa el máximo permitido con todos los tipos de caracteres activos."),
("¿Debo incluir símbolos?", "Si el sitio los permite, sí: los símbolos amplían el conjunto de caracteres posibles y añaden fuerza. Si un sitio rechaza los símbolos (algunos bancos lo hacen), desactívalos y añade unos cuantos caracteres más de longitud para compensar."),
("¿Cada cuánto debo cambiar mis contraseñas?", "La orientación actual de organismos como el NIST es: cambiar ante evidencia de compromiso, no por calendario. Una contraseña larga, única y aleatoria puede permanecer segura durante años."),
("¿Puedo usarlo para mi Wi-Fi o mi router?", "Por supuesto, y deberías. Las contraseñas por defecto de los routers vienen impresas en manuales y son ampliamente conocidas. Una contraseña generada de 20 caracteres, guardada en tu gestor, es una guardiana mucho mejor."),
],
"related": [("contador-de-palabras", "Contador de palabras"), ("generador-codigo-qr", "Generador de código QR"), ("eliminar-lineas-duplicadas", "Eliminar líneas duplicadas"), ("conversor-mayusculas-minusculas", "Conversor de mayúsculas y minúsculas")],
}

ES_TOOLS["generador-codigo-qr"] = {
"en_slug": "qr-code-generator",
"name": "Generador de código QR", "h1": "Generador de código QR",
"title": "Generador de códigos QR gratis online | ToolNova",
"desc": "Convierte cualquier enlace o texto en un código QR limpio y escaneable en segundos y descárgalo en PNG para menús, folletos, tarjetas de visita, empaques y carteles. Sin cuentas, sin límites de escaneo y sin caducidad.",
"lead": "Convierte cualquier enlace o texto en un código QR limpio y escaneable en segundos, y descárgalo en PNG para menús, folletos, tarjetas de visita, empaques y carteles. Sin cuenta, sin límites de escaneo y sin fechas de caducidad, porque el código lleva tu información dentro de sí mismo.",
"sections": [
("Qué es realmente un código QR",
"""<p>Un código QR es un código de barras bidimensional: los cuadros blancos y negros codifican tu texto directamente en la imagen. Cuando la cámara de un teléfono lee el patrón, recupera exactamente lo que pusiste, casi siempre una dirección web. Ese diseño tiene una consecuencia que a la gente le encanta: un código QR generado aquí es <strong>estático</strong>. No pasa por ToolNova ni por ningún servicio intermediario, así que no hay nada que caduque, ninguna suscripción que lo mantenga vivo y ningún límite de escaneos. El código que descargues hoy seguirá funcionando dentro de diez años, siempre que la página a la que apunte siga existiendo.</p>
<p>¿Quién lo usa? Restaurantes que ponen menús digitales en las mesas. Cafeterías que comparten los datos del Wi-Fi sin una pizarra llena de errores. Tiendas que enlazan a su página de reseñas en Google: los escaneos suben porque los clientes ya no tienen que escribir una dirección larga. Inmobiliarias en carteles de venta, profesores en hojas de trabajo, organizadores de eventos que enlazan formularios de confirmación, puestos de mercado que aceptan pagos. En cualquier lugar donde una URL larga, una contraseña o un conjunto de datos de otro modo se leería en voz alta o se escribiría a mano, un código QR se gana su espacio.</p>"""),
("Cómo usar el generador de código QR",
"""<ol>
<li>Escribe o pega la URL o el texto que debe contener el código. Para un sitio web, incluye la dirección completa empezando por https://.</li>
<li>Elige un tamaño. El tamaño controla la resolución de la imagen descargada: 512 × 512 sirve para documentos y pantallas; elige 1024 × 1024 para cualquier cosa que imprimas en grande. En la pantalla de tu teléfono la vista previa siempre se muestra a un tamaño fijo y cómodo.</li>
<li>Haz clic en "Generar código QR" y pruébalo de inmediato: apunta la cámara de tu propio teléfono a la pantalla y confirma que abre el destino correcto.</li>
<li>Haz clic en "Descargar PNG". El archivo viene con un borde blanco limpio (la "zona de silencio") ya incluido, que los escáneres necesitan para leer el código con fiabilidad.</li>
</ol>"""),
("Ejemplo práctico",
"""<div class="example"><p>Una pequeña panadería quiere que sus clientes dejen reseñas en Google. El enlace de reseñas es una maraña de 60 caracteres que nadie escribirá jamás. La dueña lo pega aquí, genera un código a 1024 × 1024, descarga el PNG y lo imprime en una tarjetita para el mostrador: "¿Te gustó tu pastel? Escanea para dejarnos una reseña."</p>
<p>Resultado: en lugar de esperar que la gente busque la panadería más tarde (no lo hacen), la reseña queda a dos toques mientras la experiencia está fresca. La misma tarjeta funciona para siempre: no hay ninguna cuota mensual que mantenga vivo el código, porque el enlace vive dentro de los cuadros impresos. Si la panadería cambia alguna vez el enlace, simplemente genera e imprime una tarjeta nueva.</p></div>"""),
("Consejos para códigos QR que escaneen a la primera",
"""<ul>
<li><strong>Mantén el destino corto.</strong> Cuanto más texto contenga un código, más denso y difícil de escanear se vuelve. Usa una URL corta cuando puedas y nunca codifiques un párrafo entero.</li>
<li><strong>Respeta la zona de silencio.</strong> Los escáneres necesitan ese margen blanco vacío alrededor del código. No lo recortes ni imprimas el código sobre un fondo recargado u oscuro.</li>
<li><strong>Adapta el tamaño a la distancia de escaneo.</strong> Una regla útil es la proporción 10:1: un código escaneado desde 1 metro de distancia debe medir al menos 10 cm de ancho. Las tarjetas de mesa pueden ser pequeñas (alrededor de 2,5 cm como mínimo); los carteles deben ser mucho más grandes.</li>
<li><strong>Prueba siempre la impresión final.</strong> Escanea la pieza realmente impresa, con la luz del lugar donde vivirá, antes de pedir 500 copias.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Codificar un enlace que luego muere.</strong> El código nunca caduca, pero la página que abre sí puede desaparecer. Apunta los códigos a direcciones que controles y mantenlas vivas: un código escaneado que aterriza en un error 404 es un cliente perdido.</li>
<li><strong>Cambiar el destino después de imprimir.</strong> Con un código estático, el contenido queda fijado en el momento de imprimir. Si necesitas destinos cambiables, para eso existen los servicios de QR dinámico (de pago): para la mayoría de menús, tarjetas y carteles, el estático es más simple y gratis para siempre.</li>
<li><strong>Invertir los colores.</strong> Los códigos están diseñados oscuros sobre claro. Los cuadros blancos sobre fondo negro fallan en muchos escáneres.</li>
<li><strong>Colocar códigos fuera de alcance.</strong> Un código precioso en una ventana demasiado alta para escanear, o detrás de un cristal reflectante, no ayuda a nadie. Piensa dónde estará realmente el teléfono.</li>
</ul>"""),
],
"faqs": [
("¿Los códigos QR caducan?", "No. El código codifica tu texto o URL directamente en la imagen, así que funciona para siempre: no hay ningún servicio en el medio que pueda apagarlo. Lo único que puede romperse es el destino en sí, si cambia o desaparece."),
("¿Qué tamaño debo elegir?", "La vista previa siempre se muestra a un tamaño cómodo en pantalla; el tamaño que eliges es la resolución del PNG descargado. 256 sirve para una pantalla o un documento, 512 cubre la mayoría de usos y 1024 da a las imprentas bordes nítidos para carteles y señalización."),
("¿Puedo hacer un código QR para el Wi-Fi o un número de teléfono?", "Sí. Pega cualquier texto y el escáner leerá exactamente eso. Para un número de teléfono usa el formato tel: (por ejemplo tel:+34612345678); el texto plano sirve para notas, números de serie e instrucciones."),
("¿Hay un límite de escaneos para mi código?", "Ninguno. Los escaneos no pasan por ToolNova, así que no hay seguimiento, ni contador ni límite."),
("¿Por qué mi código se ve borroso al imprimirlo en grande?", "Probablemente descargaste el tamaño pequeño de 256 y lo estiraste. Vuelve a generarlo a 1024 × 1024 para impresión: los cuadros se mantienen nítidos en tamaños de cartel."),
("¿Puedo poner mi logo en el centro del código?", "No con este generador: produce códigos limpios y estándar. Si añades un logo tú mismo en un editor de imágenes, mantenlo pequeño y centrado, y prueba a escanear el resultado a fondo; cubrir demasiados cuadros hace que los códigos sean ilegibles."),
],
"related": [("contador-de-palabras", "Contador de palabras"), ("generador-de-contrasenas", "Generador de contraseñas"), ("eliminar-lineas-duplicadas", "Eliminar líneas duplicadas"), ("conversor-mayusculas-minusculas", "Conversor de mayúsculas y minúsculas"), ("generador-codigo-qr-transparente", "Generador de código QR transparente")],
}

ES_TOOLS["generador-codigo-qr-transparente"] = {
"en_slug": "transparent-qr-code-generator",
"name": "Generador de código QR transparente", "h1": "Generador de código QR transparente",
"title": "Generador de código QR transparente gratis online | ToolNova",
"desc": "Crea un código QR con fondo transparente y descárgalo en PNG: sin caja blanca, listo para tus colores de marca, fotos, empaques y carteles. Gratis, al instante y sin registro.",
"lead": "Un código QR normal viene con una caja blanca alrededor: en una página blanca no se nota, pero en cualquier otro sitio estropea el diseño. Esta herramienta crea un código QR con un fondo realmente <strong>transparente</strong>, para que se asiente limpio sobre tu color de marca, una foto, un empaque o un cartel. Elige el color de los cuadros, descarga un PNG transparente y pruébalo sobre el fondo real. Gratis, al instante, <strong>100 % local en tu navegador · sin registro</strong>.",
"sections": [
("Por qué un código QR transparente vence a la caja blanca",
"""<p>Todos los generadores de QR habituales te entregan el código sobre un fondo blanco. En un documento blanco eso es invisible; en cualquier otra cosa es un rectángulo blanco estampado sobre tu diseño. Un menú impreso en papel crema, una tarjeta de fidelización en el verde de tu marca, una etiqueta de producto, una foto en un cartel, la cabecera oscura de una web: la caja blanca pelea con todos ellos, y el arreglo habitual (recortarla en un editor) corre el riesgo de cortar la zona de silencio que el escáner necesita.</p>
<p>Un código QR transparente elimina la caja en lugar de esconderla. Los cuadros oscuros son la única parte opaca de la imagen; todo lo demás — los huecos entre cuadros y la zona de silencio alrededor del código — es transparente, así que tu color, tu foto o tu patrón se ven tal como los diseñaste. El código sigue escaneando igual, porque un escáner solo se fija en los cuadros oscuros contra un fondo más claro, no en de qué color sea ese fondo.</p>"""),
("Cómo funciona la transparencia (y qué no cambia)",
"""<p>La descarga es un PNG con <strong>canal alfa</strong>: el canal extra de una imagen RGBA de 32 bits que guarda lo transparente que es cada píxel. Cada cuadro del código es totalmente opaco (alfa 255); todos los demás píxeles son totalmente transparentes (alfa 0). Los editores de imagen, los navegadores y las herramientas de diseño lo entienden, por eso el mismo archivo cae limpio sobre una capa de color en Canva, Photoshop, un documento de Word o una página web.</p>
<p>Hay dos cosas que no cambian. Primero, la <strong>zona de silencio</strong> — el margen libre que los escáneres necesitan alrededor del código — sigue ahí, con al menos 4 módulos de ancho; es transparente en lugar de blanca, pero sigue siendo espacio vacío, así que mantenla libre de texto y gráficos. Segundo, el código es <strong>estático</strong>: tu texto o URL se codifica directamente en los cuadros, sin ningún servicio en el medio, así que nunca caduca y no hay límite de escaneos. Y una regla de formato: la transparencia solo sobrevive como PNG. El JPEG no tiene canal alfa, así que una versión JPG volvería con el fondo blanco (o negro) — por eso esta herramienta descarga solo PNG.</p>"""),
("Cómo usar el generador de código QR transparente",
"""<ol>
<li>Escribe o pega la URL o el texto que debe contener el código. Para un sitio web, incluye la dirección completa empezando por https://.</li>
<li>Elige un tamaño. El tamaño controla la resolución del PNG descargado: 512 × 512 sirve para pantallas y documentos; elige 1024 × 1024 para cualquier cosa que imprimas en grande.</li>
<li>Elige el color de los cuadros. El negro escanea mejor en todas partes; el verde azulado oscuro, el pizarra o el óxido también funcionan si combinan con tu marca. Evita los colores claros: los escáneres necesitan un contraste fuerte de oscuro sobre claro.</li>
<li>Haz clic en «Generar código QR», revisa la vista previa sobre el damero y luego haz clic en «Descargar PNG transparente». Coloca el archivo sobre tu fondo real y escánealo de prueba con tu propio teléfono antes de imprimir una tirada.</li>
</ol>"""),
("Ejemplo práctico",
"""<div class="example"><p>Una cafetería imprime tarjetas de fidelización en su verde de marca y quiere un código QR que enlace a su menú, sin ninguna caja blanca que arruine la tarjeta. El enlace del menú es <strong>https://trytoolnova.com/</strong>: 24 caracteres. Con el nivel de corrección de errores M eso se codifica como un <strong>código de Versión 3: 29 × 29 cuadros</strong>.</p>
<p>La dueña lo genera aquí a 512 × 512 con los cuadros en verde azulado oscuro (#0e7c86, el verde de ToolNova). La descarga es un <strong>PNG transparente de 574 × 574 px</strong>: el código de 512 px más una zona de silencio transparente de 31 px por cada lado (el 6 % de 512). Al colocarlo sobre la tarjeta verde en un editor, el color de la tarjeta se ve directamente a través de los huecos y del margen; los cuadros verde oscuro destacan con claridad sobre él. Un escaneo de prueba desde el teléfono de un cliente confirma que abre el menú, y la tarjeta pasa a imprenta.</p></div>"""),
("Consejos para códigos QR que escaneen sobre cualquier fondo",
"""<ul>
<li><strong>Prueba sobre el fondo real, no sobre blanco.</strong> Genera el código, colócalo sobre el color o la foto reales y escanea esa versión. Un código que escanea de maravilla sobre blanco puede fallar sobre un fondo oscuro o recargado.</li>
<li><strong>Mantén claro el fondo detrás de los cuadros.</strong> Los cuadros deben ser claramente más oscuros que lo que se ve a través de ellos. Los cuadros negros sobre un color pálido funcionan; los cuadros negros sobre una foto oscura, no.</li>
<li><strong>Adapta el tamaño a la distancia de escaneo.</strong> Una regla útil es la proporción 10:1: un código escaneado desde 1 metro de distancia debe medir al menos 10 cm de ancho. Las tarjetas de mesa pueden ser pequeñas (alrededor de 2 cm / 1 pulgada como mínimo); los carteles deben ser mucho más grandes.</li>
<li><strong>Nunca recortes la zona de silencio.</strong> Parece espacio vacío, pero los escáneres necesitan esos 4 módulos despejados alrededor del código. La descarga ya la incluye: déjala como está.</li>
<li><strong>Usa 1024 × 1024 para imprimir.</strong> Los códigos pequeños estirados se ven borrosos, y los cuadros borrosos fallan. Imprime desde el tamaño mayor; no cuesta nada.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Poner un código transparente sobre un fondo oscuro.</strong> La transparencia no es magia: los cuadros siguen necesitando una superficie clara detrás. Si tu diseño es oscuro, pon primero un panel claro detrás del código.</li>
<li><strong>Elegir un color claro bonito para los cuadros.</strong> El amarillo, el gris pálido y los tonos pastel se ven bien en el editor y fallan en el mundo real, sobre todo con poca luz. Si quieres color, ve a por uno oscuro.</li>
<li><strong>Guardar el PNG como JPG «para que pese menos».</strong> El JPG no puede guardar transparencia: el fondo vuelve blanco (o negro) y has perdido todo el sentido del archivo.</li>
<li><strong>Colocar el código sobre una foto recargada.</strong> Las caras, el texto y los patrones fuertes que se ven a través de los huecos confunden a los escáneres. Pon el código sobre una zona lisa de la imagen, o sobre un panel sólido.</li>
<li><strong>Imprimir sin un escaneo de prueba.</strong> Escanea la pieza terminada — sobre su fondo real, con la luz del lugar donde vivirá — antes de pedir 500 copias.</li>
</ul>"""),
],
"faqs": [
("¿Qué es un código QR transparente?", "Un código QR estándar guardado como PNG con canal alfa: los cuadros oscuros son totalmente opacos y todo lo demás — incluida la zona de silencio alrededor del código — es transparente. Colócalo sobre un fondo de color, una foto o un empaque y el diseño se verá a través, en lugar de una caja blanca."),
("¿Un código QR transparente sigue escaneando?", "Sí, siempre que la superficie de detrás sea lo bastante clara. Los escáneres leen cuadros oscuros contra un fondo claro: el fondo puede ser un color o una foto, no tiene por qué ser blanco. Escanea el código de prueba sobre el fondo real antes de imprimirlo, porque un fondo oscuro o recargado detrás de los cuadros hará que falle."),
("¿Por qué mi código QR transparente se ve blanco en algunas aplicaciones?", "Muchos visores de imágenes y aplicaciones de chat rellenan las zonas transparentes con blanco solo para mostrarlas; el archivo en sí sigue siendo transparente. Ábrelo en un editor de imágenes, o colócalo sobre un fondo de color, y verás cómo el fondo se transparenta. La vista previa de damero de esta página muestra la transparencia real."),
("¿Puedo cambiar el color de los cuadros del código QR?", "Sí: usa el selector de color de arriba. Quédate con colores oscuros (negro, azul marino, verde azulado oscuro o marrón oscuro) porque los escáneres necesitan un contraste fuerte contra el fondo. Los colores claros como el amarillo o el gris pálido quedan bonitos, pero a menudo no escanean, sobre todo con poca luz."),
("¿Por qué no puedo descargarlo como JPG?", "El JPEG no tiene canal alfa, así que no puede guardar transparencia: guardar una imagen transparente como JPG rellenaría el fondo de blanco (o de negro). El PNG es el formato que conserva las zonas transparentes, por eso esta herramienta descarga un PNG."),
("¿Los códigos QR transparentes caducan?", "No. El código es estático: codifica tu texto o URL directamente en los cuadros, sin ningún servicio en el medio. Funciona para siempre, siempre que la página a la que apunte siga activa. No hay suscripción, no hay límite de escaneos y nada que renovar."),
("¿A qué tamaño debo imprimir un código QR transparente?", "Usa la regla 10:1: un código escaneado desde 1 metro de distancia debe medir al menos 10 cm de ancho. Para escaneos de cerca (una tarjeta de visita o una etiqueta de producto en la mano) unos 2 cm / 1 pulgada son el mínimo práctico. Descarga a 1024 × 1024 para cualquier cosa que vayas a imprimir, para que los cuadros se mantengan nítidos."),
],
"related": [("generador-codigo-qr", "Generador de código QR"), ("generador-qr-wifi", "Generador de código QR WiFi"), ("generador-qr-vcard", "Generador de código QR vCard"), ("compresor-de-imagenes", "Compresor de imágenes")],
}

ES_TOOLS["eliminar-lineas-duplicadas"] = {
"en_slug": "remove-duplicate-lines",
"name": "Eliminar líneas duplicadas", "h1": "Eliminar líneas duplicadas",
"title": "Eliminar líneas duplicadas online gratis | ToolNova",
"desc": "Pega una lista y elimina las líneas repetidas en un clic, con opciones para ordenar, ignorar mayúsculas, quitar espacios y líneas vacías. Gratis, sin registro y sin subir tus datos.",
"lead": "Pega una lista y elimina las líneas repetidas en un clic, con opciones para ordenar de la A a la Z, ignorar mayúsculas y minúsculas, quitar espacios y eliminar líneas vacías. Para cualquiera que haya copiado una lista de correos, nombres o enlaces y haya descubierto que la mitad está repetida.",
"sections": [
("Listas limpias en segundos",
"""<p>Las listas duplicadas aparecen en todas partes: correos exportados de dos sistemas distintos, nombres copiados de varias hojas de cálculo, etiquetas pegadas desde un documento viejo, enlaces recogidos durante semanas de investigación. Limpiarlas a mano es lento y propenso a errores: el ojo pasa por alto la tercera copia de un elemento que ya vio dos veces. Esta herramienta compara cada línea con las anteriores y conserva solo la primera aparición de cada una, contando en vivo cuántas líneas había, cuántas únicas quedan y cuántas se eliminaron.</p>
<p>¿Quién la usa? Gestores de correo que preparan un envío y no quieren escribir dos veces a la misma persona. Profesores que combinan listas de alumnos de varios grupos. Tiendas online que depuran catálogos y códigos. Investigadores que unen bibliografías. Y cualquiera que haya pegado una lista en Excel, haya buscado "Quitar duplicados" entre los menús y haya pensado que debería existir algo más rápido para una lista simple.</p>"""),
("Cómo usar la herramienta",
"""<ol>
<li>Pega tu lista en el cuadro superior, un elemento por línea.</li>
<li>Marca las opciones que necesites: ordenar A → Z, ignorar mayúsculas y minúsculas, quitar espacios y eliminar líneas vacías (estas dos últimas vienen activadas).</li>
<li>Haz clic en "Eliminar duplicados" y lee el resultado en el cuadro inferior, con el conteo de líneas antes, únicas y eliminadas.</li>
<li>Copia la lista limpia con "Copiar resultado" y pégala donde la necesites. Todo ocurre en tu navegador: tu lista nunca sale de tu dispositivo.</li>
</ol>"""),
("Ejemplo práctico",
"""<div class="example"><p>Preparas un boletín y juntas correos de dos fuentes. Tu lista tiene 12 líneas, pero al pegarla aquí descubres la verdad: <strong>12 líneas antes, 8 líneas únicas, 4 duplicados eliminados</strong>. Dos correos estaban repetidos tal cual, uno aparecía con una mayúscula distinta ("Ana@ejemplo.com" frente a "ana@ejemplo.com") y otro con un espacio al final que lo hacía parecer diferente.</p>
<p>Con "Ignorar mayúsculas y minúsculas" y "Quitar espacios" activados, los cuatro quedan atrapados de una sola vez. Sin la herramienta habrías enviado el boletín dos veces a cuatro personas — o habrías pasado diez minutos comparando líneas a ojo y aun así habrías fallado alguna.</p></div>"""),
("Consejos para listas realmente limpias",
"""<ul>
<li><strong>Activa "Quitar espacios" casi siempre.</strong> Los espacios invisibles al final de una línea son la causa más común de duplicados que parecen no serlo.</li>
<li><strong>Usa "Ignorar mayúsculas y minúsculas" para correos y nombres.</strong> Para códigos y contraseñas, en cambio, déjala desactivada: allí "ABC123" y "abc123" son cosas distintas.</li>
<li><strong>Ordena solo al final.</strong> Si el orden original importa (una clasificación, una cronología), limpia primero sin ordenar y revisa el resultado; ordenar es fácil, recuperar el orden original no lo es.</li>
<li><strong>Guarda la lista original.</strong> Antes de reemplazar un archivo con la versión limpia, conserva una copia: si una opción estaba mal marcada, querrás volver atrás.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Limpiar sin revisar las opciones.</strong> Con "Ignorar mayúsculas" activado por error puedes fusionar elementos que debían ser distintos. Mira el conteo antes de copiar.</li>
<li><strong>Confundir líneas vacías con duplicados.</strong> Las líneas en blanco se cuentan aparte: la opción "Eliminar líneas vacías" las quita sin tocar tu contenido.</li>
<li><strong>Pegar listas con separadores distintos.</strong> Esta herramienta trabaja línea por línea. Si tu lista viene separada por comas o punto y coma en una sola línea, primero sepárala en líneas (cualquier editor lo hace buscando y reemplazando el separador por un salto de línea).</li>
</ul>"""),
],
"faqs": [
("¿Cómo elimino duplicados en Excel?", "Excel tiene su propia herramienta: selecciona el rango, ve a Datos y haz clic en Quitar duplicados. Funciona bien dentro de una hoja de cálculo. Esta página es más rápida cuando tu lista es texto simple: pega, haz clic y copia, sin abrir ningún programa."),
("¿Se conserva el orden original de mi lista?", "Sí. Por defecto se conserva la primera aparición de cada línea en el mismo orden en que la pegaste. Solo si activas «Ordenar A → Z» el resultado sale ordenado alfabéticamente."),
("¿«Hola» y «hola» cuentan como duplicados?", "Solo si activas «Ignorar mayúsculas y minúsculas». Sin esa opción, se consideran líneas distintas, porque para códigos y datos sensibles la diferencia de caso sí importa."),
("¿Mis datos se suben a algún servidor?", "No. Toda la limpieza ocurre en tu navegador con JavaScript. Cierra la pestaña y tu lista desaparece con ella."),
("¿Hay un límite de líneas?", "No hay un límite establecido. Listas de miles de líneas se procesan al instante; solo en un dispositivo muy antiguo una lista enorme podría tardar un momento."),
("¿Puedo ordenar el resultado alfabéticamente?", "Sí: marca «Ordenar A → Z» antes de hacer clic en «Eliminar duplicados». La ordenación no distingue entre mayúsculas y minúsculas, así que «manzana» y «Plátano» quedan en el orden que esperarías."),
],
"related": [("contador-de-palabras", "Contador de palabras"), ("generador-de-contrasenas", "Generador de contraseñas"), ("generador-codigo-qr", "Generador de código QR"), ("conversor-mayusculas-minusculas", "Conversor de mayúsculas y minúsculas"), ("ordenar-lineas-alfabeticamente", "Ordenar líneas alfabéticamente"), ("eliminar-saltos-de-linea", "Eliminar saltos de línea"), ("extraer-correos-de-texto", "Extraer correos de un texto")],
}

ES_TOOLS["conversor-mayusculas-minusculas"] = {
"en_slug": "case-converter",
"name": "Conversor de mayúsculas y minúsculas", "h1": "Conversor de mayúsculas y minúsculas",
"title": "Convertidor de mayúsculas y minúsculas online gratis | ToolNova",
"desc": "Pega tu texto una vez y conviértelo entre MAYÚSCULAS, minúsculas, Tipo título, Tipo oración y más con un solo clic, con corrección de espacios dobles incluida.",
"lead": "Pega tu texto una vez y conviértelo entre MAYÚSCULAS, minúsculas, Tipo título, Tipo oración y más con un solo clic, además de una corrección de espacios dobles en un clic. Para cualquiera que haya tenido que reescribir un párrafo porque el bloqueo de mayúsculas le jugó una mala pasada.",
"sections": [
("Una herramienta pequeña que ahorra molestias reales",
"""<p>Todos conocen el momento: levantas la vista del teclado y descubres tres párrafos escritos completamente en mayúsculas porque el bloqueo de mayúsculas estaba activado; o un titular escrito en minúsculas que un editor quiere en Tipo título; o una lista de productos que debe ser uniforme antes de entrar en una hoja de cálculo. Reescribir es lento y propenso a errores. Convertir es instantáneo y exacto. Esta herramienta aplica las reglas de mayúsculas estándar a todo tu texto a la vez, conserva tus saltos de línea y muestra un conteo en vivo de palabras y caracteres para que confirmes que nada se perdió en el cambio.</p>
<p>Los usuarios habituales son variados. Escritores y estudiantes que corrigen encabezados y títulos. Gestores de redes sociales que redactan en un estilo y publican en otro. Personal de captura de datos que estandariza nombres y direcciones ("JUAN PÉREZ", "juan pérez" y "Juan Pérez" no deberían ser tres clientes distintos). Desarrolladores que renombran variables y etiquetas. Y cualquiera que copie texto de un PDF o de un sistema antiguo que lo pone todo en mayúsculas y quiera que se lea como si lo hubiera escrito una persona.</p>"""),
("Cómo usar el conversor",
"""<ol>
<li>Pega o escribe tu texto en el cuadro.</li>
<li>Haz clic en el estilo que necesites: el resultado reemplaza el texto de inmediato, así que puedes probar otro estilo con la misma rapidez.</li>
<li>Revisa el conteo de palabras y caracteres bajo los botones si tu destino tiene un límite.</li>
<li>Copia el resultado con el botón "Copiar resultado" y pégalo donde vaya. Usa "Limpiar" para empezar de nuevo.</li>
</ol>"""),
("Los estilos, explicados con una frase",
"""<div class="example"><p>Toma la oración <em>"el rápido zorro marrón salta sobre el perro perezoso"</em> y observa qué hace cada botón:</p>
<p><strong>MAYÚSCULAS</strong> → EL RÁPIDO ZORRO MARRÓN SALTA SOBRE EL PERRO PEREZOSO. Para etiquetas, advertencias y siglas; úsalo con moderación, porque en internet se lee como si estuvieras gritando.</p>
<p><strong>minúsculas</strong> → el rápido zorro marrón salta sobre el perro perezoso. Para normalizar datos desordenados y texto informal.</p>
<p><strong>Tipo título</strong> → El Rápido Zorro Marrón Salta Sobre el Perro Perezoso. Cada palabra en mayúscula inicial salvo las palabras de enlace (de, la, el, en, y, o, a, con, por, para, un, una, los, las); la convención para titulares, títulos de libros y encabezados.</p>
<p><strong>Tipo oración</strong> → El rápido zorro marrón salta sobre el perro perezoso. Solo la primera palabra en mayúscula; así se escribe la prosa normal (y la mayoría de interfaces modernas).</p>
<p><strong>Capitalizar cada palabra</strong> → El Rápido Zorro Marrón Salta Sobre El Perro Perezoso. Como el Tipo título pero sin excepciones: útil para nombres y etiquetas.</p>
<p><strong>aLtErNaTiVo</strong> → El RáPiDo ZoRrO mArRóN sAlTa SoBrE eL pErRo PeReZoSo. El estilo juguetón de las redes; divertido una vez, ilegible siempre.</p>
<p><strong>Quitar espacios extra</strong> → Colapsa los espacios y tabulaciones repetidos a uno solo y recorta el texto. El botón que arregla el texto pegado desde PDFs.</p></div>"""),
("Consejos para un texto con buen aspecto",
"""<ul>
<li><strong>Usa Tipo oración para casi todo.</strong> Es el estilo de la prosa normal en español y el que menos errores comete con nombres propios.</li>
<li><strong>Reserva MAYÚSCULAS para etiquetas cortas.</strong> Un párrafo entero en mayúsculas es más difícil de leer y en redes se interpreta como gritar.</li>
<li><strong>Quita los espacios extra antes de convertir.</strong> El texto pegado desde PDFs y sistemas viejos suele traer dobles espacios que ningún cambio de mayúsculas arregla por sí solo.</li>
<li><strong>Revisa los nombres propios después de convertir a minúsculas.</strong> La herramienta no sabe qué palabras son nombres: "juan pérez" necesitará sus mayúsculas de vuelta a mano.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Convertir a MAYÚSCULAS un texto largo para "darle énfasis".</strong> El énfasis se consigue con negritas o con una frase mejor, no con un párrafo gritando.</li>
<li><strong>Suponer que Tipo título conoce tus nombres propios.</strong> El botón aplica reglas generales; siglas como "ONU" o nombres como "McDonald" necesitan revisión manual.</li>
<li><strong>Olvidar que los acentos cuentan.</strong> Esta herramienta trata correctamente las letras acentuadas y la ñ en todos los estilos; otras herramientas las pierden o las rompen.</li>
</ul>"""),
],
"faqs": [
("¿Cómo cambio mayúsculas a minúsculas en Word?", "En Word, selecciona el texto y usa Mayús/Min en la pestaña Inicio (o el atajo Mayús + F3, que alterna entre minúsculas, mayúsculas y tipo oración). Para un cambio rápido sin abrir Word, pega el texto aquí y haz clic en «minúsculas»."),
("¿Qué hace exactamente el Tipo título?", "Pone en mayúscula la primera letra de cada palabra, excepto las palabras de enlace (de, la, el, en, y, o, a, con, por, para, un, una, los, las, su, sus, es, al, del), que quedan en minúscula salvo que abran la frase. Es la convención habitual para titulares y encabezados."),
("¿Se conservan los saltos de línea y los párrafos?", "Sí. La conversión solo cambia letras; los saltos de línea, los párrafos y la estructura del texto quedan intactos."),
("¿Mi texto se guarda o se sube a algún sitio?", "No. Todo ocurre en tu navegador. Cierra la pestaña y el texto desaparece."),
("¿Funciona con acentos y con la ñ?", "Sí. Todos los estilos tratan correctamente las vocales acentuadas (á, é, í, ó, ú) y la ñ, tanto en mayúsculas como en minúsculas."),
("¿Puedo quitar los espacios dobles de un texto pegado?", "Sí: el botón «Quitar espacios extra» colapsa espacios y tabulaciones repetidos a uno solo, reduce los saltos de línea triples a dobles y recorta los extremos del texto."),
],
"related": [("contador-de-palabras", "Contador de palabras"), ("generador-de-contrasenas", "Generador de contraseñas"), ("generador-codigo-qr", "Generador de código QR"), ("eliminar-lineas-duplicadas", "Eliminar líneas duplicadas"), ("ordenar-lineas-alfabeticamente", "Ordenar líneas alfabéticamente")],
}

ES_TOOLS["generador-qr-wifi"] = {
"en_slug": "wifi-qr-code-generator",
"name": "Generador de código QR WiFi", "h1": "Generador de código QR WiFi",
"title": "Generador de código QR WiFi gratis | ToolNova",
"desc": "Crea un código QR para tu WiFi gratis: escribe el nombre de la red y la contraseña y genera un QR que conecta a tus visitas sin dictar la clave. Sin registro y sin subir tus datos.",
"lead": "Crea un código QR para tu WiFi y deja de dictar la contraseña letra por letra. Escribe el nombre de la red (SSID) y la clave, genera el código y cualquier visita lo escanea con la cámara del móvil y se conecta al instante, sin errores de tecleo y sin tener que decir la clave en voz alta.",
"sections": [
("Qué es un código QR de WiFi",
"""<p>Un código QR de WiFi guarda los datos de tu red en un formato que el teléfono entiende al instante. Cuando la cámara lo escanea, el teléfono reconoce el tipo de seguridad, el nombre de la red y la contraseña, y se conecta sin que nadie tenga que escribir nada. El formato es un texto corto con este aspecto:</p>
<div class="example"><p><code>WIFI:T:WPA;S:NombreDeLaRed;P:tu-contraseña;;</code></p>
<p><strong>T</strong> es el tipo de seguridad (WPA, WEP o nopass para redes abiertas), <strong>S</strong> es el nombre de la red (SSID) y <strong>P</strong> es la contraseña. La <strong>H</strong> opcional marca las redes ocultas. Este generador construye ese texto por ti y lo convierte en un código QR descargable: tú solo escribes los datos, como los escribirías en cualquier formulario.</p></div>
<p>La ventaja real no es tecnológica, es práctica. En una casa, evita el ritual de deletrear una contraseña larga a cada visita. En un café, un consultorio o una oficina, evita tener la clave escrita en un papel pegado en la pared. Y como el código lo lee la cámara del teléfono, no hace falta instalar ninguna aplicación.</p>"""),
("Cómo usar el generador",
"""<ol>
<li>Escribe el nombre de tu red WiFi (SSID) tal como aparece en tu teléfono, respetando mayúsculas y minúsculas.</li>
<li>Elige el tipo de seguridad: WPA / WPA2 en la mayoría de los casos, WEP solo para routers muy antiguos, o «Sin contraseña» si tu red es abierta.</li>
<li>Escribe la contraseña. Marca «Mostrar contraseña» si quieres comprobarla antes de generar, y «Red oculta» si tu red no difunde su nombre.</li>
<li>Haz clic en «Generar código QR de WiFi» y pruébalo con tu propio teléfono antes de imprimirlo.</li>
<li>Descarga el PNG en 512 × 512 para pantalla o 1024 × 1024 para imprimir.</li>
</ol>"""),
("Ejemplo práctico: la tarjeta del café",
"""<p>Un café quiere que sus clientes se conecten sin preguntar la clave en caja. Su red se llama <em>CafeLuna_Guest</em>, usa WPA y su contraseña es <em>CafeLuna2026!</em> (un ejemplo ilustrativo: nunca uses una contraseña publicada como ejemplo). El generador construye este texto:</p>
<div class="example"><p><code>WIFI:T:WPA;S:CafeLuna_Guest;P:CafeLuna2026!;;</code></p>
<p>El código resultante se imprime en una tarjeta sobre cada mesa. El cliente abre la cámara, apunta, toca «Unirse» y está conectado. Si la contraseña contiene punto y coma, coma, dos puntos, comillas o barra invertida, el generador los escapa automáticamente para que el código siga siendo válido.</p></div>"""),
("Consejos para un QR que funcione a la primera",
"""<ul>
<li><strong>Prueba el código con tu propio teléfono antes de imprimirlo.</strong> Un error de una sola letra en el SSID basta para que el código no conecte, y es más barato descubrirlo en pantalla que en cien tarjetas impresas.</li>
<li><strong>Imprime en 1024 × 1024 y sobre fondo blanco.</strong> Los códigos QR necesitan una «zona tranquila» blanca alrededor; sobre fondos oscuros o estampados, muchas cámaras no los leen.</li>
<li><strong>Respeta las mayúsculas del SSID.</strong> Los nombres de red distinguen entre mayúsculas y minúsculas: «MiWifi» y «miwifi» son redes distintas.</li>
<li><strong>Si cambias la contraseña, genera un código nuevo.</strong> El QR es estático: guarda la contraseña de ese momento, no un enlace a tu router.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Un SSID con errata.</strong> Es el fallo más frecuente. Copia el nombre exactamente como aparece en los ajustes de WiFi de tu teléfono.</li>
<li><strong>Elegir el tipo de seguridad equivocado.</strong> Si tu router usa WPA y eliges WEP (o al revés), el teléfono rechazará la conexión aunque la contraseña sea correcta.</li>
<li><strong>Compartir el QR en internet sin pensarlo.</strong> Quien escanee el código puede conectarse a tu red. Para tu casa, compártelo en persona; para un negocio, es justo lo que quieres.</li>
<li><strong>Imprimirlo demasiado pequeño o sobre un fondo oscuro.</strong> Un código diminuto en una tarjeta oscura es decoración, no una herramienta.</li>
</ul>"""),
],
"faqs": [
("¿El código QR revela mi contraseña?", "Sí, por diseño: el código contiene la contraseña para que el teléfono pueda conectarse sin escribirla. Eso significa que cualquiera que escanee el código puede entrar en tu red. Para visitas en casa o clientes en tu local es justo lo que quieres; para una red privada, no publiques el código en internet."),
("¿Funciona en iPhone y Android?", "Sí. Los teléfonos modernos leen códigos QR de WiFi directamente con la cámara, sin instalar ninguna aplicación. Al escanear, el teléfono muestra el nombre de la red y un botón para unirse."),
("¿Qué pasa si cambio la contraseña del WiFi?", "El código QR queda obsoleto, porque guarda la contraseña de ese momento. Genera uno nuevo con la clave actual: lleva menos de un minuto."),
("¿Qué significan WPA, WEP y «sin contraseña»?", "WPA / WPA2 es el estándar de seguridad actual de la mayoría de routers domésticos y de empresa. WEP es un sistema antiguo y débil que solo deberías elegir si tu router no ofrece otra opción. «Sin contraseña» genera un código para redes abiertas, a las que cualquiera puede conectarse."),
("¿Funciona si mi red es oculta?", "Sí: marca «Red oculta (SSID no difundido)» y el código incluirá esa marca para que el teléfono busque la red aunque no aparezca en la lista de redes disponibles."),
("¿Puedo imprimir el código para mi negocio?", "Sí. Descarga el PNG en 1024 × 1024, imprímelo en un tamaño visible sobre fondo blanco y pruébalo con tu propio teléfono antes de imprimir en lote."),
],
"related": [("generador-codigo-qr", "Generador de código QR"), ("generador-qr-vcard", "Generador de código QR vCard"), ("generador-de-contrasenas", "Generador de contraseñas"), ("contador-de-palabras", "Contador de palabras")],
}

ES_TOOLS["generador-qr-vcard"] = {
"en_slug": "vcard-qr-code-generator",
"name": "Generador de código QR vCard", "h1": "Generador de código QR vCard",
"title": "Generador de código QR vCard gratis | ToolNova",
"desc": "Convierte tus datos de contacto en un código QR vCard gratis: quien lo escanee guarda tu nombre, teléfono, correo y empresa en su agenda al instante. Sin registro.",
"lead": "Convierte tus datos de contacto en un código QR vCard y deja de dictar números de teléfono. Quien escanee el código guarda tu nombre, teléfono, correo y empresa en su agenda al instante, sin escribir nada y sin errores de copia.",
"sections": [
("Qué es una vCard y por qué ahorra errores",
"""<p>Una vCard es el formato estándar de tarjeta de contacto digital: un bloque de texto que cualquier teléfono sabe interpretar. Cuando la cámara escanea un código QR vCard, el teléfono reconoce los campos (nombre, teléfono, correo, empresa) y ofrece guardarlos como un contacto nuevo, sin que nadie tenga que teclear un solo dígito. Eso elimina la fuente de error más común al compartir un número: la transcripción manual.</p>
<p>El formato que genera esta herramienta es vCard 3.0, compatible con iPhone y Android desde hace años. No depende de ninguna aplicación ni servicio: el código es solo texto, y el teléfono hace el resto.</p>"""),
("Cómo usar el generador",
"""<ol>
<li>Escribe tu nombre y apellidos. Son los únicos campos obligatorios junto con un teléfono o un correo.</li>
<li>Añade empresa, cargo, teléfono, correo y sitio web si quieres que aparezcan en el contacto guardado.</li>
<li>Haz clic en «Generar código QR vCard» y pruébalo con tu propio teléfono: deberías ver tu nombre y tus datos listos para guardar.</li>
<li>Descarga el PNG en 512 × 512 para pantalla o 1024 × 1024 para imprimir en tarjetas, carteles o folletos.</li>
</ol>"""),
("Ejemplo práctico: la tarjeta de la agente inmobiliaria",
"""<p>Emma Rodríguez, agente inmobiliaria, pone un código QR en el cartel de una jornada de puertas abiertas. Sus datos son: Inmobiliaria Rodríguez, teléfono +34 612 345 678, correo emma@inmobiliariarodriguez.com y web inmobiliariarodriguez.com. El código guarda esta vCard:</p>
<div class="example"><p><code>BEGIN:VCARD<br>VERSION:3.0<br>N:Rodríguez;Emma<br>FN:Emma Rodríguez<br>ORG:Inmobiliaria Rodríguez<br>TITLE:Agente inmobiliario<br>TEL;TYPE=CELL:+34 612 345 678<br>EMAIL;TYPE=INTERNET:emma@inmobiliariarodriguez.com<br>URL:https://inmobiliariarodriguez.com<br>END:VCARD</code></p>
<p>El visitante escanea el cartel y guarda el contacto en segundos, sin pedir una tarjeta de papel que luego se pierde en un bolsillo.</p></div>"""),
("Consejos para un QR de contacto útil",
"""<ul>
<li><strong>Comparte solo lo que quieres que cualquiera tenga.</strong> Un código impreso en un cartel público es, en la práctica, público. Incluye tu teléfono profesional, no el personal, si prefieres separarlos.</li>
<li><strong>Prueba el escaneo antes de imprimir.</strong> Comprueba que el nombre aparece correctamente y que el teléfono y el correo son los actuales.</li>
<li><strong>Úsalo donde la gente ya tiene el móvil en la mano:</strong> tarjetas de visita, carteles de eventos, folletos, la firma de tus presentaciones o la mesa de una feria.</li>
<li><strong>Mantén los datos al día.</strong> El código es estático: si cambias de número, genera uno nuevo.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Generar un contacto vacío.</strong> Sin teléfono ni correo, el contacto guardado no sirve para nada. La herramienta te avisa si faltan ambos.</li>
<li><strong>Datos desactualizados.</strong> Un número antiguo en un código impreso es peor que no tener código: la gente llama y nadie contesta.</li>
<li><strong>Imprimirlo demasiado pequeño.</strong> En una tarjeta de visita, el código debe ocupar al menos un par de centímetros; diminuto, la cámara no lo enfoca.</li>
<li><strong>Tapar los cuadrados con un logotipo.</strong> Los códigos QR toleran cierto daño, pero un logo grande en el centro puede hacerlos ilegibles.</li>
</ul>"""),
],
"faqs": [
("¿La otra persona necesita una aplicación especial?", "No. La cámara del teléfono lee el código y ofrece guardar el contacto directamente. No hace falta instalar nada ni tener cuenta en ningún servicio."),
("¿Qué datos incluye el código QR vCard?", "Nombre y apellidos, empresa, cargo, teléfono, correo electrónico y sitio web. Solo se incluyen los campos que rellenas: los opcionales pueden dejarse en blanco."),
("¿Funciona en iPhone y Android?", "Sí. Ambos sistemas importan vCards desde la cámara desde hace años, así que el mismo código sirve para todos los visitantes."),
("¿Puedo cambiar los datos después de imprimir el código?", "No: el código es estático y guarda los datos de ese momento. Si cambias de teléfono, correo o empresa, genera un código nuevo y sustituye el impreso."),
("¿Mis datos se suben a algún servidor?", "No. El código se genera en tu navegador con JavaScript. Nada se transmite ni se guarda en ningún servidor: cierra la pestaña y tus datos desaparecen con ella."),
("¿Qué tamaño de descarga elijo?", "512 × 512 basta para compartir en pantalla o por mensaje. Para imprimir en tarjetas, carteles o folletos, elige 1024 × 1024 para que la impresión salga nítida."),
],
"related": [("generador-codigo-qr", "Generador de código QR"), ("generador-qr-wifi", "Generador de código QR WiFi"), ("generador-de-contrasenas", "Generador de contraseñas"), ("contador-de-palabras", "Contador de palabras")],
}

ES_TOOLS["contador-caracteres-instagram"] = {
"en_slug": "instagram-character-counter",
"name": "Contador de caracteres de Instagram", "h1": "Contador de caracteres de Instagram",
"title": "Contador de caracteres de Instagram gratis | ToolNova",
"desc": "Cuenta los caracteres de tu descripción o biografía de Instagram en vivo: límite de 2.200 para descripciones y 150 para la bio, con aviso de hashtags y vista previa del corte «… más».",
"lead": "Cuenta los caracteres de tu descripción o biografía de Instagram en vivo y publica sin sorpresas: 2.200 caracteres para descripciones, 150 para la bio, aviso cuando pasas de 30 hashtags y vista previa de lo que se ve antes de «… más».",
"sections": [
("Por qué un contador normal no basta para Instagram",
"""<p>Un contador genérico te dice cuántos caracteres tiene tu texto, pero Instagram tiene tres reglas propias que un contador normal ignora. Primera: la descripción permite 2.200 caracteres, pero la biografía solo 150, y superar ese límite recorta tu texto sin aviso. Segunda: una publicación admite como máximo 30 hashtags; pasar de ahí puede impedir la publicación o reducir su alcance. Tercera: en el feed solo se muestran unos 125 caracteres antes del corte «… más», así que una llamada a la acción enterrada al final puede no verla casi nadie.</p>
<p>Este contador conoce las tres reglas. Cambia entre modo descripción y modo biografía, cuenta tus hashtags, te avisa cuando te pasas y te muestra exactamente qué parte de tu texto verá la gente antes de tocar «… más».</p>"""),
("Cómo usar el contador",
"""<ol>
<li>Elige qué estás escribiendo: «Descripción» (límite de 2.200 caracteres) o «Biografía» (límite de 150).</li>
<li>Escribe o pega tu borrador. Los contadores de caracteres, palabras, hashtags y menciones se actualizan en vivo.</li>
<li>Observa el aviso: «Cabe» con los caracteres restantes, o cuánto te pasas del límite si hay que recortar.</li>
<li>Revisa la vista previa del corte: en modo descripción, verás qué se muestra antes de «… más».</li>
<li>Copia el borrador con un clic cuando esté listo, o limpia el cuadro para empezar de nuevo.</li>
</ol>"""),
("Ejemplo práctico: la descripción de la panadería",
"""<p>Una panadería prepara esta descripción: «Pan de masa madre al atardecer, recién salido del horno 🍞 ¡Nuestra hornada del sábado ya está lista! Pide antes de las 18:00 y evita la cola. Enlace en la bio. #masamadre #panaderia #panfresco #hornadas». El contador mide <strong>203 caracteres, 35 palabras y 4 hashtags, con 1.997 caracteres restantes</strong> de los 2.200 permitidos: cabe sin problema.</p>
<div class="example"><p>Pero la vista previa del corte revela un problema: en el feed solo se ve hasta «Pide antes de las 18:00» y luego aparece «… más». La frase «Enlace en la bio» queda oculta tras el corte. La solución es sencilla: mover la llamada a la acción antes de los primeros 125 caracteres, o acortar el inicio para que el enlace quede a la vista.</p></div>"""),
("Consejos para descripciones y bios que funcionan",
"""<ul>
<li><strong>Pon el gancho antes del corte.</strong> Las primeras 125 caracteres deciden si alguien toca «… más». El mensaje importante va primero; los detalles, después.</li>
<li><strong>Deja los hashtags para el final.</strong> Cuentan para el límite igual que el resto del texto, pero no aportan nada a la lectura: al final no estorban y siguen funcionando.</li>
<li><strong>En la bio, cada carácter cuenta.</strong> Con solo 150, escribe qué haces, para quién y qué debe hacer el visitante (por ejemplo, «Pide por WhatsApp»), y deja el enlace para el campo de enlace.</li>
<li><strong>Deja siempre un pequeño margen.</strong> Los emojis y caracteres especiales pueden contar de forma distinta según la plataforma; si estás justo en el límite, recorta un poco.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Contar con una herramienta genérica e ignorar el corte.</strong> Tu texto puede «caber» en 2.200 caracteres y, aun así, esconder lo importante tras «… más».</li>
<li><strong>Usar más de 30 hashtags.</strong> Instagram permite 30 por publicación; pasarse puede bloquear la publicación o limitar su alcance.</li>
<li><strong>Escribir una bio de más de 150 caracteres.</strong> El exceso se recorta, a menudo justo en la llamada a la acción.</li>
<li><strong>Publicar sin revisar la vista previa.</strong> Un salto de línea en mal sitio o un hashtag pegado al texto cambia lo que la gente ve primero.</li>
</ul>"""),
],
"faqs": [
("¿Cuántos caracteres permite una descripción de Instagram?", "2.200 caracteres como máximo. Todo lo que escribes en la descripción cuenta: letras, espacios, emojis, hashtags y menciones."),
("¿Cuántos caracteres tiene la biografía de Instagram?", "150 caracteres. Es un límite estricto: si escribes más, el exceso se recorta al guardar."),
("¿Cuántos hashtags puedo usar por publicación?", "30 como máximo por publicación. Pasarte de 30 puede impedir la publicación o reducir su alcance, así que este contador te avisa en cuanto los superas."),
("¿Qué es el corte «… más»?", "En el feed, Instagram solo muestra los primeros ~125 caracteres de una descripción; el resto queda oculto hasta que el lector toca «… más». Por eso conviene poner el mensaje importante al principio."),
("¿Los hashtags cuentan para el límite de caracteres?", "Sí. Cada hashtag, con su almohadilla incluida, consume caracteres del límite de 2.200 igual que cualquier otra palabra."),
("¿Sirve también para las descripciones de Reels?", "Sí. Las descripciones de Reels comparten el mismo límite de 2.200 caracteres que las publicaciones del feed, así que puedes prepararlas aquí de la misma forma."),
],
"related": [("contador-de-palabras", "Contador de palabras"), ("contador-caracteres-twitter", "Contador de caracteres de X (Twitter)"), ("conversor-mayusculas-minusculas", "Conversor de mayúsculas y minúsculas"), ("eliminar-lineas-duplicadas", "Eliminar líneas duplicadas")],
}

ES_TOOLS["contador-caracteres-twitter"] = {
"en_slug": "twitter-character-counter",
"name": "Contador de caracteres de X (Twitter)", "h1": "Contador de caracteres de X (Twitter)",
"title": "Contador de caracteres de X (Twitter) gratis | ToolNova",
"desc": "Cuenta tus caracteres exactamente como los cuenta X: cada enlace vale 23 caracteres, límite de 280, con divisor de hilos que parte tu texto sin pasarse del límite.",
"lead": "Cuenta tus caracteres exactamente como los cuenta X: cada enlace vale 23 caracteres aunque sea mucho más largo, el límite es de 280 y, si te pasas, el divisor de hilos parte tu texto en publicaciones encadenadas sin que ninguna supere el límite.",
"sections": [
("Por qué un contador normal se equivoca en X",
"""<p>X acorta todos los enlaces a través de su acortador t.co, y cada enlace acortado cuenta como 23 caracteres, sin importar que el enlace original tenga 20 o 200. Un contador normal cuenta la longitud real del enlace y te dice que te pasas del límite cuando en realidad cabes, o al revés. Este contador aplica la regla de X: sustituye cada enlace por 23 caracteres antes de contar.</p>
<p>El límite es de 280 caracteres por publicación. Cuando tu borrador lo supera, no basta con saberlo: necesitas dividirlo. Por eso la herramienta incluye un divisor de hilos que parte tu texto por palabras, con un margen de seguridad para que la numeración del hilo no empuje ninguna parte por encima de 280.</p>"""),
("Cómo usar el contador",
"""<ol>
<li>Escribe o pega tu borrador. El contador muestra los caracteres en X (con enlaces a 23), los caracteres restantes, los caracteres escritos, palabras, hashtags y menciones.</li>
<li>Si el borrador cabe, verás «Cabe en X» con los caracteres restantes. Si te pasas, verás por cuántos caracteres.</li>
<li>Si te pasas, haz clic en «Dividir en un hilo»: tu texto se parte en publicaciones encadenadas, cada una dentro del límite.</li>
<li>Copia el borrador con un clic cuando esté listo, o limpia el cuadro para empezar de nuevo.</li>
</ol>"""),
("Ejemplo práctico: el anuncio de la guía",
"""<p>Quieres anunciar una guía con este texto: «¡Nuestra nueva guía ya está disponible! Aprende a comprimir imágenes sin perder calidad: https://trytoolnova.com/guides/compress-images-without-losing-quality/ #fotografía». Un contador normal mide 171 caracteres escritos, pero eso engaña: el enlace tiene 70 caracteres y X lo cuenta como 23.</p>
<div class="example"><p>El contador de X mide <strong>124 caracteres, con 156 restantes</strong> de los 280 permitidos, además de 15 palabras y 1 hashtag. El tuit cabe con margen, y lo sabes antes de abrir X, no después de que te rechace la publicación.</p></div>"""),
("Consejos para publicar en X",
"""<ul>
<li><strong>Acorta los enlaces aunque cuenten 23 igualmente.</strong> No cambia el conteo, pero un enlace corto se lee mejor y deja más espacio visual para tu mensaje.</li>
<li><strong>Empieza el hilo con el gancho.</strong> El primer tuit decide si alguien sigue leyendo: la conclusión o la frase más fuerte va primero, los detalles después.</li>
<li><strong>Usa hashtags con moderación.</strong> Cada hashtag cuesta caracteres como cualquier palabra; dos o tres bien elegidos rinden más que una ristra.</li>
<li><strong>Deja margen para las menciones.</strong> Si vas a mencionar a alguien al publicar, esos caracteres también cuentan: no apures el límite a 280 exactos.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Fiarse del conteo bruto.</strong> Un borrador con dos enlaces largos puede parecer de 400 caracteres y medir 280 en X, o viceversa: cuenta como cuenta X.</li>
<li><strong>Partir un hilo a mitad de palabra.</strong> El divisor de esta herramienta parte por palabras y deja margen para la numeración, para que ninguna parte se pase del límite.</li>
<li><strong>Olvidar que menciones y hashtags también cuentan.</strong> Solo los archivos adjuntos (imágenes, vídeos) no consumen caracteres del límite.</li>
<li><strong>Escribir el hilo directamente en X.</strong> Allí un error de conteo te obliga a reescribir; aquí lo ves antes de publicar.</li>
</ul>"""),
],
"faqs": [
("¿Cuántos caracteres permite X por publicación?", "280 caracteres. Es el límite para cuentas estándar; el contador te muestra en vivo cuántos te quedan."),
("¿Cómo cuenta X los enlaces?", "Cada enlace se acorta automáticamente con t.co y cuenta como 23 caracteres, sin importar su longitud real. Por eso un enlace de 70 caracteres solo «cuesta» 23."),
("¿Las imágenes o vídeos restan caracteres?", "No. Los archivos adjuntos (imágenes, vídeos, encuestas) no consumen caracteres del límite de 280; solo el texto, los enlaces, los hashtags y las menciones cuentan."),
("¿Qué pasa si me paso de 280 caracteres?", "X no permite publicar el tuit. Tienes dos opciones: recortarlo hasta que quepa, o dividirlo en un hilo con el botón «Dividir en un hilo»."),
("¿Cómo funciona el divisor de hilos?", "Parte tu texto por palabras, no a mitad de palabra, y deja un margen de 275 caracteres por parte para que la numeración del hilo (1/, 2/…) no empuje ninguna publicación por encima de 280."),
("¿Los hashtags y menciones cuentan para el límite?", "Sí, como caracteres normales: cada letra, la almohadilla y la arroba incluidas. Solo los enlaces tienen la regla especial de 23 caracteres."),
],
"related": [("contador-de-palabras", "Contador de palabras"), ("contador-caracteres-instagram", "Contador de caracteres de Instagram"), ("conversor-mayusculas-minusculas", "Conversor de mayúsculas y minúsculas"), ("eliminar-lineas-duplicadas", "Eliminar líneas duplicadas")],
}

ES_TOOLS["hex-a-rgb"] = {
"en_slug": "hex-to-rgb",
"name": "Conversor de HEX a RGB", "h1": "Conversor de HEX a RGB",
"title": "Conversor de HEX a RGB gratis | ToolNova",
"desc": "Convierte códigos de color HEX a RGB, RGBA y HSL al instante, con muestra de color en vivo y conversión inversa de RGB a HEX. Gratis y sin registro.",
"lead": "Convierte cualquier código de color HEX a RGB, RGBA y HSL al instante, con muestra de color en vivo y conversión inversa de RGB a HEX. Para diseñadores y desarrolladores que necesitan el mismo color en dos formatos distintos.",
"sections": [
("Por qué necesitas RGB si ya tienes HEX",
"""<p>HEX y RGB describen el mismo color, pero no sirven para lo mismo. HEX es compacto y es el formato habitual en paletas de diseño y guías de marca. RGB es el que necesitas cuando el color debe variar: sobre todo para la transparencia. En CSS, un color semitransparente se escribe con <code>rgba()</code>, y no existe equivalente directo en HEX clásico. Por eso, para superponer un color sobre una foto o crear un degradado suave, primero hay que convertirlo.</p>
<p>HSL, el tercer formato que muestra esta herramienta, es el que usan muchos diseñadores para razonar sobre el color: tono (qué color es), saturación (qué intenso es) y luminosidad (qué claro u oscuro es). Cambiar la luminosidad de un HSL es más intuitivo que tocar tres números RGB.</p>"""),
("Cómo usar el conversor",
"""<ol>
<li>Escribe o pega un código HEX, con o sin almohadilla (#0e7c86 o 0e7c86): el resultado se actualiza al instante.</li>
<li>O elige un color con el selector: verás la muestra y todos los formatos a la vez.</li>
<li>Copia el valor RGB o la regla CSS completa con un clic.</li>
<li>Para el camino inverso, escribe los valores R, G y B (de 0 a 255) en la sección «Inverso: RGB → HEX».</li>
</ol>"""),
("Ejemplo práctico: el verde azulado de ToolNova",
"""<p>El color principal de este sitio es <strong>#0e7c86</strong>. Al convertirlo, la herramienta muestra <strong>rgb(14, 124, 134)</strong>, <strong>hsl(185, 81%, 29%)</strong> y el HEX normalizado <strong>#0E7C86</strong>. Para una superposición semitransparente del mismo color sobre una imagen, basta con añadir el canal alfa: <code>rgba(14, 124, 134, 0.5)</code>.</p>
<div class="example"><p>Otros dos casos útiles: <strong>#FF5733</strong> (un coral intenso) se convierte en <strong>rgb(255, 87, 51)</strong>, y el código abreviado <strong>#F53</strong> se expande primero a <strong>#FF5533</strong> y luego a <strong>rgb(255, 85, 51)</strong>. Cada par hexadecimal es un número en base 16: 0e es 14, 7c es 124 y 86 es 134.</p></div>"""),
("Colores habituales: referencia rápida de HEX a RGB",
"""<p>Los colores que más se buscan, convertidos y comprobados: pega cualquiera de ellos en el conversor de arriba para confirmarlo:</p>
<table class="legal">
  <tr><th>Color</th><th>HEX</th><th>RGB</th></tr>
  <tr><td>Blanco</td><td>#FFFFFF</td><td>rgb(255, 255, 255)</td></tr>
  <tr><td>Negro</td><td>#000000</td><td>rgb(0, 0, 0)</td></tr>
  <tr><td>Rojo</td><td>#FF0000</td><td>rgb(255, 0, 0)</td></tr>
  <tr><td>Verde</td><td>#00FF00</td><td>rgb(0, 255, 0)</td></tr>
  <tr><td>Azul</td><td>#0000FF</td><td>rgb(0, 0, 255)</td></tr>
  <tr><td>Amarillo</td><td>#FFFF00</td><td>rgb(255, 255, 0)</td></tr>
  <tr><td>Naranja</td><td>#FFA500</td><td>rgb(255, 165, 0)</td></tr>
  <tr><td>Morado</td><td>#800080</td><td>rgb(128, 0, 128)</td></tr>
  <tr><td>Rosa</td><td>#FFC0CB</td><td>rgb(255, 192, 203)</td></tr>
  <tr><td>Gris</td><td>#808080</td><td>rgb(128, 128, 128)</td></tr>
  <tr><td>Verde azulado</td><td>#0E7C86</td><td>rgb(14, 124, 134)</td></tr>
  <tr><td>Coral</td><td>#FF5733</td><td>rgb(255, 87, 51)</td></tr>
</table>"""),
("Consejos para trabajar con colores",
"""<ul>
<li><strong>Usa el selector para explorar.</strong> Mueve el color hasta que la muestra se parezca a lo que buscas y copia el formato que necesites, sin adivinar códigos.</li>
<li><strong>Copia la regla CSS completa.</strong> El botón «Copiar CSS» entrega el valor listo para pegar en tu hoja de estilos, sin reescribir nada a mano.</li>
<li><strong>Guarda el HEX normalizado.</strong> La herramienta muestra el código en mayúsculas y con almohadilla: es la forma canónica para guardarlo en una guía de marca.</li>
<li><strong>Recuerda que solo RGBA tiene transparencia.</strong> Si necesitas un color al 50%, usa rgba() con alfa 0.5: rgb() no admite transparencia.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Escribir caracteres que no son hexadecimales.</strong> Solo valen los dígitos 0–9 y las letras a–f. Un «g» o una «z» hacen que el código no sea válido, y la herramienta te avisará.</li>
<li><strong>Confundir el orden RGB.</strong> El primer par es rojo, el segundo verde y el tercero azul: #FF0000 es rojo puro, no azul.</li>
<li><strong>Esperar transparencia de rgb().</strong> Sin el canal alfa no hay transparencia: para eso está rgba().</li>
<li><strong>Olvidar la almohadilla en CSS.</strong> En una hoja de estilos el HEX lleva # delante; el conversor acepta el código con o sin ella, pero tu CSS la necesita.</li>
</ul>"""),
],
"faqs": [
("¿Cómo se convierte HEX a RGB?", "Se divide el código en tres pares hexadecimales y cada par se pasa a decimal: en #0e7c86, 0e es 14 (rojo), 7c es 124 (verde) y 86 es 134 (azul). El resultado es rgb(14, 124, 134)."),
("¿Qué es RGBA?", "Es RGB más un canal alfa que indica la opacidad, de 0 (totalmente transparente) a 1 (totalmente opaco). rgba(14, 124, 134, 0.5) es el mismo verde azulado al 50% de opacidad."),
("¿Puedo usar códigos HEX de 3 dígitos?", "Sí. Cada dígito se duplica: #F53 se expande a #FF5533 y equivale a rgb(255, 85, 51). Es una abreviatura habitual en CSS."),
("¿HEX y RGB representan exactamente el mismo color?", "Sí. Son dos notaciones del mismo color: HEX lo escribe en base 16 y RGB en tres valores decimales. Convertir de uno a otro no cambia el color."),
("¿Por qué el conversor muestra también HSL?", "Porque muchos diseñadores piensan en tono, saturación y luminosidad al ajustar un color. HSL hace intuitivo, por ejemplo, aclarar u oscurecer un color sin cambiar su tono."),
("¿Tengo que escribir la almohadilla (#)?", "No. El conversor acepta el código con o sin almohadilla (#0e7c86 o 0e7c86). En tu CSS, eso sí, el HEX debe llevarla delante."),
("¿Cuáles son los valores RGB del blanco y el negro?", "El blanco es #FFFFFF, que es rgb(255, 255, 255): luz roja, verde y azul al máximo a la vez. El negro es #000000, que es rgb(0, 0, 0): nada de luz en ningún canal. Cualquier otro color está entre esos dos extremos."),
],
"related": [("conversor-mayusculas-minusculas", "Conversor de mayúsculas y minúsculas"), ("generador-codigo-qr", "Generador de código QR"), ("contador-de-palabras", "Contador de palabras"), ("generador-de-contrasenas", "Generador de contraseñas")],
}

ES_TOOLS["rgb-a-hsl"] = {
"en_slug": "rgb-to-hsl",
"name": "Conversor de RGB a HSL", "h1": "Conversor de RGB a HSL",
"title": "Conversor de RGB a HSL gratis | ToolNova",
"desc": "Convierte cualquier color RGB a HSL, HSLA y HEX al instante, con muestra de color en vivo y CSS listo para copiar. También convierte de HSL a RGB. Gratis y sin registro.",
"lead": "Tu herramienta de diseño te dio un color RGB pero tu CSS necesita HSL? Escribe cualquier valor RGB — 14, 124, 134, por ejemplo — y obtén su valor exacto de HSL, HSLA y HEX, con CSS listo para copiar y una muestra en vivo para ver el color mientras conviertes. También funciona al revés: de HSL a RGB. Gratis, al instante y 100% local en tu navegador · sin registro.",
"sections": [
("Por qué necesitas HSL si ya tienes RGB",
"""<p>RGB describe un color por la cantidad de luz roja, verde y azul que contiene, cada una de 0 a 255. HSL describe el mismo color por su <strong>tono</strong> (el ángulo en el círculo cromático, de 0 a 360°), su <strong>saturación</strong> (qué puro es el color, de 0 a 100%) y su <strong>luminosidad</strong> (qué oscuro o claro es, de 0 a 100%). Convertir es cuestión de reescalar los números RGB y fijarse en qué canal manda.</p>
<p>La razón práctica es sencilla: HSL hace fácil lo que en RGB es adivinar. Aclarar un color en HSL es subir un solo número, la luminosidad. En RGB hay que tocar los tres a la vez y acertar. Por eso casi todos los diseñadores piensan en HSL cuando ajustan una paleta, aunque el valor original venga en RGB.</p>"""),
("Cómo convertir RGB a HSL, paso a paso",
"""<ol>
<li><strong>Pasa RGB a una escala de 0 a 1.</strong> Divide cada canal entre 255. Para rgb(14, 124, 134) eso da rojo 0,055, verde 0,486 y azul 0,525.</li>
<li><strong>Busca el mayor y el menor.</strong> Aquí el mayor es el azul (0,525) y el menor el rojo (0,055). La diferencia entre ambos es 0,470.</li>
<li><strong>La luminosidad es el promedio de los dos.</strong> (0,525 + 0,055) ÷ 2 = 0,29, así que la luminosidad es del 29%.</li>
<li><strong>La saturación sale de la diferencia.</strong> Como la luminosidad está por debajo del 50%, la saturación es la diferencia dividida entre la suma del mayor y el menor: 0,470 ÷ 0,580 = 0,81, así que la saturación es del 81%.</li>
<li><strong>El tono depende de qué canal es el mayor.</strong> El azul es el mayor, así que el tono es 60 × (4 + (rojo − verde) ÷ diferencia) = 60 × (4 + (0,055 − 0,486) ÷ 0,470) = 60 × 3,083 = 185°. (Cuando el rojo es el mayor, la fórmula parte de verde menos azul; cuando el verde es el mayor, parte de azul menos rojo más 2.)</li>
</ol>"""),
("Ejemplo práctico: aclarar el verde azulado de ToolNova",
"""<div class="example"><p>Un diseñador le entrega a un desarrollador el verde azulado de la marca <strong>rgb(14, 124, 134)</strong> y le pide una versión más clara para el efecto al pasar el ratón. HSL es la herramienta adecuada, porque la luminosidad es un solo número que se puede subir: primero convierte y el color se vuelve <strong>hsl(185, 81%, 29%)</strong> — un tono de 185° (verde azulado), 81% de saturación (vivo) y 29% de luminosidad (bastante oscuro). Pégalo arriba y el conversor lo confirma exactamente, con #0E7C86 al lado.</p>
<p>Luego el tono más claro se escribe solo: sube la luminosidad del 29% al 39% y obtienes hsl(185, 81%, 39%), que es #13A7B4 — el mismo verde azulado, solo más claro. Esa es toda la razón por la que HSL importa aunque ya tengas los números RGB: ajustar un color en RGB es adivinar tres números a la vez, mientras que en HSL cambias uno. Una segunda comprobación con un acento cálido, rgb(255, 87, 51), da hsl(11, 100%, 60%); y un azul acero apagado, rgb(70, 130, 180), da hsl(207, 44%, 49%). Convertir el verde azulado de vuelta desde hsl(185, 81%, 29%) devuelve exactamente rgb(14, 124, 134) — aunque un valor HSL redondeado puede volver con un canal desplazado en 1, como hsl(11, 100%, 60%) que devuelve rgb(255, 88, 51) en lugar de rgb(255, 87, 51).</p></div>"""),
("Colores habituales: referencia rápida de RGB a HSL",
"""<p>Los colores que más se buscan, convertidos y comprobados: pega cualquiera de ellos en el conversor de arriba para confirmarlo:</p>
<table class="legal">
  <tr><th>Color</th><th>RGB</th><th>HSL</th></tr>
  <tr><td>Blanco</td><td>rgb(255, 255, 255)</td><td>hsl(0, 0%, 100%)</td></tr>
  <tr><td>Negro</td><td>rgb(0, 0, 0)</td><td>hsl(0, 0%, 0%)</td></tr>
  <tr><td>Rojo</td><td>rgb(255, 0, 0)</td><td>hsl(0, 100%, 50%)</td></tr>
  <tr><td>Verde</td><td>rgb(0, 255, 0)</td><td>hsl(120, 100%, 50%)</td></tr>
  <tr><td>Azul</td><td>rgb(0, 0, 255)</td><td>hsl(240, 100%, 50%)</td></tr>
  <tr><td>Amarillo</td><td>rgb(255, 255, 0)</td><td>hsl(60, 100%, 50%)</td></tr>
  <tr><td>Naranja</td><td>rgb(255, 165, 0)</td><td>hsl(39, 100%, 50%)</td></tr>
  <tr><td>Morado</td><td>rgb(128, 0, 128)</td><td>hsl(300, 100%, 25%)</td></tr>
  <tr><td>Rosa</td><td>rgb(255, 192, 203)</td><td>hsl(350, 100%, 88%)</td></tr>
  <tr><td>Gris</td><td>rgb(128, 128, 128)</td><td>hsl(0, 0%, 50%)</td></tr>
  <tr><td>Verde azulado</td><td>rgb(14, 124, 134)</td><td>hsl(185, 81%, 29%)</td></tr>
  <tr><td>Coral</td><td>rgb(255, 87, 51)</td><td>hsl(11, 100%, 60%)</td></tr>
</table>"""),
("Consejos para usar RGB y HSL juntos",
"""<ul>
<li><strong>Usa HSL para aclarar u oscurecer un color.</strong> Mantén el tono y la saturación y cambia solo la luminosidad: hsl(185, 81%, 39%) es el mismo verde azulado que hsl(185, 81%, 29%), solo más claro. En RGB tendrías que adivinar los tres números.</li>
<li><strong>Usa HSL para apagar un color.</strong> Baja la saturación y el color se acerca al gris sin cambiar su tono, ideal para fondos que no deben competir con el texto. O abre el <a href="../conversor-de-colores/">Conversor de colores</a> completo para comparar HEX, RGB y HSL lado a lado.</li>
<li><strong>Recuerda que el tono es un círculo.</strong> 0° y 360° son ambos rojo, así que un tono de 350° (rosa) está a solo 10° del rojo, no a 350°. Los controles que dan la vuelta están bien.</li>
<li><strong>Mira la muestra, no solo los números.</strong> Un error de tipeo en un dígito RGB puede cambiar el color de forma sutil (124 frente a 142 no se nota en números, pero sí en pantalla). La muestra en vivo de arriba lo delata de un vistazo.</li>
<li><strong>Copia el CSS, no lo reescribas.</strong> Un dígito transpuesto convierte el verde azulado de una marca en el azul de otra. Los botones de copiar de arriba pegan el valor exacto.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Confundir HSL con HSV/HSB.</strong> Comparten el ángulo del tono, pero miden el resto de forma distinta: hsl(185, 81%, 29%) no es la misma descripción de color que hsv(185, 90%, 53%). Comprueba qué sistema usa una herramienta antes de copiar valores entre ellas.</li>
<li><strong>Esperar que la conversión inversa sea exacta.</strong> Los valores HSL se redondean a números enteros, así que al convertir de vuelta un canal RGB puede moverse en 1 (rgb(255, 87, 51) vuelve como rgb(255, 88, 51)). Eso es redondeo, no un error: los colores son visualmente idénticos.</li>
<li><strong>Leer el tono como un porcentaje.</strong> El tono es un ángulo de 0 a 360 grados; la saturación y la luminosidad son los porcentajes. Escribir hsl(185%, 81%, 29%) está mal: el primer número no lleva el signo %.</li>
<li><strong>Olvidar que el gris no tiene tono.</strong> Cuando la saturación es 0%, cualquier valor de tono describe el mismo gris: hsl(0, 0%, 50%) y hsl(200, 0%, 50%) son el mismo color. No busques el tono «correcto» de un gris.</li>
</ul>"""),
],
"faqs": [
("¿Cómo se convierte RGB a HSL?", "Divide cada número RGB entre 255 para que rojo, verde y azul queden en una escala de 0 a 1, y luego busca el mayor y el menor de los tres. La luminosidad es el promedio del mayor y el menor. La saturación sale de la diferencia entre ambos, y el tono depende de qué canal es el mayor y de la distancia entre los otros dos. Por ejemplo, rgb(14, 124, 134) se convierte en hsl(185, 81%, 29%). El conversor de arriba hace todo el cálculo al instante para cualquier color que escribas."),
("¿Cuál es el valor HSL de rgb(14, 124, 134)?", "hsl(185, 81%, 29%). Es el verde azulado profundo de ToolNova: un tono de 185 grados (verde azulado), 81% de saturación (un color vivo y puro) y 29% de luminosidad (bastante oscuro). Pega 14, 124, 134 en el conversor de arriba para verlo con sus valores HSLA y HEX y una muestra en vivo."),
("¿Cuál es la diferencia entre HSL y HSV?", "Ambos describen un color con un ángulo de tono, pero miden las otras dos partes de forma distinta. HSL usa saturación y luminosidad: 100% de luminosidad es blanco y 0% es negro, con el color puro al 50% de luminosidad. HSV (también llamado HSB) usa saturación y valor (brillo): 100% de valor es la versión más brillante del color y 0% de valor es negro. El mismo color RGB tiene números de S y L/V distintos en los dos sistemas, así que comprueba siempre cuál muestra una herramienta: este conversor usa HSL."),
("¿Por qué otra herramienta muestra un valor HSL ligeramente distinto para el mismo color RGB?", "Por el redondeo. Los valores HSL suelen mostrarse como números enteros, así que un tono de 10,6 grados se convierte en 11 y una luminosidad de 49,4% en 49%. Dos herramientas pueden redondear el mismo valor exacto de forma distinta en un paso, y convertir un valor HSL redondeado de vuelta a RGB puede desplazar un canal en 1: por ejemplo, hsl(11, 100%, 60%) vuelve como rgb(255, 88, 51) en lugar del rgb(255, 87, 51) original. Una diferencia de un paso en un canal es invisible en pantalla."),
("¿Cómo se convierte HSL a RGB?", "Se calcula el croma (la intensidad del color) a partir de la saturación y la luminosidad, luego se usa el ángulo del tono para saber cuánto de cada canal necesita el color y se suma el desplazamiento de luminosidad. El conversor de arriba tiene una sección de HSL a RGB que lo hace por ti: hsl(185, 81%, 29%) vuelve exactamente a rgb(14, 124, 134). Recuerda la advertencia del redondeo: un valor HSL redondeado puede volver con un canal desplazado en un paso, lo cual es normal e invisible."),
("¿Cuáles son los valores HSL del blanco, el negro y el gris?", "El blanco es hsl(0, 0%, 100%) y el negro es hsl(0, 0%, 0%): ambos tienen 0% de saturación porque no hay color en ellos. Cualquier gris, como rgb(128, 128, 128), es hsl(0, 0%, 50%). Cuando la saturación es 0%, el número del tono no significa nada (se muestra como 0 por convención) porque un gris no tiene tono: solo cambia la luminosidad al pasar del negro al blanco."),
("¿Mis datos de color se suben o se guardan en algún sitio?", "No. La conversión ocurre por completo en tu navegador y nada de lo que escribes sale de tu dispositivo. Puedes convertir colores de marca o códigos de paleta sin publicar aquí sin que nada se envíe ni se guarde en ningún sitio."),
],
"related": [("conversor-de-colores", "Conversor de colores"), ("hex-a-rgb", "Conversor de HEX a RGB"), ("compresor-de-imagenes", "Compresor de imágenes"), ("generador-codigo-qr", "Generador de código QR")],
}

ES_TOOLS["rgb-a-hex"] = {
"en_slug": "rgb-to-hex",
"name": "Conversor de RGB a HEX", "h1": "Conversor de RGB a HEX",
"title": "Conversor de RGB a HEX gratis | ToolNova",
"desc": "Convierte cualquier color RGB a HEX al instante: escribe 14, 124, 134 y obtén #0E7C86 con RGBA y HSL, listo para copiar. Gratis y sin registro.",
"lead": "Tu guía de estilo pide HEX pero tu herramienta de diseño te dio RGB? Escribe los tres números — 14, 124, 134, por ejemplo — y obtén el código HEX exacto (#0E7C86) con los valores RGBA y HSL y CSS listo para copiar, con una muestra en vivo para ver el color mientras conviertes. También funciona al revés: de HEX a RGB. Gratis, al instante y 100% local en tu navegador · sin registro.",
"sections": [
("Por qué necesitas HEX si ya tienes los valores RGB",
"""<p>RGB describe un color con tres números, cada uno de 0 a 255: rojo, verde y azul. HEX describe el mismo color con los mismos tres números escritos en hexadecimal (base 16) en lugar de decimal (base 10), unidos detrás de una #. Convertir es cuestión de traducir cada canal de base 10 a base 16.</p>
<p>La razón práctica es sencilla: HEX es la forma abreviada que usan casi todas las herramientas de diseño y guías de estilo. Las guías de marca escriben #0E7C86, no rgb(14, 124, 134); los selectores de color, las variables CSS y los archivos de diseño aceptan hex directamente, y es más corto de guardar y de compartir. RGB es la forma que necesitas para la transparencia (rgba), HEX es la forma que guardas en la guía de estilo.</p>"""),
("Cómo convertir RGB a HEX, paso a paso",
"""<ol>
<li><strong>Convierte cada canal a hex.</strong> Divide el número entre 16: el cociente es el primer dígito hex y el resto es el segundo. 124 ÷ 16 es 7 con resto 12 — y 12 en hex es C — así que 124 se convierte en 7C.</li>
<li><strong>Añade un cero delante a los dígitos sueltos.</strong> Un canal menor de 16 se convierte en un solo dígito hex, pero un código hex necesita dos por canal: 14 se convierte en 0E, 5 en 05 y 0 en 00.</li>
<li><strong>Une las tres parejas detrás de una #.</strong> 14, 124 y 134 se convierten en 0E, 7C y 86, unidos como #0E7C86.</li>
</ol>"""),
("Ejemplo práctico: el verde azulado de ToolNova",
"""<div class="example"><p>Un desarrollador copia un verde azulado de un archivo de diseño: <strong>rgb(14, 124, 134)</strong>. La guía de estilo lo quiere en hex, así que convierte cada canal: 14 es 0E (14 ÷ 16 es 0 con resto 14, y 14 en hex es E), 124 es 7C (7 con resto 12, y 12 es C), 134 es 86 (8 con resto 6). Unidos, eso es <strong>#0E7C86</strong> — escribe los tres números arriba y el conversor lo confirma exactamente, con hsl(185, 81%, 29%) al lado.</p>
<p>La regla del cero inicial es lo que más confunde: el canal rojo aquí es 14, que por sí solo es un solo dígito hex (E). Sin el cero de relleno saldría #E7C86 — cinco dígitos, que ningún selector de color acepta. Una segunda comprobación con un acento cálido, rgb(255, 87, 51), da #FF5733 (255 es FF, 87 es 57, 51 es 33); y rgb(255, 85, 51) da #FF5533, la forma expandida del código abreviado #F53.</p></div>"""),
("Colores habituales: referencia rápida de RGB a HEX",
"""<p>Los colores que más se buscan, convertidos y comprobados: escribe cualquiera de ellos en el conversor de arriba para confirmarlo:</p>
<table class="legal">
  <tr><th>Color</th><th>RGB</th><th>HEX</th></tr>
  <tr><td>Blanco</td><td>rgb(255, 255, 255)</td><td>#FFFFFF</td></tr>
  <tr><td>Negro</td><td>rgb(0, 0, 0)</td><td>#000000</td></tr>
  <tr><td>Rojo</td><td>rgb(255, 0, 0)</td><td>#FF0000</td></tr>
  <tr><td>Verde</td><td>rgb(0, 255, 0)</td><td>#00FF00</td></tr>
  <tr><td>Azul</td><td>rgb(0, 0, 255)</td><td>#0000FF</td></tr>
  <tr><td>Amarillo</td><td>rgb(255, 255, 0)</td><td>#FFFF00</td></tr>
  <tr><td>Naranja</td><td>rgb(255, 165, 0)</td><td>#FFA500</td></tr>
  <tr><td>Morado</td><td>rgb(128, 0, 128)</td><td>#800080</td></tr>
  <tr><td>Rosa</td><td>rgb(255, 192, 203)</td><td>#FFC0CB</td></tr>
  <tr><td>Gris</td><td>rgb(128, 128, 128)</td><td>#808080</td></tr>
  <tr><td>Verde azulado</td><td>rgb(14, 124, 134)</td><td>#0E7C86</td></tr>
  <tr><td>Coral</td><td>rgb(255, 87, 51)</td><td>#FF5733</td></tr>
</table>"""),
("Consejos para usar RGB y HEX juntos",
"""<ul>
<li><strong>Guarda el código hex como fuente de verdad.</strong> HEX es más corto de guardar en una guía de estilo, y RGB se deriva de él en un solo paso: nunca mantengas dos listas separadas que puedan desincronizarse. O abre el <a href="../conversor-de-colores/">Conversor de colores</a> completo para comparar HEX, RGB y HSL lado a lado.</li>
<li><strong>Usa RGBA para transparencias, sombras y efectos al pasar el ratón.</strong> rgba(14, 124, 134, 0.5) tiñe sin ocultar lo que hay debajo; un color hex plano no puede hacerlo. La forma hex de 8 dígitos #0E7C8680 funciona en navegadores modernos, pero rgba() sigue siendo la opción más segura.</li>
<li><strong>Mira la muestra, no solo los números.</strong> Un error de tipeo en un valor RGB puede cambiar el color de forma sutil (124 frente a 125 no se nota en números, pero sí en pantalla). La muestra en vivo de arriba lo delata de un vistazo.</li>
<li><strong>Recuerda la regla del cero.</strong> Cualquier canal menor de 16 necesita un cero delante: 14 es 0E, no E. Olvidarlo produce un código de 5 dígitos que rompe los selectores de color.</li>
<li><strong>Copia el HEX, no lo reescribas.</strong> Un dígito transpuesto convierte el verde azulado de una marca en el azul de otra. Los botones de copiar de arriba pegan el valor exacto.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Saltarse el cero inicial.</strong> rgb(14, 124, 134) es #0E7C86, no #E7C86. Un código hex debe tener exactamente seis dígitos (más la #).</li>
<li><strong>Confundir el orden de los canales.</strong> rgb(255, 87, 51) es rojo 255, verde 87, azul 51 — #FF5733, no #3357FF. Intercambiar rojo y azul convierte un naranja en un azul.</li>
<li><strong>Leer los dígitos hex como decimales.</strong> 7C no es 7 × 10 + 12 = 82, es 7 × 16 + 12 = 124. Leer las parejas hex como números corrientes es el error de conversión más común.</li>
<li><strong>Pegar un código hex en un campo RGB.</strong> #FF5733 y rgb(255, 87, 51) describen el mismo color pero son notaciones distintas: un campo que espera tres números rechazará la forma hex. Convierte primero y luego pega.</li>
</ul>"""),
],
"faqs": [
("¿Cómo se convierte RGB a HEX?", "Convierte cada número RGB (0–255) en un número hexadecimal de dos dígitos y luego une las tres parejas con una # delante. Por ejemplo, rgb(255, 87, 51) se convierte en #FF5733, porque 255 es FF, 87 es 57 y 51 es 33 en hex. El conversor de arriba lo hace al instante para cualquier valor RGB que escribas."),
("¿Cuál es el código HEX de rgb(14, 124, 134)?", "#0E7C86. Los tres canales se convierten así: 14 → 0E, 124 → 7C y 134 → 86, dando el verde azulado profundo que se usa en todo este sitio. Escribe 14, 124, 134 en el conversor de arriba para verlo con sus valores RGBA y HSL y una muestra en vivo."),
("¿Qué pasa con los números RGB menores de 16, como el 14?", "Llevan un cero delante para que cada canal tenga exactamente dos dígitos hex. 14 se convierte en 0E, 5 en 05 y 0 en 00: así rgb(5, 10, 15) es #050A0F, no #5AF. Sin el relleno, el código quedaría más corto de seis dígitos y un selector de color lo leería mal."),
("¿Cómo se convierte HEX de vuelta a RGB?", "Divide el código hex en tres parejas de dígitos y convierte cada pareja de hexadecimal (base 16) a decimal (base 10). Por ejemplo, #FF5733 se divide en FF, 57 y 33, que son 255, 87 y 51 en decimal, así que el valor RGB es rgb(255, 87, 51). El conversor de arriba tiene una sección de HEX a RGB que lo hace por ti."),
("¿Por qué necesito HEX si ya tengo los valores RGB?", "Porque HEX es la abreviatura que usan casi todas las herramientas de diseño y guías de estilo. Las guías de marca escriben #0E7C86, no rgb(14, 124, 134); los selectores de color, las variables CSS y los archivos de diseño aceptan hex directamente, y es más corto de guardar y de compartir. RGB es la forma que necesitas para la transparencia (rgba), HEX es la forma que guardas en la guía de estilo."),
("¿Se puede convertir RGBA (con transparencia) a HEX?", "Sí, con hex de 8 dígitos: convierte el valor alfa igual que un canal de color, de 0 a 1 a 00 a FF. rgba(14, 124, 134, 0.5) es #0E7C8680, porque 0,5 × 255 se redondea a 128, que es 80 en hex. Los navegadores modernos aceptan el hex de 8 dígitos en CSS, pero los antiguos no: rgba() sigue siendo la opción más segura para la transparencia."),
("¿Mis datos de color se suben o se guardan en algún sitio?", "No. La conversión ocurre por completo en tu navegador y nada de lo que escribes sale de tu dispositivo. Puedes convertir colores de marca o códigos de paleta sin publicar aquí sin que nada se envíe ni se guarde en ningún sitio."),
],
"related": [("conversor-de-colores", "Conversor de colores"), ("hex-a-rgb", "Conversor de HEX a RGB"), ("rgb-a-hsl", "Conversor de RGB a HSL"), ("compresor-de-imagenes", "Compresor de imágenes")],
}

ES_TOOLS["calculadora-de-edad"] = {
"en_slug": "age-calculator",
"name": "Calculadora de edad", "h1": "Calculadora de edad",
"title": "Calculadora de edad exacta online gratis | ToolNova",
"desc": "Calcula tu edad exacta en años, meses y días, con los días totales vividos, el día de la semana en que naciste y la cuenta atrás para tu próximo cumpleaños.",
"lead": "Escribe una fecha de nacimiento y obtén al instante la edad exacta en años, meses y días, además de los días y semanas totales vividos, el día de la semana en que naciste y cuántos días faltan para tu próximo cumpleaños. Sirve para formularios, requisitos de edad y para resolver de una vez esa discusión familiar sobre quién es mayor por días.",
"sections": [
("Por qué «¿cuántos años tengo?» es más difícil de lo que parece",
"""<p>Restar años es fácil; la edad exacta, no. Entre medias están los años bisiestos (con su regla incómoda: los años divisibles entre 100 no son bisiestos, salvo que también lo sean entre 400), meses de cuatro duraciones distintas y la pregunta clave de si el cumpleaños de este año ya pasó o no. Por eso los formularios que piden una edad exacta — admisión escolar, solicitudes de seguro o de visa, inscripciones en ligas deportivas, jubilación — no aceptan un «más o menos 34».</p>
<p>Esta calculadora hace bien la aritmética del calendario. Además del resultado principal en años, meses y días, muestra los días y semanas totales vividos (una cifra que sorprende a todo el mundo: la mayoría de las personas de 30 años ya pasaron los 10.000 días sin darse cuenta), el día de la semana del nacimiento y los días que faltan para el próximo cumpleaños. Y puedes fijar la «edad en la fecha» en cualquier día, pasado o futuro, que es lo que la hace realmente útil para plazos: no solo cuántos años tiene alguien hoy, sino cuántos tendrá el día que importa.</p>"""),
("Cómo usar la calculadora de edad",
"""<ol>
<li>Escribe la fecha de nacimiento con el selector de fecha.</li>
<li>Deja la «edad en la fecha» en hoy, o elige cualquier otra fecha: el primer día de clases, la fecha límite de una competición, una fecha de jubilación.</li>
<li>Pulsa «Calcular edad» y lee el desglose completo: años, meses, días, totales, día de nacimiento y cuenta atrás del próximo cumpleaños.</li>
<li>Pruébala con familiares: a los niños les fascina descubrir su número de «días totales».</li>
</ol>"""),
("Ejemplo resuelto",
"""<div class="example"><p>Toma a alguien nacido el <strong>10 de junio de 1998</strong> y pregunta su edad el <strong>22 de octubre de 2026</strong>. La calculadora responde: <strong>28 años, 4 meses y 12 días</strong>, con <strong>10.361 días vividos (1.480 semanas)</strong>, nacido un <strong>miércoles</strong> y <strong>231 días</strong> para su próximo cumpleaños.</p>
<p>Ahora mueve la «edad en la fecha» al <strong>1 de septiembre de 2026</strong>, un corte escolar típico. Un niño nacido el 28 de agosto de 2020 tiene 6 años y 4 días: apenas cumple el requisito. Uno nacido el 3 de septiembre de 2020 tiene 5 años, 11 meses y 29 días: le faltan dos días y espera un año. Por eso existen las calculadoras exactas: «cumple seis en septiembre» no basta cuando quien decide es una fecha límite.</p></div>"""),
("Consejos para respuestas exactas",
"""<ul>
<li><strong>Usa la fecha de los documentos oficiales.</strong> Sorprende cuántos cumpleaños que se celebran en familia difieren en un día (o un año) de la fecha registrada. Para un trámite, manda el documento.</li>
<li><strong>Pregunta lo que el formulario realmente pregunta.</strong> «Edad» suele significar la edad hoy, pero muchos requisitos se refieren a la edad en una fecha concreta: el día de un examen, el inicio de un curso, el 31 de diciembre. Fija esa fecha explícitamente.</li>
<li><strong>Recuerda la regla del cumpleaños.</strong> Cumples un año más el día de tu cumpleaños, no el 1 de enero. Alguien nacido en diciembre tiene la edad menor durante casi todo el año natural.</li>
<li><strong>Los días totales son un hito divertido.</strong> El día 10.000 de vida llega alrededor de los 27 años y 4 meses. No necesita regalos, pero merece tarta.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Restar solo los años y parar ahí.</strong> 2026 menos 1998 son 28, pero hasta que pase el cumpleaños de junio esa persona sigue teniendo 27. En los meses y días es donde viven los errores.</li>
<li><strong>Ignorar los bisiestos al contar días.</strong> Estimar con 365 × años se queda corto un día por cada 29 de febrero vivido: siete u ocho días a los 30 años.</li>
<li><strong>Mezclar formatos de fecha.</strong> 03/04/2000 es el 3 de abril en gran parte del mundo y el 4 de marzo en Estados Unidos. El selector de fecha de esta calculadora evita esa ambigüedad: úsalo en vez de escribir la fecha a mano.</li>
<li><strong>Usar la fecha que se celebra en vez de la registrada.</strong> Para una fiesta da igual; para una admisión o un seguro, un día de diferencia puede dejarte fuera.</li>
</ul>"""),
],
"faqs": [
("¿Cómo se calcula la edad exacta?", "Se comparan año, mes y día de la fecha de nacimiento con los de la fecha elegida, ajustando hacia atrás cuando el día o el mes actual aún no alcanzan al del nacimiento. Así salen los años completos, los meses completos restantes y los días restantes, en lugar de una simple resta de años."),
("¿La calculadora tiene en cuenta los años bisiestos?", "Sí. El conteo de días totales se hace sobre el calendario real, incluyendo cada 29 de febrero vivido. Por eso el total de días no coincide con multiplicar los años por 365."),
("¿Puedo calcular la edad en una fecha pasada o futura?", "Sí. Cambia la «edad en la fecha» a cualquier día: el inicio de un curso, la fecha de un examen, una jubilación. Es la forma de saber si alguien cumplirá un requisito de edad justo a tiempo."),
("¿Por qué los días totales no son los años multiplicados por 365?", "Porque los años bisiestos añaden un día cada cuatro años (con excepciones) y porque la edad en años cumplidos no incluye los meses y días parciales del año en curso. A los 30 años, la diferencia ronda una semana."),
("¿Cómo sé en qué día de la semana nací?", "La calculadora lo muestra automáticamente al calcular: el día de la semana de la fecha de nacimiento. Es un dato curioso para cumpleaños, pero también útil para verificar fechas antiguas en documentos."),
("¿El resultado sirve para trámites oficiales?", "Sirve como cálculo orientativo y casi siempre coincide con el oficial, porque sigue las mismas reglas del calendario. Para un trámite, la fecha que vale es la de tu documento de identidad o acta de nacimiento."),
],
"related": [("calculadora-imc", "Calculadora de IMC"), ("calculadora-de-porcentajes", "Calculadora de porcentajes"), ("conversor-de-unidades", "Conversor de unidades"), ("contador-de-palabras", "Contador de palabras")],
}

UI_MAP["age-calculator"] = [
    ("Date of birth", "Fecha de nacimiento"),
    ("Age at date", "Edad en la fecha"),
    ("🎂 Calculate Age", "🎂 Calcular edad"),
    ("<span>Years</span>", "<span>Años</span>"),
    ("<span>Months</span>", "<span>Meses</span>"),
    ("<span>Days</span>", "<span>Días</span>"),
    ("<span>Total days</span>", "<span>Días totales</span>"),
    ("<span>Total weeks</span>", "<span>Semanas totales</span>"),
    ("<span>Born on</span>", "<span>Nació un</span>"),
    ("<span>Next birthday in</span>", "<span>Próximo cumpleaños en</span>"),
    ("Please choose a date of birth first.", "Elige primero una fecha de nacimiento."),
    ("The “age at date” is before the birth date. Please check the dates.", "La «edad en la fecha» es anterior a la fecha de nacimiento. Revisa las fechas."),
    ("Sunday", "domingo"),
    ("Monday", "lunes"),
    ("Tuesday", "martes"),
    ("Wednesday", "miércoles"),
    ("Thursday", "jueves"),
    ("Friday", "viernes"),
    ("Saturday", "sábado"),
    ("Exact age: ", "Edad exacta: "),
    (" years, ", " años, "),
    (" months and ", " meses y "),
    ("toNext+' days'", "toNext+' días'"),
    (" days.</span>", " días.</span>"),
    ("toLocaleString('en-US'", "toLocaleString('es-ES'"),
]

ES_TOOLS["calculadora-imc"] = {
"en_slug": "bmi-calculator",
"name": "Calculadora de IMC", "h1": "Calculadora de IMC",
"title": "Calculadora de IMC online gratis | ToolNova",
"desc": "Calcula tu índice de masa corporal en kilos y centímetros o en libras, pies y pulgadas, con tu categoría y el rango de peso saludable para tu estatura.",
"lead": "Calcula tu índice de masa corporal (IMC) en unidades métricas o imperiales y descubre en qué categoría cae — bajo peso, saludable, sobrepeso u obesidad — junto con el rango de peso saludable para tu estatura. Un primer contexto rápido para tu salud, con explicaciones honestas sobre lo que el IMC puede decirte y lo que no.",
"sections": [
("Qué es el IMC y qué no es",
"""<p>El IMC es una fórmula sencilla con una larga historia: tu peso en kilos dividido entre el cuadrado de tu estatura en metros. La ideó en la década de 1830 el estadístico belga Adolphe Quetelet y se adoptó en todo el mundo porque solo necesita una báscula y una cinta métrica. Médicos y aseguradoras la usan como primer filtro: en poblaciones grandes, el IMC se correlaciona razonablemente bien con la grasa corporal y con el riesgo de afecciones como la diabetes tipo 2 y las enfermedades del corazón.</p>
<p>Y aquí va la parte honesta, porque importa: el IMC no sabe nada de ti en particular. No distingue músculo de grasa, así que un deportista de fuerza puede caer en «sobrepeso» con poca grasa corporal. No muestra dónde se acumula la grasa, se comporta distinto según la edad y el origen étnico, y nunca se diseñó para diagnosticar nada. Bien usado, es un punto de partida para conversar con un médico, junto con la cintura, la tensión, la actividad y los antecedentes familiares. Mal usado, como veredicto sobre la salud de una persona, engaña. Esta calculadora te da el número y el contexto juntos.</p>"""),
("Cómo usar la calculadora de IMC",
"""<ol>
<li>Elige tus unidades: métrico (kilos y centímetros) o imperial (libras, pies y pulgadas).</li>
<li>Escribe tu peso y tu estatura. Para un número más estable, pésate por la mañana y mide tu estatura descalzo: la mayoría somos un poco más bajos al final del día.</li>
<li>Pulsa «Calcular IMC» para ver tu puntuación, su categoría y el rango de peso saludable calculado para tu estatura.</li>
<li>Revísalo con el tiempo, no a diario. El peso fluctúa de forma natural uno o dos kilos con el agua y las comidas; lo que cuenta es la tendencia a lo largo de meses.</li>
</ol>"""),
("Ejemplo resuelto",
"""<div class="example"><p>Un caso típico: <strong>70 kg y 175 cm</strong>. La cuenta es 70 ÷ 1,75² = 70 ÷ 3,0625 = <strong>22,9</strong>, cómodamente dentro de la franja saludable de 18,5 a 24,9. La calculadora también invierte la fórmula: para 175 cm, el rango de peso saludable es de <strong>56,7 kg a 76,3 kg</strong>.</p>
<p>La misma persona con 85 kg obtiene un IMC de 27,8 («sobrepeso») y puede ver que necesitaría perder unos 8,7 kg para llegar a lo alto del rango saludable. Con 52 kg, el IMC baja a 17,0 («bajo peso»), un recordatorio de que la báscula tiene un suelo saludable además de un techo, y de que estar por debajo también conlleva sus propios riesgos.</p></div>"""),
("Qué significa tu número",
"""<ul>
<li><strong>Bajo peso (menos de 18,5):</strong> puede indicar una alimentación insuficiente o alguna afección subyacente. Vale la pena comentarlo con un médico, sobre todo si la pérdida no fue buscada.</li>
<li><strong>Saludable (18,5–24,9):</strong> la franja asociada al menor riesgo a nivel de población. Mantenerse activo importa también aquí: un IMC saludable con cero ejercicio no es el panorama completo.</li>
<li><strong>Sobrepeso (25–29,9):</strong> un empujón, no una alarma. Muchas personas en esta franja son metabólicamente sanas, pero el riesgo empieza a subir, y la circunferencia de cintura añade contexto útil.</li>
<li><strong>Obesidad (30 o más):</strong> el riesgo de varias enfermedades crónicas sube con más fuerza. Un médico puede ayudarte a separar lo que el número significa para ti en persona y qué hacer al respecto.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Usar el IMC en niños y adolescentes.</strong> Los menores de 20 años necesitan tablas de percentiles por edad y sexo, no los cortes de adultos. Un IMC de 22 significa algo distinto a los 12 años que a los 32.</li>
<li><strong>Tratarlo como un porcentaje de grasa corporal.</strong> No lo es. Dos personas con el mismo IMC pueden tener composiciones corporales muy distintas.</li>
<li><strong>Pesarse cada día y reaccionar a cada gramo.</strong> El agua, la sal y las comidas mueven la báscula a diario. Pésate en las mismas condiciones y mira la tendencia semanal o mensual.</li>
<li><strong>Medir la estatura con zapatos o encorvado.</strong> Un par de centímetros de error cambia el resultado más de lo que parece, porque la estatura va al cuadrado en la fórmula.</li>
</ul>"""),
],
"faqs": [
("¿Cuál es la fórmula del IMC?", "En unidades métricas: peso en kilos dividido entre la estatura en metros al cuadrado (kg/m²). Por ejemplo, 70 kg y 1,75 m dan 70 ÷ 3,0625 = 22,9. La calculadora hace la conversión automáticamente si usas libras, pies y pulgadas."),
("¿Cuáles son las categorías del IMC?", "Según la OMS: menos de 18,5 es bajo peso; de 18,5 a 24,9, saludable; de 25 a 29,9, sobrepeso; y 30 o más, obesidad. Son cortes de población, no diagnósticos individuales."),
("¿Un IMC alto significa siempre mala salud?", "No. El IMC no distingue músculo de grasa, así que una persona muy musculosa puede salir en «sobrepeso» estando sana. Por eso conviene interpretarlo junto con la cintura, la actividad física, la tensión y los análisis."),
("¿Sirve el IMC para niños y adolescentes?", "No con estos cortes. En menores se usan percentiles por edad y sexo, porque un mismo valor cambia de significado según la etapa de crecimiento. Consulta al pediatra para interpretarlo en niños."),
("¿Cada cuánto debería calcular mi IMC?", "Cada pocas semanas o cada mes basta. El peso diario fluctúa por agua y comidas, así que los cambios reales solo se ven en la tendencia a lo largo de meses."),
("¿El IMC es un diagnóstico médico?", "No. Es una herramienta de cribado, un primer número para orientar una conversación con un profesional de la salud. Nunca sustituye una valoración médica completa."),
],
"related": [("calculadora-de-edad", "Calculadora de edad"), ("calculadora-de-porcentajes", "Calculadora de porcentajes"), ("conversor-de-unidades", "Conversor de unidades"), ("contador-de-palabras", "Contador de palabras")],
}

UI_MAP["bmi-calculator"] = [
    ("Healthy range for you", "Rango saludable para ti"),
    ("Your BMI is ", "Tu IMC es "),
    ("<label>Units</label>", "<label>Unidades</label>"),
    ("Metric (kg / cm)", "Métrico (kg / cm)"),
    ("Imperial (lb / ft + in)", "Imperial (lb / pies + pulgadas)"),
    ("Weight (kg)", "Peso (kg)"),
    ("Height (cm)", "Altura (cm)"),
    ("Weight (lb)", "Peso (lb)"),
    ("Height (feet)", "Altura (pies)"),
    ("Height (inches)", "Altura (pulgadas)"),
    ("e.g. ", "p. ej. "),
    ("⚖️ Calculate BMI", "⚖️ Calcular IMC"),
    ("Your BMI", "Tu IMC"),
    ("Category", "Categoría"),
    ("Please enter a valid weight and height.", "Escribe un peso y una altura válidos."),
    ("Underweight", "Bajo peso"),
    ("Healthy", "Saludable"),
    ("Overweight", "Sobrepeso"),
    ("Obese", "Obesidad"),
    (" — category: ", " — categoría: "),
    (".</span> This is a general guide, not medical advice.", ".</span> Es solo una orientación general, no un consejo médico."),
]

ES_TOOLS["calculadora-emi"] = {
"en_slug": "emi-calculator",
"name": "Calculadora de EMI", "h1": "Calculadora de EMI",
"title": "Calculadora de EMI y cuotas de préstamo online gratis | ToolNova",
"desc": "Calcula la cuota mensual, los intereses totales y el coste total de cualquier préstamo — hipoteca, coche o personal — antes de firmar nada.",
"lead": "Consulta tu cuota mensual exacta, los intereses totales y el coste total de cualquier préstamo — hipoteca, coche, personal o de negocio — antes de firmar nada. Cambia la cantidad, la tasa o el plazo y observa lo que cada uno cuesta de verdad. La herramienta muestra el símbolo $ de forma genérica: la matemática es idéntica en dólares, euros, pesos o cualquier otra moneda.",
"sections": [
("La EMI, explicada sin jerga",
"""<p>EMI son las siglas en inglés de <em>Equated Monthly Installment</em>: la cuota mensual fija que pagas al prestamista hasta saldar un préstamo. Cada cuota tiene una parte de intereses y otra de capital (la cantidad que pediste prestada). Las primeras cuotas son sobre todo intereses; las últimas, sobre todo capital. Ese reparto cambia mes a mes y se llama amortización.</p>
<p>Los datos siempre son los mismos tres: cuánto pides, la tasa de interés anual y el plazo en meses. Pero el resultado que más importa no es la cuota mensual: es el <strong>interés total</strong>, el precio real de pedir prestado, que nunca aparece en la publicidad. Úsala para hipotecas, préstamos de coche, personales, de estudios y créditos de negocio. Úsala antes de hablar con un prestamista, al comparar dos ofertas que suenan «asequibles», y cada vez que un vendedor te presente un plazo más largo como si fuera un descuento. Normalmente no lo es: es interés disfrazado de cuota amigable.</p>"""),
("Cómo usar la calculadora de EMI",
"""<ol>
<li>Escribe la cantidad del préstamo: lo que realmente vas a pedir, después de cualquier entrada inicial.</li>
<li>Escribe la tasa de interés anual. Si tienes la TAE real de la oferta, úsala; no una tasa promocional de los primeros meses.</li>
<li>Escribe el plazo en meses: 12 por año, así que un préstamo a 5 años son 60 meses y una hipoteca a 30 años son 360.</li>
<li>Pulsa «Calcular cuota» y estudia los cuatro resultados: cuota mensual, intereses totales, total a pagar y porcentaje de intereses, es decir, qué parte de todo lo que pagas no compra nada.</li>
</ol>"""),
("Ejemplo resuelto",
"""<div class="example"><p>Pide <strong>25.000 $ al 7,5 % durante 60 meses</strong> (los valores por defecto de la herramienta: un préstamo de coche típico). La cuota mensual es de <strong>500,95 $</strong>. Suena manejable… hasta que lees los totales: devolverás <strong>30.057 $</strong>, es decir, <strong>5.057 $ de intereses</strong>, alrededor del 17 % de todo lo que pagas.</p>
<p>Ahora prueba la sugerencia del vendedor: estirar a 84 meses y la cuota baja a unos 383 $, pero los intereses totales suben a unos 7.200 $. «Ahorraste» 118 $ al mes y pagaste unos 2.150 $ extra por el privilegio. Prueba el mismo préstamo a 36 meses y los intereses caen a unos 3.000 $. El mismo coche, la misma tasa: solo el plazo mueve el coste en miles. Ese es el experimento que conviene hacer con cada oferta de préstamo que recibas.</p>
<p>La fórmula que hay detrás es: cuota = P × r × (1 + r)<sup>n</sup> ÷ ((1 + r)<sup>n</sup> − 1), donde P es la cantidad prestada, r la tasa mensual (tasa anual ÷ 1200) y n el número de cuotas.</p></div>"""),
("Consejos para pedir prestado más barato",
"""<ul>
<li><strong>Acorta el plazo antes de achicar la cuota.</strong> Si puedes permitirte la cuota mensual más alta, un plazo más corto es el mayor ahorro de intereses que existe.</li>
<li><strong>Compara intereses totales, no cuotas mensuales.</strong> La cuota es el número con el que el prestamista quiere que juzgues, porque cualquier préstamo puede parecer barato si se estira lo suficiente.</li>
<li><strong>Una entrada inicial mayor vence a un descuento en la tasa.</strong> Reduce el capital desde el primer día: cada unidad no pedida es una unidad que nunca genera intereses.</li>
<li><strong>Observa el efecto de la tasa a escala hipotecaria.</strong> En un préstamo de 300.000 $ a 30 años, el 6 % cuesta unos 347.500 $ en intereses; el 7 %, unos 418.500 $. Un punto porcentual: alrededor de 71.000 $. Negocia en consecuencia.</li>
<li><strong>Revisa las penalizaciones por pago anticipado</strong> antes de planear cuotas extra: algunos préstamos cobran por el favor de pagar antes.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Poner años donde van meses.</strong> El plazo de esta herramienta va en meses. Un «30» significa un préstamo de 2 años y medio, no de 30 años: para una hipoteca a 30 años escribe 360.</li>
<li><strong>Usar la tasa promocional en vez de la TAE.</strong> Una tasa de bienvenida baja que luego sube hace que la cuota real sea muy distinta de la calculada.</li>
<li><strong>Olvidar que la estimación no lo incluye todo.</strong> El resultado excluye impuestos, seguros y comisiones, que en una hipoteca real pueden sumar una cantidad importante a la cuota.</li>
<li><strong>Juzgar solo por «me cabe en el mes».</strong> Una cuota cómoda durante más años puede costar miles más en intereses. Mira siempre el total a pagar.</li>
</ul>"""),
],
"faqs": [
("¿Qué es una EMI?", "Es la cuota mensual fija de un préstamo: la misma cantidad cada mes hasta saldar la deuda. Cada cuota combina intereses y capital, con más intereses al principio y más capital al final."),
("¿Cuál es la fórmula de la EMI?", "Cuota = P × r × (1 + r)ⁿ ÷ ((1 + r)ⁿ − 1), donde P es la cantidad prestada, r la tasa de interés mensual (tasa anual dividida entre 1200) y n el número de cuotas. La calculadora la aplica automáticamente."),
("¿Qué pasa si la tasa de interés es 0 %?", "Entonces no hay intereses que repartir y la cuota es simplemente la cantidad dividida entre los meses: un préstamo de 12.000 $ a 24 meses sale a 500 $ al mes."),
("¿Por qué las primeras cuotas son casi todo intereses?", "Porque los intereses se calculan sobre el saldo pendiente, que al principio es máximo. A medida que el capital baja, la parte de intereses de cada cuota también baja y la de capital sube."),
("¿Conviene pagar cuotas extra o adelantar pagos?", "Normalmente sí: cada pago extra reduce el capital y, con él, todos los intereses futuros. Pero primero verifica que tu préstamo no cobre penalización por pago anticipado."),
("¿La calculadora incluye impuestos, seguros y comisiones?", "No. El resultado es solo capital más intereses. En una hipoteca real, impuestos, seguros y comisiones se suman aparte a la cuota mensual."),
],
"related": [("calculadora-de-porcentajes", "Calculadora de porcentajes"), ("calculadora-de-edad", "Calculadora de edad"), ("calculadora-imc", "Calculadora de IMC"), ("conversor-de-unidades", "Conversor de unidades")],
}

UI_MAP["emi-calculator"] = [
    ("Loan amount ($)", "Cantidad del préstamo ($)"),
    ("Annual interest rate (%)", "Tasa de interés anual (%)"),
    ("Term (months)", "Plazo (meses)"),
    ("🏦 Calculate Payment", "🏦 Calcular cuota"),
    ("Monthly payment", "Cuota mensual"),
    ("Total interest", "Intereses totales"),
    ("Total repayment", "Total a pagar"),
    ("Interest share", "Porcentaje de intereses"),
    ("Please enter a valid amount, rate (0 or more) and a term of at least 1 month.", "Escribe una cantidad válida, una tasa (0 o más) y un plazo de al menos 1 mes."),
    (" monthly payments of ", " cuotas mensuales de "),
    (".</span> Estimate only — excludes taxes, insurance and fees.", ".</span> Solo una estimación: no incluye impuestos, seguros ni comisiones."),
    ("toLocaleString('en-US'", "toLocaleString('es-ES'"),
]

ES_TOOLS["calculadora-de-porcentajes"] = {
"en_slug": "percentage-calculator",
"name": "Calculadora de porcentajes", "h1": "Calculadora de porcentajes",
"title": "Calculadora de porcentajes online gratis | ToolNova",
"desc": "Resuelve al instante los tres problemas de porcentajes de todos los días: cuánto es el X % de Y, qué porcentaje es X de Y y el cambio porcentual entre dos valores.",
"lead": "Tres problemas de porcentajes de todos los días, resueltos al instante: cuánto es el X % de Y, qué porcentaje de Y es X y el cambio porcentual de un valor a otro. Descuentos, propinas, impuestos, notas de exámenes y subidas de precios: esta es la matemática que la vida diaria no deja de pedir.",
"sections": [
("Las tres preguntas detrás de casi todo porcentaje",
"""<p>Quita el contexto y casi todo problema de porcentajes es una de tres preguntas. «¿Cuánto es el X % de Y?»: un 20 % de descuento en una chaqueta de 85 $, una propina del 15 % en una cena de 64 $, un impuesto del 8 %. «¿X qué porcentaje de Y es?»: sacaste 43 de 50 en un examen, tu equipo ganó 31 de 82 partidos, una tarea lleva 17 de 20 pasos hechos. «¿Cuál es el cambio porcentual de X a Y?»: el alquiler pasó de 1.200 $ a 1.320 $, una acción bajó de 48 $ a 42 $, tu sueldo subió de 52.000 $ a 55.900 $.</p>
<p>Esta página pone las tres lado a lado, porque en la práctica la gente las confunde constantemente, sobre todo la segunda y la tercera. Los porcentajes se sienten resbaladizos porque son relativos: los mismos 10 $ son el 50 % de 20 $ y el 1 % de 1.000 $. Y esconden una trampa famosa: los porcentajes no se cancelan simétricamente. Un precio que sube 20 % y luego baja 20 % no vuelve a donde empezó, y esta calculadora es la forma más rápida de comprobarlo (prueba: 100 sube 20 % a 120; 120 baja 20 % a 96).</p>"""),
("Cómo usar la calculadora de porcentajes",
"""<ol>
<li>Busca la sección que coincide con tu pregunta: las tres calculadoras están numeradas y etiquetadas en lenguaje claro.</li>
<li>Escribe tus dos números. Los decimales funcionan como esperas: un impuesto del 7,5 % y precios con centavos no son problema.</li>
<li>Lee el resultado mientras escribes. No hay ningún botón de «igual» que buscar.</li>
<li>Comprueba los resultados grandes con una estimación rápida: el 10 % es fácil de hallar (mueve la coma un lugar) y la mayoría de los porcentajes están cerca de un múltiplo de él.</li>
</ol>"""),
("Un ejemplo resuelto para cada pregunta",
"""<div class="example"><p><strong>Descuento:</strong> ¿cuánto es el 30 % de 129,99 $? La primera calculadora dice que el 30 % de 129,99 son 39,00 $, así que pagas 129,99 $ − 39,00 $ = <strong>90,99 $</strong>.</p>
<p><strong>Nota:</strong> respondiste bien 37 de 45 preguntas. La segunda calculadora: 37 es el <strong>82,2 %</strong> de 45, una buena nota en casi cualquier escala.</p>
<p><strong>Cambio:</strong> tu gasto mensual en comida pasó de 640 $ a 736 $. La tercera calculadora informa un <strong>aumento del 15 %</strong>: (736 − 640) ÷ 640 × 100. Sea inflación o gasto extra, al menos ahora es un número con el que puedes actuar.</p></div>"""),
("Consejos para que los porcentajes no te engañen",
"""<ul>
<li><strong>«Por ciento de» y «puntos porcentuales» son distintos.</strong> Una tasa que pasa del 4 % al 5 % sube 1 punto porcentual, pero es un aumento relativo del 25 %. Los titulares explotan esa confusión constantemente.</li>
<li><strong>Ancla con el 10 %.</strong> Para estimar cualquier porcentaje mentalmente: halla el 10 % (mueve la coma un lugar) y escala: el 30 % es tres veces eso, el 5 % es la mitad.</li>
<li><strong>Los cambios sucesivos se multiplican, no se suman.</strong> Una subida del 10 % seguida de otra del 10 % es un aumento total del 21 %, no del 20 %: cada una se aplica sobre una base mayor.</li>
<li><strong>Pregunta siempre «¿porcentaje de qué?».</strong> Un «50 % más» no significa nada hasta que se nombra la base. Es el truco más viejo de la publicidad.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Invertir la fórmula del cambio.</strong> El cambio porcentual siempre es (nuevo − antiguo) ÷ antiguo. Dividir entre el valor nuevo da una respuesta distinta y errónea, y el error crece con cambios grandes.</li>
<li><strong>Creer que subir y luego bajar vuelve a cero.</strong> Subir 50 % y luego bajar 50 % te deja 25 % por debajo del inicio. El porcentaje de bajada actúa sobre el valor ya inflado.</li>
<li><strong>Sumar porcentajes de bases distintas.</strong> «20 % de descuento y luego otro 10 %» es un 28 % de descuento total, no un 30 %: el segundo descuento se aplica sobre el precio ya rebajado.</li>
<li><strong>Confundir el descuento con el precio pagado.</strong> Un 30 % de descuento en 100 $ son 30 $ de descuento y un precio final de 70 $. El número que sale de la calculadora es el descuento, no lo que pagas: réstalo.</li>
</ul>"""),
],
"faqs": [
("¿Cómo se calcula el X % de un número?", "Multiplica el número por el porcentaje y divide entre 100. Por ejemplo, el 20 % de 250 es 250 × 20 ÷ 100 = 50. La primera calculadora lo hace al instante."),
("¿Cómo sé qué porcentaje es X de Y?", "Divide X entre Y y multiplica por 100. Por ejemplo, 30 de 150 son 30 ÷ 150 × 100 = 20 %. Esa es la segunda calculadora de esta página."),
("¿Cuál es la fórmula del cambio porcentual?", "(Valor nuevo − valor antiguo) ÷ valor antiguo × 100. Si el resultado es positivo, es un aumento; si es negativo, una disminución. La base siempre es el valor antiguo, nunca el nuevo."),
("¿Qué diferencia hay entre porcentaje y puntos porcentuales?", "Un punto porcentual es la diferencia aritmética entre dos porcentajes: del 4 % al 5 % hay 1 punto porcentual. El cambio relativo es del 25 % (1 ÷ 4 × 100). No son lo mismo y mezclarlos distorsiona cualquier noticia."),
("¿Por qué subir 20 % y bajar 20 % no vuelve al inicio?", "Porque la bajada se aplica sobre el valor ya subido. De 100 $ subes a 120 $ y luego bajas el 20 % de 120, que son 24 $, así que quedas en 96 $. La segunda operación siempre muerde una base distinta."),
("¿Se puede calcular un cambio porcentual desde cero?", "No. La fórmula divide entre el valor antiguo, y dividir entre cero no está definido. Si el valor inicial es cero, lo correcto es describir el cambio en cantidad absoluta, no en porcentaje."),
],
"related": [("calculadora-emi", "Calculadora de EMI"), ("calculadora-de-edad", "Calculadora de edad"), ("calculadora-imc", "Calculadora de IMC"), ("conversor-de-unidades", "Conversor de unidades")],
}

UI_MAP["percentage-calculator"] = [
    ("1) What is X% of Y?", "1) ¿Cuánto es el X % de Y?"),
    ("2) X is what percent of Y?", "2) ¿Qué porcentaje de Y es X?"),
    ("3) Percentage change from X to Y", "3) Cambio porcentual de X a Y"),
    ("Percent (%)", "Porcentaje (%)"),
    ("Of number (Y)", "Cantidad (Y)"),
    ("Of number", "Cantidad"),
    ("Number (X)", "Número (X)"),
    ("From (old value)", "De (valor inicial)"),
    ("To (new value)", "A (valor final)"),
    ("% of ", "% de "),
    (" is ", " es "),
    ("Cannot divide by zero.", "No se puede dividir entre cero."),
    ("Cannot calculate change from zero.", "No se puede calcular el cambio desde cero."),
    ("Change: ", "Cambio: "),
    ("(increase)", "(aumento)"),
    ("(decrease)", "(disminución)"),
    ("(no change)", "(sin cambio)"),
    (" · Difference: ", " · Diferencia: "),
]

ES_TOOLS["conversor-de-unidades"] = {
"en_slug": "unit-converter",
"name": "Conversor de unidades", "h1": "Conversor de unidades",
"title": "Conversor de unidades online gratis | ToolNova",
"desc": "Convierte longitud, peso y temperatura entre el sistema métrico y el imperial: metros a pies, kilos a libras, Celsius a Fahrenheit y mucho más.",
"lead": "Convierte longitud, peso y temperatura entre unidades métricas e imperiales — metros a pies, kilos a libras, Celsius a Fahrenheit y más — con un botón para invertir la conversión al instante. El traductor para un mundo que se niega a ponerse de acuerdo en cómo medir.",
"sections": [
("Dos mundos de medida, un conversor",
"""<p>La mayor parte del mundo mide en métrico: metros, kilos, Celsius. Estados Unidos — más un reducto de uso cotidiano británico — funciona con pulgadas, libras y Fahrenheit. Todos los demás viven en la zona de choque: recetas de blogs estadounidenses pesadas en onzas, límites de equipaje en kilos, una estatura pedida en pies y pulgadas en un formulario, un pronóstico del tiempo en una unidad en la que no piensas.</p>
<p>Los errores de conversión en esos momentos van de lo gracioso (un pastel con diez veces la harina) a lo famoso: la NASA perdió en 1999 un orbitador de Marte de 125 millones de dólares porque el software de un equipo daba segundos de libra-fuerza mientras otro esperaba newton-segundos. Este conversor cubre las tres categorías que la vida diaria realmente necesita. Longitud: de milímetros a millas, incluida la cadena pulgadas-pies-yardas. Peso: gramos, kilos, toneladas, onzas, libras y stone. Temperatura: Celsius, Fahrenheit y Kelvin, que se maneja con fórmulas y no con una simple proporción, porque las escalas empiezan en ceros distintos, y por eso es la categoría que todo el mundo calcula mal a mano.</p>"""),
("Cómo usar el conversor de unidades",
"""<ol>
<li>Elige una categoría: longitud, peso o temperatura. Las listas de unidades se actualizan para coincidir.</li>
<li>Escribe tu valor y elige las unidades de origen y de destino.</li>
<li>Lee el resultado convertido, mostrado con la ecuación completa para que veas exactamente qué se calculó.</li>
<li>Pulsa el botón de intercambio (⇅) para invertir la conversión al instante: perfecto para comprobar tu respuesta o calcular en ambas direcciones.</li>
</ol>"""),
("Un ejemplo resuelto para cada categoría",
"""<div class="example"><p><strong>Longitud:</strong> mides 5 pies y 10 pulgadas y un formulario pide centímetros. Convierte 70 pulgadas (5 × 12 + 10): <strong>177,8 cm</strong>.</p>
<p><strong>Peso:</strong> tu maleta marca 154 lb en una báscula estadounidense y el límite de la aerolínea está en kilos. 154 lb = <strong>69,9 kg</strong>: mejor revisar ese límite dos veces.</p>
<p><strong>Temperatura:</strong> una receta dice hornear a 350 °F y tu horno está en Celsius. 350 °F = <strong>176,7 °C</strong>: redondea a 175 °C. Y la temperatura corporal normal, 98,6 °F, es el 37 °C que ya conocías.</p>
<p>Las fórmulas de temperatura son: °F = °C × 9/5 + 32; °C = (°F − 32) × 5/9; y K = °C + 273,15.</p></div>"""),
("Referencias que vale la pena memorizar",
"""<ul>
<li><strong>1 pulgada = 2,54 cm exactos</strong>: el ancla de todo el sistema de longitud. Un pie son 30,48 cm y una milla son 1,609 km.</li>
<li><strong>1 kg ≈ 2,205 lb.</strong> Para estimar rápido: duplica los kilos y suma una décima: 70 kg → 140 + 14 = 154 lb, casi exacto.</li>
<li><strong>El agua hierve a 100 °C / 212 °F y se congela a 0 °C / 32 °F.</strong> La temperatura ambiente ronda los 20–22 °C (68–72 °F).</li>
<li><strong>1 stone = 14 lb = 6,35 kg</strong>: todavía la unidad cotidiana del peso corporal en el Reino Unido.</li>
<li><strong>−40 ° es donde Celsius y Fahrenheit se encuentran</strong>: la única temperatura idéntica en ambas escalas, y un dato que gana concursos de trivia.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Convertir la temperatura como si fuera una proporción.</strong> 20 °C no son «el doble» de 10 °C en términos Fahrenheit, porque las escalas no comparten el cero. Usa las fórmulas — o esta herramienta —, nunca un multiplicador.</li>
<li><strong>Confundir onzas líquidas con onzas de peso.</strong> Una mide volumen y la otra masa; solo coinciden aproximadamente para el agua. Este conversor maneja peso; para volúmenes de cocina, verifica si tu receta habla de tazas o de gramos.</li>
<li><strong>Redondear a mitad del cálculo.</strong> Convertir un número ya convertido acumula errores de redondeo. Empieza siempre de nuevo desde el valor original.</li>
<li><strong>Olvidar qué tonelada quieres decir.</strong> Una tonelada métrica son 1.000 kg; una tonelada estadounidense son 2.000 lb (907 kg); una tonelada larga británica son 2.240 lb. En envíos e industria, esa diferencia del 10 % importa.</li>
</ul>"""),
],
"faqs": [
("¿Cómo se convierte de Celsius a Fahrenheit?", "Multiplica los Celsius por 9/5 y suma 32: °F = °C × 9/5 + 32. Así, 20 °C son 68 °F. Para el camino inverso: °C = (°F − 32) × 5/9."),
("¿Por qué no puedo convertir la temperatura con una simple multiplicación?", "Porque las escalas no comparten el cero: el 0 °C son 32 °F, no 0 °F. Hace falta una fórmula con desplazamiento (sumar o restar 32), no solo un factor. Por eso las conversiones de temperatura a mano fallan tanto."),
("¿Cuánto es exactamente una pulgada en centímetros?", "Exactamente 2,54 cm, por definición internacional desde 1959. De ahí salen todas las demás: un pie son 30,48 cm y una yarda son 91,44 cm."),
("¿Qué es un stone y cuánto pesa?", "El stone es una unidad británica de peso corporal: 1 stone = 14 libras = 6,35 kg. Por eso en el Reino Unido alguien dice pesar «12 stone» en vez de 76 kg. La herramienta lo conserva con su nombre original porque no tiene equivalente en español."),
("¿Una tonelada métrica es lo mismo que una tonelada estadounidense?", "No. La tonelada métrica son 1.000 kg, mientras que la tonelada corta estadounidense son 2.000 libras (unos 907 kg). En esta herramienta, «toneladas métricas» son siempre de 1.000 kg."),
("¿Puedo convertir volúmenes de cocina, como tazas a gramos?", "No con esta herramienta: aquí solo se convierten longitud, peso y temperatura. Las tazas a gramos dependen de la densidad del ingrediente (una taza de harina no pesa lo mismo que una de azúcar), así que necesitan una tabla por ingrediente."),
],
"related": [("conversor-de-colores", "Conversor de colores"), ("calculadora-de-porcentajes", "Calculadora de porcentajes"), ("calculadora-imc", "Calculadora de IMC"), ("calculadora-de-edad", "Calculadora de edad")],
}

ES_TOOLS["kg-a-libras"] = {
"en_slug": "kg-to-lbs",
"name": "Conversor de kg a libras", "h1": "Conversor de kg a libras",
"title": "Conversor de kg a libras online gratis | ToolNova",
"desc": "Convierte kilogramos a libras al instante, con stones para el Reino Unido y el camino inverso de libras a kilos. 1 kg = 2,20462 lb. Gratis, en tu navegador y sin registro.",
"lead": "Tu báscula marca kilos pero el formulario pide libras? Escribe cualquier peso y obtén las libras al instante — con stones para el Reino Unido — y también el camino inverso, de libras a kilos. Gratis, instantáneo y 100 % local en tu navegador, sin registro.",
"sections": [
("Cómo funciona la conversión de kg a libras",
"""<p>Los kilogramos y las libras miden lo mismo —la masa— en dos sistemas distintos. El kilogramo es la unidad métrica que usa casi todo el mundo; la libra es la unidad imperial que todavía usa Estados Unidos (y, para el peso corporal, el Reino Unido junto con el stone). Las dos están unidas por una definición exacta: desde 1959, <strong>1 libra es exactamente 0,45359237 kilogramos</strong>. Al darle la vuelta sale el factor que usan todas las calculadoras:</p>
<ol>
<li><strong>De kg a libras: multiplica por 2,20462.</strong> Libras = kilogramos × 2,20462. Así, 70 kg × 2,20462 = 154,32 lb.</li>
<li><strong>De libras a kg: divide entre 2,20462</strong> (o multiplica por 0,45359237). Así, 150 lb ÷ 2,20462 = 68,04 kg.</li>
<li><strong>De libras a stones: divide entre 14.</strong> Un stone son exactamente 14 libras, así que 154,32 lb ÷ 14 = 11,02 stones.</li>
</ol>"""),
("Cómo usar el conversor",
"""<ol>
<li>Escribe tu peso en kilogramos en el cuadro superior, o toca uno de los botones rápidos (50, 60, 70, 80, 90 o 100 kg).</li>
<li>Lee el resultado al instante: libras, stones y la fórmula exacta que se usó.</li>
<li>Para el camino inverso, escribe las libras en la sección «Inverso» y obtendrás los kilos (y los stones) sin tocar nada más.</li>
<li>Copia el resultado con el botón «Copiar resultado» para pegarlo en tu formulario, tu registro de gimnasio o tu app de salud.</li>
</ol>"""),
("Un ejemplo resuelto",
"""<div class="example"><p>Una viajera se sube a la báscula de un hotel en Londres y lee <strong>70 kg</strong>, pero el formulario de equipaje de su aerolínea estadounidense y su app de fitness piden libras. Multiplica: 70 × 2,20462 = <strong>154,32 lb</strong> —escribe 70 en el conversor y lo confirma al instante, con <strong>11,02 stones</strong> al lado para el formulario de un médico británico.</p>
<p>La comprobación inversa funciona igual. Su programa de gimnasio, escrito en Estados Unidos, dice que levante <strong>150 lb</strong> en peso muerto; divide por el mismo factor, 150 ÷ 2,20462 = <strong>68,04 kg</strong>, así que carga 68 kg en la barra. Y los números también dicen algo de salud: con 70 kg y 1,75 m de estatura, su IMC es 70 ÷ 1,75² = <strong>22,9</strong>, dentro del rango saludable de 18,5–24,9.</p>
<p>Pesos habituales, para orientarte de un vistazo: 50 kg = 110,23 lb; 60 kg = 132,28 lb; 70 kg = 154,32 lb; 80 kg = 176,37 lb; 90 kg = 198,42 lb; 100 kg = 220,46 lb.</p></div>"""),
("Consejos para convertir pesos",
"""<ul>
<li><strong>Usa el 2,20462 completo para todo lo que importe.</strong> Los límites de equipaje, los registros de gimnasio y los formularios médicos merecen el factor exacto: el atajo de 2,2 se queda casi medio kilo corto a los 100 kg.</li>
<li><strong>Redondea a un decimal para el peso corporal y a dos para el equipaje.</strong> Nadie pesa 154,3234 lb; «154,3 lb» es precisión honesta. Para un límite de 23 kg, dos decimales te mantienen con seguridad por debajo.</li>
<li><strong>Recuerda el stone para el peso corporal en el Reino Unido.</strong> Un médico, un gimnasio o una tabla de tallas británica puede pedirte stones: divide las libras entre 14. 70 kg son 11 stones, no 154 de nada.</li>
<li><strong>Comprueba qué unidad pide el formulario antes de escribir.</strong> Meter 70 en un campo de libras cuando espera kilos (o al revés) es un error de 2,2 veces: el fallo más común con los formularios de peso.</li>
<li><strong>Combínalo con el IMC.</strong> El peso solo dice poco sobre la salud: los mismos 70 kg son una historia distinta con 1,60 m que con 1,90 m. Nuestra <a href="../calculadora-imc/">calculadora de IMC</a> toma el mismo número y te da la categoría.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Usar 2,2 cuando la precisión importa.</strong> Vale para una estimación rápida, pero 100 kg × 2,2 dan 220 lb frente a las 220,46 lb reales: suficiente para pasarte del límite de equipaje de una aerolínea.</li>
<li><strong>Dividir cuando toca multiplicar.</strong> De kg a libras se multiplica por 2,20462; de libras a kg se divide. Si los intercambias, 70 kg se convierten en 31,75 lb: más ligero que un niño pequeño.</li>
<li><strong>Confundir stones con libras.</strong> 11 stones son 154 lb, no 11 lb. Comprueba siempre si una cifra británica está en stones (st) o en libras (lb) antes de convertir.</li>
<li><strong>Confiar en un número ya redondeado.</strong> Convertir 70 kg → 154 lb → de vuelta a kilos con el 154 redondeado da 69,85 kg, no 70. Redondea solo al final, nunca en medio del cálculo.</li>
</ul>"""),
],
"faqs": [
("¿Cuántas libras son 1 kg?", "1 kilogramo son 2,20462 libras. Para el día a día, 2,2 basta: 70 kg son unas 154 lb. Pero para límites de equipaje y registros precisos, usa el 2,20462 completo: 70 kg son exactamente 154,32 lb."),
("¿Cómo se convierte de kg a libras?", "Multiplica los kilogramos por 2,20462. Por ejemplo, 70 kg × 2,20462 = 154,32 lb. El conversor de arriba lo hace al instante con cualquier peso que escribas, y además te muestra el resultado en stones."),
("¿Cuántos kilos son 150 libras?", "150 lb son 68,04 kg. Para pasar de libras a kilogramos, divide entre 2,20462: 150 ÷ 2,20462 = 68,04. La sección inversa del conversor lo hace con cualquier valor en libras."),
("¿Cuánto son 70 kg en stones y libras?", "70 kg son 154,32 lb, que son 11,02 stones: poco más de 11 stones. Un stone son exactamente 14 libras, así que divide las libras entre 14: 154,32 ÷ 14 = 11,02 st."),
("¿Multiplicar por 2,2 es suficientemente preciso?", "Para estimaciones del día a día, sí: el error es de un 0,2 %. Pero se acumula: 100 kg × 2,2 dan 220 lb, mientras que el valor real es 220,46 lb, casi medio kilo de diferencia. Para el equipaje de avión, los registros de gimnasio y los formularios médicos, usa 2,20462."),
("¿Por qué Estados Unidos y Reino Unido usan unidades distintas?", "Estados Unidos sigue usando la libra imperial para el peso corporal, la comida y el equipaje, mientras que la mayor parte del mundo —incluido el Reino Unido para uso oficial y médico— usa kilogramos. El Reino Unido añade una tercera unidad para el peso corporal: el stone (14 lb). Por eso la misma persona puede ser 70 kg, 154 lb u 11 stones según quién pregunte."),
("¿Mis datos de peso se suben o se guardan en algún sitio?", "No. La conversión ocurre por completo en tu navegador y nada de lo que escribes sale de tu dispositivo. Puedes convertir tu propio peso corporal aquí sin que nada se envíe ni se guarde en ningún sitio."),
],
"related": [("conversor-de-unidades", "Conversor de unidades"), ("calculadora-imc", "Calculadora de IMC"), ("calculadora-de-porcentajes", "Calculadora de porcentajes"), ("calculadora-de-edad", "Calculadora de edad")],
}

ES_TOOLS["tazas-a-ml"] = {
"en_slug": "cups-to-ml",
"name": "Conversor de tazas a ml", "h1": "Conversor de tazas a ml",
"title": "Conversor de tazas a ml online gratis | ToolNova",
"desc": "Convierte tazas estadounidenses a mililitros al instante, con cucharadas y cucharaditas, y mililitros de vuelta a tazas. 1 taza = 236,59 ml. Gratis, en tu navegador y sin registro.",
"lead": "Tu receta dice tazas pero tu jarra medidora está marcada en mililitros? Escribe cualquier cantidad y obtén los mililitros al instante — con cucharadas y cucharaditas — y también el camino inverso, de ml a tazas. Gratis, instantáneo y 100 % local en tu navegador, sin registro.",
"sections": [
("Cómo funciona la conversión de tazas a ml",
"""<p>Las tazas y los mililitros miden lo mismo —el volumen— en dos sistemas distintos: la taza es una unidad tradicional estadounidense y el mililitro es la unidad métrica que usa casi todo el mundo. Las dos están unidas por una definición exacta: <strong>1 taza estadounidense son exactamente 236,5882365 mililitros</strong>. De ahí sale el factor que usan todas las calculadoras:</p>
<ol>
<li><strong>De tazas a ml: multiplica por 236,588.</strong> Mililitros = tazas × 236,588. Así, 2 tazas × 236,588 = 473,18 ml.</li>
<li><strong>De ml a tazas: divide entre 236,588.</strong> Así, 250 ml ÷ 236,588 = 1,06 tazas.</li>
<li><strong>De tazas a cucharadas: multiplica por 16.</strong> Una taza tiene 16 cucharadas, y cada cucharada son 3 cucharaditas — así que 1 taza = 48 cucharaditas.</li>
</ol>
<p>Una advertencia antes de fiarte de cualquier número: no todas las «tazas» miden lo mismo. La <strong>taza estadounidense (236,59 ml)</strong> es la que usan las recetas de Estados Unidos. La <strong>taza métrica (250 ml)</strong> se usa en Australia y en algunos otros países. Y la <strong>taza legal estadounidense (240 ml)</strong> aparece en las etiquetas de nutrición de ese país. La diferencia entre una taza estadounidense y una métrica es de unos 13 ml por taza: poco para una taza de leche, pero más de 50 ml en la masa de un bizcocho de 4 tazas, suficiente para cambiar el resultado.</p>"""),
("Cómo usar el conversor",
"""<ol>
<li>Escribe la cantidad en tazas estadounidenses en el cuadro superior, o toca uno de los botones rápidos (¼, ½, ¾, 1, 2 o 4 tazas).</li>
<li>Lee el resultado al instante: mililitros, cucharadas y la fórmula exacta que se usó.</li>
<li>Para el camino inverso, escribe los mililitros en la sección «Inverso» y obtendrás las tazas (y las cucharadas) sin tocar nada más.</li>
<li>Copia el resultado con el botón «Copiar resultado» para pegarlo en tu receta, tu lista de la compra o tus notas de cocina.</li>
</ol>"""),
("Un ejemplo resuelto",
"""<div class="example"><p>Una repostera encuentra una receta americana de tortitas que pide <strong>2 tazas de leche</strong>, pero su jarra está marcada en mililitros. Multiplica: 2 × 236,588 = <strong>473,18 ml</strong> — escribe 2 en el conversor y lo confirma al instante, con <strong>32 cucharadas</strong> al lado.</p>
<p>La comprobación inversa funciona igual. Una receta europea pide <strong>250 ml de nata</strong> y su única medida es una taza estadounidense: divide, 250 ÷ 236,588 = <strong>1,06 tazas</strong>, así que vierte poco más de una taza. Y un litro entero son 1000 ÷ 236,588 = <strong>4,23 tazas</strong>.</p>
<p>Medidas habituales, para orientarte de un vistazo: ¼ de taza = 59,15 ml; ⅓ de taza = 78,86 ml; ½ taza = 118,29 ml; ⅔ de taza = 157,73 ml; ¾ de taza = 177,44 ml; 1 taza = 236,59 ml; 2 tazas = 473,18 ml; 3 tazas = 709,76 ml; 4 tazas = 946,35 ml.</p></div>"""),
("Consejos para convertir tazas a ml",
"""<ul>
<li><strong>Comprueba primero qué taza quiere decir la receta.</strong> Una receta de Estados Unidos quiere decir 236,59 ml; una australiana suele querer decir 250 ml. Si la receta también indica gramos, fíate de los gramos: el peso nunca depende de la taza que usó el autor.</li>
<li><strong>Usa el 236,588 completo para repostería y redondea para cocinar.</strong> La repostería es química: un error de 13 ml por taza importa. Para una sopa o un adobo, «unos 475 ml» para 2 tazas está bien.</li>
<li><strong>Recuerda que 1 taza son 16 cucharadas.</strong> ¿No tienes medidor de tazas a mano? 16 cucharadas rasas hacen una taza, y 3 cucharaditas hacen una cucharada. El conversor muestra el número de cucharadas justo por eso.</li>
<li><strong>No conviertas igual las tazas de sólidos y de líquidos.</strong> Una taza de harina y una taza de agua tienen el mismo volumen (236,59 ml) pero pesos muy distintos: unos 120 g de harina frente a 236 g de agua. El volumen se convierte; el peso no se deduce de él.</li>
<li><strong>Combínalo con el conversor de unidades.</strong> Para gramos, onzas, litros y todo lo demás, nuestro <a href="../conversor-de-unidades/">conversor de unidades</a> cubre el resto de la cocina.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Usar 250 ml para una receta estadounidense.</strong> La taza métrica es 13 ml más grande, así que una receta de 4 tazas convertida a 250 ml por taza añade 54 ml de más: suficiente para que la masa de un bizcocho quede demasiado líquida.</li>
<li><strong>Confundir la taza legal estadounidense (240 ml).</strong> Las etiquetas de nutrición usan una taza de 240 ml, que no es ni la taza de las recetas (236,59 ml) ni la taza métrica (250 ml). Para recetas, usa 236,588.</li>
<li><strong>Convertir peso a partir del volumen.</strong> «2 tazas = 500 g» solo es verdad para el agua (y casi para la leche). Para harina, azúcar o mantequilla, busca el peso propio de ese ingrediente por taza: el conversor mide volumen, no masa.</li>
<li><strong>Redondear en medio del cálculo.</strong> Convertir 2 tazas → 473 ml → de vuelta a tazas con el 473 redondeado da 2,00 tazas, que está bien; pero redondear ⅓ de taza a 79 ml y luego triplicar la receta acumula el error. Redondea solo al final.</li>
</ul>"""),
],
"faqs": [
("¿Cuántos ml tiene 1 taza?", "1 taza estadounidense son 236,59 ml. Es la taza que usan las recetas americanas. Una taza métrica, que se usa en Australia y en algunos otros países, son 250 ml: comprueba siempre qué taza quiere decir tu receta antes de convertir."),
("¿Cómo se convierte de tazas a ml?", "Multiplica las tazas por 236,59. Por ejemplo, 2 tazas × 236,59 = 473,18 ml. El conversor de arriba lo hace al instante con cualquier cantidad que escribas, y además te muestra el resultado en cucharadas y cucharaditas."),
("¿Cuántas tazas son 250 ml?", "250 ml son 1,06 tazas estadounidenses, poco más de una taza. Para pasar de mililitros a tazas, divide entre 236,59: 250 ÷ 236,59 = 1,06. La sección inversa del conversor lo hace con cualquier valor en mililitros."),
("¿Cuántos ml son 3/4 de taza?", "3/4 de taza son 177,44 ml. Multiplica 0,75 × 236,59 = 177,44. Otras fracciones habituales: 1/4 de taza = 59,15 ml; 1/3 de taza = 78,86 ml; 1/2 taza = 118,29 ml; 2/3 de taza = 157,73 ml."),
("¿La taza estadounidense es igual que la taza métrica?", "No. Una taza estadounidense son 236,59 ml, mientras que una taza métrica son exactamente 250 ml: una diferencia de unos 13 ml por taza, que se nota en repostería. Una taza legal estadounidense, la de las etiquetas de nutrición, son 240 ml. Las recetas de Estados Unidos casi siempre quieren decir la taza de 236,59 ml; las de Australia suelen querer decir la taza métrica de 250 ml."),
("¿Cuántas cucharadas hay en una taza?", "Hay 16 cucharadas en 1 taza estadounidense, y 3 cucharaditas en 1 cucharada: así que 1 taza son 48 cucharaditas. Una cucharada son 14,79 ml y una cucharadita son 4,93 ml."),
("¿Mis datos se suben o se guardan en algún sitio?", "No. La conversión ocurre por completo en tu navegador y nada de lo que escribes sale de tu dispositivo."),
],
"related": [("conversor-de-unidades", "Conversor de unidades"), ("kg-a-libras", "Conversor de kg a libras"), ("calculadora-de-porcentajes", "Calculadora de porcentajes"), ("calculadora-imc", "Calculadora de IMC")],
}

UI_MAP["unit-converter"] = [
    ('<label for="cat">Category</label>', '<label for="cat">Categoría</label>'),
    ('<option value="length">Length</option>', '<option value="length">Longitud</option>'),
    ('<option value="weight">Weight</option>', '<option value="weight">Peso</option>'),
    ('<option value="temperature">Temperature</option>', '<option value="temperature">Temperatura</option>'),
    ('<label for="val">Value</label>', '<label for="val">Valor</label>'),
    ('<label for="from">From</label>', '<label for="from">De</label>'),
    ('<label for="to">To</label>', '<label for="to">A</label>'),
    ("⇅ Swap Units", "⇅ Intercambiar unidades"),
    ("Millimeters (mm)", "Milímetros (mm)"),
    ("Centimeters (cm)", "Centímetros (cm)"),
    ("Kilometers (km)", "Kilómetros (km)"),
    ("Meters (m)", "Metros (m)"),
    ("Inches (in)", "Pulgadas (in)"),
    ("Feet (ft)", "Pies (ft)"),
    ("Yards (yd)", "Yardas (yd)"),
    ("Miles (mi)", "Millas (mi)"),
    ("Kilograms (kg)", "Kilogramos (kg)"),
    ("Grams (g)", "Gramos (g)"),
    ("Ounces (oz)", "Onzas (oz)"),
    ("Pounds (lb)", "Libras (lb)"),
    ("Metric tons (t)", "Toneladas métricas (t)"),
    ("Enter a number to convert.", "Escribe un número para convertir."),
    ("toLocaleString('en-US'", "toLocaleString('es-ES'"),
]

UI_MAP["kg-to-lbs"] = [
    ("Enter a weight in kilograms — try 70.", "Escribe un peso en kilogramos; prueba con 70."),
    ("Enter a weight in pounds — try 150.", "Escribe un peso en libras; prueba con 150."),
    ("Copy not supported in this browser — select the value manually.", "La copia no es compatible con este navegador: selecciona el valor manualmente."),
    ("Weight in kilograms (kg)", "Peso en kilogramos (kg)"),
    ("Reverse: Lbs → Kg", "Inverso: Libras → Kg"),
    ("📋 Copy Result", "📋 Copiar resultado"),
    ("Formula used", "Fórmula usada"),
    ("Result copied ✔", "Resultado copiado ✔"),
    ("e.g. 70", "ej. 70"),
    ("e.g. 150", "ej. 150"),
    ("Pounds", "Libras"),
    ("fmt(lbs) + ' lbs'", "fmt(lbs) + ' lb'"),
    ("lbs + ' lbs = '", "lbs + ' lb = '"),
    (">154.32 lbs<", ">154.32 lb<"),
]

UI_MAP["cups-to-ml"] = [
    ("Enter an amount in cups — try 2.", "Escribe una cantidad en tazas; prueba con 2."),
    ("Enter an amount in milliliters — try 250.", "Escribe una cantidad en mililitros; prueba con 250."),
    ("Copy not supported in this browser — select the value manually.", "La copia no es compatible con este navegador: selecciona el valor manualmente."),
    ("Amount in US cups", "Cantidad en tazas estadounidenses"),
    ("Reverse: Ml → Cups", "Inverso: Ml → Tazas"),
    ("📋 Copy Result", "📋 Copiar resultado"),
    ("Result copied ✔", "Resultado copiado ✔"),
    ("<span>Milliliters</span>", "<span>Mililitros</span>"),
    ("<span>Tablespoons</span>", "<span>Cucharadas</span>"),
    ("<span>Formula used</span>", "<span>Fórmula usada</span>"),
    (">¼ cup<", ">¼ taza<"),
    (">½ cup<", ">½ taza<"),
    (">¾ cup<", ">¾ taza<"),
    (">1 cup<", ">1 taza<"),
    (">2 cups<", ">2 tazas<"),
    (">4 cups<", ">4 tazas<"),
    ("e.g. 2", "p. ej. 2"),
    ("e.g. 250", "p. ej. 250"),
    # Script strings: ' tbsp' occurs twice (forward + reverse outputs).
    ("+ ' tbsp'", "+ ' cda'"),
    (" tbsp)", " cda)"),
    # Static (no-JS) initial value inside the toolbox.
    ("32 tbsp", "32 cda"),
    ("' cups ('", "' tazas ('"),
    ("+ ' cups = ' +", "+ ' tazas = ' +"),
]


# Batch B — Spanish content + UI mappings (see gen_es_pages.py for format).
# Slugs: base64-encoder-decoder, base64-to-image, image-to-base64,
# json-formatter, lorem-ipsum-generator, color-converter.

ES_TOOLS["codificador-decodificador-base64"] = {
"en_slug": "base64-encoder-decoder",
"name": "Codificador y decodificador Base64", "h1": "Codificador y decodificador Base64",
"title": "Codificador y decodificador Base64 online gratis | ToolNova",
"desc": "Codifica texto a Base64 y decodifica Base64 a texto al instante, en tu navegador y sin subir nada a ningún servidor. Gratis y sin registro.",
"lead": "Escribe cualquier texto y conviértelo a Base64, o pega una cadena Base64 y recupere el texto original, todo en un clic y sin salir de tu navegador. Es la herramienta que necesitas cuando una API te devuelve datos codificados, cuando tienes que incrustar texto en una URL o un JSON, o cuando quieres comprobar qué esconde realmente esa cadena larga que parece indescifrable.",
"sections": [
("Qué es Base64 y para qué sirve",
"""<p>Base64 es un sistema de codificación, no un cifrado: toma cualquier texto o dato binario y lo representa usando solo 64 caracteres seguros (las letras A–Z y a–z, los dígitos 0–9, y los signos + y /), con el signo = como relleno al final cuando hace falta. El resultado es texto plano que puede viajar sin romperse por sitios donde los caracteres especiales dan problemas: URLs, cabeceras HTTP, archivos JSON, correos electrónicos y tokens de autenticación.</p>
<p>Lo verás en todas partes aunque no te des cuenta. Los archivos adjuntos de correo viajan en Base64. Las imágenes incrustadas en una página web empiezan por <em>data:image/png;base64,</em>. Los tokens JWT que usan tantas APIs son tres bloques Base64 separados por puntos. Y muchos sistemas lo usan para guardar contraseñas o datos binarios dentro de campos de texto. Saber codificar y decodificar a mano es, para quien trabaja con APIs o con web, tan básico como saber qué es una URL.</p>"""),
("Cómo usar el codificador y decodificador",
"""<ol>
<li>Escribe o pega tu texto en el cuadro de entrada. Si vas a decodificar, pega la cadena Base64 tal cual, con sus = del final si los tiene.</li>
<li>Haz clic en "Codificar a Base64" para convertir texto en Base64, o en "Decodificar desde Base64" para el camino inverso.</li>
<li>Copia el resultado con "Copiar salida". Si quieres seguir trabajando con él, "Usar la salida como entrada" lo mueve al cuadro superior para codificarlo o decodificarlo de nuevo.</li>
<li>"Limpiar" borra ambos cuadros. Todo ocurre en tu navegador: nada de lo que escribas sale de tu dispositivo.</li>
</ol>"""),
("Ejemplo práctico",
"""<div class="example"><p>Escribe <strong>Hola, mundo!</strong> y pulsa codificar. El resultado es:</p>
<p><strong>SG9sYSwgbXVuZG8h</strong></p>
<p>Ahora pega esa misma cadena y pulsa decodificar: vuelves a <strong>Hola, mundo!</strong>. Fíjate en dos detalles. Primero, la salida es más larga que la entrada: 12 caracteres de texto se convierten en 16 de Base64, porque la codificación agrupa los datos de 3 en 3 bytes y los representa con 4 caracteres. Segundo, las tildes y las ñ funcionan sin problema: esta herramienta codifica en UTF-8, así que <em>café</em> o <em>mañana</em> se codifican y decodifican sin caracteres extraños, algo que las herramientas antiguas, que solo entendían ASCII, hacían mal.</p></div>"""),
("Consejos prácticos",
"""<ul>
<li><strong>Decodifica antes de confiar.</strong> Si un enlace, un token o un archivo te llega con una cadena Base64 sospechosa, decodifícala aquí primero: muchas veces esconde una URL o un texto perfectamente legible.</li>
<li><strong>Conserva los = del final al copiar.</strong> Son relleno, no decoración: sin ellos, algunas herramientas rechazan la cadena o decodifican mal el último carácter.</li>
<li><strong>Los saltos de línea no importan.</strong> Al decodificar, la herramienta ignora espacios y saltos de línea, así que puedes pegar una cadena partida en varias líneas tal cual te llegó por correo o por chat.</li>
<li><strong>Para imágenes, usa la herramienta específica.</strong> Esta página trabaja con texto; para convertir una imagen a Base64 (o al revés) tienes el conversor de imagen a Base64 y el de Base64 a imagen, que detectan el formato automáticamente.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Creer que Base64 protege algo.</strong> Es codificación, no cifrado: cualquiera puede decodificarlo en un segundo. Nunca lo uses para "ocultar" contraseñas, claves de API o datos personales.</li>
<li><strong>Pegar solo una parte de la cadena.</strong> Es la causa más frecuente del error de decodificación. Las cadenas largas se cortan al copiar desde un chat o un PDF: comprueba que empieza y termina donde debe.</li>
<li><strong>Confundir Base64 con Base64URL.</strong> Algunas APIs (los JWT, por ejemplo) usan una variante que sustituye + por - y / por _. Si una cadena así falla, prueba a devolver esos dos caracteres a su forma clásica antes de decodificar.</li>
<li><strong>Decodificar dos veces sin querer.</strong> Un texto ya decodificado puede parecer otra cadena codificada. Si el resultado sale con símbolos raros, probablemente ya estaba en texto plano.</li>
</ul>"""),
],
"faqs": [
("¿Base64 es lo mismo que cifrar?", "No. Cifrar requiere una clave y está pensado para que nadie sin ella pueda leer el contenido. Base64 solo cambia la representación de los datos para que viajen por canales de texto: cualquiera con un decodificador (como esta página) recupera el original al instante. Nunca lo uses como medida de seguridad."),
("¿Por qué la salida Base64 es más larga que el texto original?", "Porque cada grupo de 3 bytes (24 bits) se representa con 4 caracteres Base64 (6 bits cada uno). Eso hace que la salida sea aproximadamente un 33 % más larga que la entrada, más algún = de relleno al final si la longitud no es múltiplo de 3."),
("¿Qué significan los = del final?", "Son relleno (padding). Cuando la cantidad de datos no es múltiplo de 3 bytes, se añaden uno o dos = para completar el último grupo de 4 caracteres. Al decodificar se ignoran, pero conviene conservarlos al copiar para que otras herramientas acepten la cadena."),
("¿Puedo decodificar un token JWT aquí?", "En parte: un JWT son tres bloques Base64URL separados por puntos (cabecera, datos y firma). Puedes copiar el segundo bloque y decodificarlo aquí para ver los datos, aunque antes tendrás que sustituir - por + y _ por / si la herramienta te da error, porque los JWT usan la variante URL."),
("¿Es seguro pegar aquí textos con datos sensibles?", "La herramienta trabaja solo en tu navegador y no envía nada a ningún servidor, pero Base64 no oculta nada: si pegas una clave o una contraseña, cualquiera que vea la salida la leerá en claro. Por principio, no pegues secretos en ninguna herramienta online, ni siquiera en una local."),
("¿Por qué me dice que la entrada no es Base64 válido?", "Casi siempre por una de estas tres causas: la cadena está recortada al copiar, contiene caracteres fuera del alfabeto Base64 (por ejemplo, comillas pegadas desde un JSON o guiones de la variante URL), o le falta el relleno =. Revisa el principio y el final de la cadena y vuelve a copiarla completa."),
],
"related": [("base64-a-imagen", "Base64 a imagen"), ("imagen-a-base64", "Imagen a Base64"), ("formateador-json", "Formateador JSON"), ("codificador-decodificador-url", "Codificador y decodificador de URL"), ("conversor-de-colores", "Conversor de colores")],
}

UI_MAP["base64-encoder-decoder"] = [
    ("Type text to encode, or paste Base64 to decode…", "Escribe texto para codificar, o pega Base64 para decodificar…"),
    ("Your result will appear here…", "Tu resultado aparecerá aquí…"),
    ("⇅ Use Output as Input", "⇅ Usar la salida como entrada"),
    ("📋 Copy Output", "📋 Copiar salida"),
    ("➡️ Encode to Base64", "➡️ Codificar a Base64"),
    ("⬅️ Decode from Base64", "⬅️ Decodificar desde Base64"),
    ("Please enter some text first.", "Escribe primero algún texto."),
    ("Please paste some Base64 first.", "Pega primero algún texto en Base64."),
    ("Could not decode: the input is not valid Base64 text.", "No se pudo decodificar: la entrada no es texto Base64 válido."),
    ("Nothing to copy yet.", "No hay nada que copiar todavía."),
    ("Output copied ✔", "Salida copiada ✔"),
    ("Encoded ✔", "Codificado ✔"),
    ("Decoded ✔", "Decodificado ✔"),
    ("Clear", "Limpiar"),
    ("Input", "Entrada"),
    ("Output", "Salida"),
]

ES_TOOLS["base64-a-imagen"] = {
"en_slug": "base64-to-image",
"name": "Base64 a imagen", "h1": "Base64 a imagen",
"title": "Convertir Base64 a imagen online gratis | ToolNova",
"desc": "Pega una cadena Base64 o una data URI y recupera la imagen original en PNG, JPG, GIF, WebP o SVG. Gratis, sin registro y sin subir nada.",
"lead": "Pega una cadena Base64 o una data URI completa y recupera la imagen original al instante: verás su formato, su tamaño y sus dimensiones, y podrás descargarla tal cual o convertida a PNG. Es la herramienta que necesitas cuando una API, un JSON o un correo te entrega una imagen como un muro de letras y números en lugar de un archivo.",
"sections": [
("De dónde salen las imágenes en Base64",
"""<p>Cuando un sistema no puede enviar un archivo binario, convierte la imagen a texto Base64 y la envía como texto. Por eso las imágenes en Base64 aparecen en respuestas de APIs, dentro de archivos JSON, en el código fuente de páginas web (como <em>data:image/png;base64,…</em>), en correos y en bases de datos. El problema es que ese texto no se puede abrir como foto: hay que decodificarlo de vuelta a bytes y reconocer qué formato de imagen es. Eso es exactamente lo que hace esta herramienta, en tu navegador y sin subir la cadena a ningún servidor.</p>
<p>¿Quién la usa? Desarrolladores que reciben imágenes desde una API y quieren comprobar qué contienen. Diseñadores a los que un cliente envía una imagen pegada en un documento en vez de un archivo. Estudiantes y personal de soporte que rescatan imágenes incrustadas en HTML o en correos. Y cualquiera que se haya encontrado un <em>data:image/…</em> larguísimo y se pregunte qué hay dentro.</p>"""),
("Cómo convertir Base64 a imagen",
"""<ol>
<li>Pega la cadena Base64 en el cuadro. Vale tanto la cadena sola como la data URI completa (la que empieza por <em>data:image/png;base64,</em>).</li>
<li>Haz clic en "Convertir a imagen". La herramienta detecta el formato real leyendo la firma de los primeros bytes, no la extensión que diga la cadena.</li>
<li>Revisa la vista previa y los datos: formato, tamaño del archivo, dimensiones en píxeles y número de caracteres Base64.</li>
<li>Descarga con "Descargar imagen original" para quedarte el archivo tal cual, o con "Descargar como PNG" para convertirla a PNG (por ejemplo, un JPG o un WebP pasado a PNG).</li>
</ol>"""),
("Ejemplo práctico",
"""<div class="example"><p>Supón que una API te devuelve un JSON con un campo <em>avatar</em> que empieza así:</p>
<p><strong>data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAA…</strong></p>
<p>Copias todo ese valor y lo pegas aquí. La herramienta reconoce la firma PNG en los primeros bytes, muestra la imagen, y te dice su tamaño y sus dimensiones. Un clic en "Descargar imagen original" y ya tienes el archivo <em>toolnova-image.png</em> listo para usar, sin tener que escribir ni una línea de código para decodificarlo. Si no tienes ninguna cadena a mano, pulsa "Probar un ejemplo" y verás el proceso completo con una imagen de muestra.</p></div>"""),
("Consejos prácticos",
"""<ul>
<li><strong>Pega la cadena completa, incluido el relleno =.</strong> Una cadena recortada al final es la causa más común de error: los chats y los PDF cortan las líneas largas sin avisar.</li>
<li><strong>Si viene de un JSON, quita las comillas.</strong> Las comillas que rodean el valor en el JSON no forman parte del Base64 y hacen que la validación falle.</li>
<li><strong>Confía en el formato detectado, no en el que dice la cadena.</strong> Una data URI puede decir <em>image/png</em> y contener en realidad un JPEG; la herramienta lee la firma real de los bytes y te dice la verdad.</li>
<li><strong>Convierte a PNG solo cuando lo necesites.</strong> El PNG no pierde calidad, pero pesa más que un JPG o un WebP. Si solo quieres guardar la imagen, la descarga original conserva el formato y el tamaño de origen.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Pegar una data URI sin ;base64.</strong> Algunas data URI llevan el contenido en texto plano o codificado para URL, no en Base64. La herramienta te avisará: en ese caso necesitas la versión con <em>;base64</em> o la cadena Base64 sola.</li>
<li><strong>Intentar convertir texto o un token.</strong> Si la cadena decodifica bien pero no es una imagen, verás el aviso de que no se encontró ninguna firma de imagen. Un token JWT o un texto codificado no son fotos, aunque parezcan cadenas Base64.</li>
<li><strong>Usar la variante URL sin convertirla.</strong> Algunas APIs usan Base64URL, con - y _ en lugar de + y /. Esta herramienta ya convierte esos dos caracteres automáticamente, pero si tu cadena viene con otros añadidos, revísala antes de pegarla.</li>
<li><strong>Descargar como PNG un SVG.</strong> Los SVG son vectores, no píxeles, así que el botón de PNG se desactiva para ellos: descarga el original y conviértelo con un editor vectorial si lo necesitas en PNG.</li>
</ul>"""),
],
"faqs": [
("¿Qué formatos de imagen detecta la herramienta?", "PNG, JPEG, GIF, WebP, BMP y SVG. La detección se hace leyendo la firma de los primeros bytes del archivo, así que funciona aunque la cadena venga sin data URI o con un tipo declarado incorrecto."),
("¿Puedo pegar una data URI completa, con el prefijo data:image/...?", "Sí. Si pega una data URI, la herramienta separa el prefijo, comprueba que incluya ;base64 y decodifica solo la parte Base64. También acepta la cadena Base64 sola, sin prefijo."),
("¿Por qué dice que los bytes no son una imagen si la cadena parece Base64 válido?", "Porque decodificar con éxito no basta: los bytes resultantes deben empezar con la firma de un formato de imagen conocido. Si pegaste un texto codificado, un token o una clave, decodifica bien pero no es una foto, y la herramienta te lo dice así."),
("¿La imagen se sube a algún servidor?", "No. La decodificación y la vista previa ocurren en tu navegador con JavaScript. La cadena que pegas no sale de tu dispositivo, así que puedes usarla con imágenes privadas sin preocuparte."),
("¿Puedo convertir un JPG a PNG con esta herramienta?", "Sí: una vez decodificada la imagen, el botón «Descargar como PNG» la vuelve a codificar en PNG. Ten en cuenta que el PNG resultante pesará más que el JPG original, porque PNG no usa compresión con pérdida."),
("¿Hay un límite de tamaño para la cadena Base64?", "No hay un límite establecido, pero las imágenes muy grandes (varias decenas de MB en Base64) pueden tardar un momento en procesarse y en mostrar la vista previa, sobre todo en un móvil. Para imágenes enormes, mejor descárgalas como archivo original en lugar de convertirlas a PNG en el navegador."),
],
"related": [("codificador-decodificador-base64", "Codificador y decodificador Base64"), ("imagen-a-base64", "Imagen a Base64"), ("compresor-de-imagenes", "Compresor de imágenes"), ("jpg-a-pdf", "JPG a PDF")],
}

UI_MAP["base64-to-image"] = [
    ("Paste your Base64 string (a full data URI works too)", "Pega tu cadena Base64 (también vale una data URI completa)"),
    ("Paste Base64 here, or a data URI like data:image/png;base64,iVBORw0KGgo…", "Pega aquí el Base64, o una data URI como data:image/png;base64,iVBORw0KGgo…"),
    ("Paste a Base64 string first — or click Try a Sample.", "Pega primero una cadena Base64, o haz clic en Probar un ejemplo."),
    ("That data URI is not Base64-encoded. Paste a data URI containing ;base64, or the raw Base64 string itself.", "Esa data URI no está codificada en Base64. Pega una data URI que contenga ;base64, o la cadena Base64 sin más."),
    ("That does not look like valid Base64. Check for clipped ends, quotes from JSON, or characters outside the Base64 alphabet.", "Eso no parece Base64 válido. Revisa si está recortado al final, si trae comillas de un JSON o caracteres fuera del alfabeto Base64."),
    ("Could not decode this string. Copy the complete string, including any trailing = padding, and try again.", "No se pudo decodificar esta cadena. Copia la cadena completa, incluido el relleno = del final, e inténtalo de nuevo."),
    ("Decoded successfully, but these bytes are not a picture (no PNG, JPEG, GIF, WebP, BMP or SVG signature found). Make sure the string came from an image, not text or a token.", "Se decodificó bien, pero estos bytes no son una imagen (no se encontró firma PNG, JPEG, GIF, WebP, BMP ni SVG). Asegúrate de que la cadena venga de una imagen, no de un texto o un token."),
    ("The bytes look like ", "Los bytes parecen "),
    (" but the browser could not render them — the string may be truncated or corrupted.", " pero el navegador no pudo mostrarlos: la cadena podría estar truncada o dañada."),
    ("🖼️ Convert to Image", "🖼️ Convertir a imagen"),
    ("⬇️ Download Original Image", "⬇️ Descargar imagen original"),
    ("⬇️ Download as PNG", "⬇️ Descargar como PNG"),
    ("Try a Sample", "Probar un ejemplo"),
    ("Decoded image", "Imagen decodificada"),
    ("Decoded: ", "Decodificado: "),
    (" image, ", " imagen, "),
    (" from ", " a partir de "),
    (" Base64 characters.", " caracteres Base64."),
    ("Image size", "Tamaño de la imagen"),
    ("Base64 chars", "Caracteres Base64"),
    ("Dimensions", "Dimensiones"),
    ("Format", "Formato"),
    ("Clear", "Limpiar"),
]

ES_TOOLS["imagen-a-base64"] = {
"en_slug": "image-to-base64",
"name": "Imagen a Base64", "h1": "Imagen a Base64",
"title": "Convertir imagen a Base64 online gratis | ToolNova",
"desc": "Convierte cualquier imagen a Base64 y obtén su data URI, su etiqueta HTML o su CSS listos para pegar. Gratis, sin registro y sin subir tu imagen.",
"lead": "Elige una imagen y obtén al instante su versión en Base64: como data URI completa para HTML y CSS, como Base64 sin más para APIs y JSON, o ya envuelta en una etiqueta <em>img</em> o en un <em>background-image</em>. Todo se procesa en tu navegador, así que tu imagen nunca se sube a ningún servidor.",
"sections": [
("Para qué convertir una imagen a Base64",
"""<p>Convertir una imagen a Base64 sirve para meter la imagen dentro de un archivo de texto. En lugar de un archivo separado que hay que enlazar, subir y mantener, la imagen viaja como una cadena de texto dentro del propio HTML, del CSS, de un JSON o de un correo. Eso es útil en prototipos rápidos, en plantillas de correo (donde los archivos adjuntos se bloquean con frecuencia), en APIs que solo aceptan JSON y en documentos HTML de un solo archivo que deben funcionar sin depender de ninguna carpeta de imágenes.</p>
<p>También es el formato que muchas APIs esperan cuando les envías una imagen: en vez de un archivo, reciben una cadena Base64 dentro del JSON. Y es la forma habitual de incrustar iconos pequeños y logos en CSS sin una petición extra al servidor por cada imagen. Eso sí: solo compensa con imágenes pequeñas. Una foto grande en Base64 pesa un tercio más que el archivo original y hace que la página cargue más lenta, así que para fotos grandes sigue siendo mejor enlazar el archivo.</p>"""),
("Cómo convertir una imagen a Base64",
"""<ol>
<li>Haz clic en elegir archivo y selecciona tu imagen: PNG, JPG, GIF, WebP o cualquier otro formato de imagen.</li>
<li>Elige el formato de salida: data URI completa (para HTML y CSS), solo Base64 (para APIs y JSON), etiqueta HTML <em>img</em> o CSS <em>background-image</em>.</li>
<li>Revisa los datos: formato detectado, tamaño original, dimensiones y número de caracteres Base64 generados.</li>
<li>Copia la salida con "Copiar salida" o descárgala como archivo .txt para guardarla o enviarla.</li>
</ol>"""),
("Ejemplo práctico",
"""<div class="example"><p>Pulsa "Probar una imagen de ejemplo" y verás un caso real: un PNG de <strong>416 bytes</strong> se convierte en <strong>556 caracteres Base64</strong>. La data URI completa mide 578 caracteres, porque añade el prefijo <em>data:image/png;base64,</em> delante de la cadena.</p>
<p>Es decir, la imagen crece aproximadamente un <strong>33,7 %</strong> al pasar a Base64. Con una imagen de muestra tan pequeña el aumento es de apenas 140 caracteres; con una foto de 2 MB serían unos 2,7 MB de texto. Ese es el cálculo que debes hacer antes de incrustar una imagen grande en una página: el ahorro de una petición al servidor rara vez compensa ese peso extra.</p></div>"""),
("Consejos prácticos",
"""<ul>
<li><strong>Elige bien el formato de salida.</strong> Para pegar en HTML usa la data URI o la etiqueta <em>img</em> ya generada; para enviar a una API, el Base64 solo, porque la mayoría de APIs no quieren el prefijo <em>data:…</em> y lo rechazan.</li>
<li><strong>Comprime antes de convertir.</strong> Si la imagen va a una web, pásala primero por el compresor de imágenes: cada kilobyte que recortes antes se traduce en un 33 % menos de texto después.</li>
<li><strong>Usa Base64 para iconos y logos pequeños, no para fotos.</strong> La regla práctica: por debajo de unos pocos KB, incrustar compensa; por encima, enlaza el archivo y deja que el navegador lo cachee.</li>
<li><strong>Guarda la salida en .txt si es larga.</strong> Una cadena de miles de caracteres es fácil de romper al copiarla desde un chat. El archivo descargado conserva cada carácter intacto.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Enviar la data URI completa a una API que pide Base64 solo.</strong> Es el error más habitual: la API espera la cadena y recibe <em>data:image/png;base64,…</em> delante, y la rechaza. Cambia el formato de salida a "Solo Base64" antes de copiar.</li>
<li><strong>Incrustar fotos grandes en HTML.</strong> Una foto de 3 MB se convierte en 4 MB de texto dentro del HTML, la página no se puede cachear bien y cada visita vuelve a descargar esos 4 MB. Para fotos, enlaza el archivo.</li>
<li><strong>Olvidar que el Base64 no es privado.</strong> Cualquiera que vea la cadena puede decodificarla y recuperar la imagen. No uses este método para "ocultar" imágenes sensibles.</li>
<li><strong>Elegir un archivo que no es una imagen.</strong> Si seleccionas un PDF o un documento, la herramienta te avisará de que no es una imagen: solo acepta archivos de imagen reales.</li>
</ul>"""),
],
"faqs": [
("¿Cuánto crece una imagen al convertirla a Base64?", "Alrededor de un 33 %. Cada 3 bytes de la imagen se representan con 4 caracteres de texto. El ejemplo de esta página lo muestra con cifras reales: un PNG de 416 bytes produce 556 caracteres Base64, y la data URI completa, con su prefijo, mide 578 caracteres."),
("¿Qué diferencia hay entre la data URI y el Base64 solo?", "La data URI es la cadena Base64 precedida de data:[tipo];base64, (por ejemplo data:image/png;base64,). Los navegadores necesitan ese prefijo para saber qué tipo de archivo es. Las APIs, en cambio, suelen pedir solo la cadena, porque ellas ya saben qué formato esperan."),
("¿Puedo pegar el resultado directamente en mi página web?", "Sí. Elige el formato «Etiqueta HTML img» y pega el resultado tal cual en tu HTML, o elige «CSS background-image» para usarlo en tu hoja de estilos. Funciona sin subir ningún archivo, porque la imagen viaja dentro del propio código."),
("¿Mi imagen se sube a algún servidor?", "No. La lectura y la conversión ocurren en tu navegador con JavaScript. La imagen nunca sale de tu dispositivo, así que puedes convertir fotos privadas o de trabajo sin riesgo."),
("¿Hay un límite de tamaño para la imagen?", "No hay un límite establecido, pero las imágenes muy grandes generan cadenas enormes que pueden hacer lento el navegador al copiarlas o al pegarlas en un editor. Para imágenes grandes, comprime primero y convierte después."),
("¿Por qué a veces no se muestra la vista previa?", "Algunos formatos de imagen no se pueden previsualizar en todos los navegadores, aunque la conversión a Base64 se haya hecho correctamente. En ese caso verás el aviso de vista previa no disponible, pero la cadena generada sigue siendo válida y copiable."),
],
"related": [("base64-a-imagen", "Base64 a imagen"), ("codificador-decodificador-base64", "Codificador y decodificador Base64"), ("compresor-de-imagenes", "Compresor de imágenes"), ("jpg-a-pdf", "JPG a PDF")],
}

UI_MAP["image-to-base64"] = [
    ("Your Base64 output will appear here after you choose an image — or click Try a Sample Image.", "Tu salida Base64 aparecerá aquí después de elegir una imagen, o haz clic en Probar una imagen de ejemplo."),
    ("Choose an image (PNG, JPG, GIF, WebP or any image file)", "Elige una imagen (PNG, JPG, GIF, WebP o cualquier archivo de imagen)"),
    ("That file is not an image. Choose a PNG, JPG, GIF, WebP or other image file.", "Ese archivo no es una imagen. Elige un PNG, JPG, GIF, WebP u otro archivo de imagen."),
    ("Sample encoded: PNG, 416 bytes → 556 Base64 characters (data URI 578 characters, about 33.7% larger).", "Ejemplo codificado: PNG, 416 bytes → 556 caracteres Base64 (data URI de 578 caracteres, un 33,7 % más grande)."),
    ("Full data URI (for HTML / CSS)", "Data URI completa (para HTML / CSS)"),
    ("Raw Base64 only (for APIs / JSON)", "Solo Base64 sin más (para APIs / JSON)"),
    ("HTML &lt;img&gt; tag", "Etiqueta HTML &lt;img&gt;"),
    ("(Preview unavailable for this format.)", "(Vista previa no disponible para este formato.)"),
    ("Uploaded image preview", "Vista previa de la imagen subida"),
    ("Try a Sample Image", "Probar una imagen de ejemplo"),
    ("📋 Copy Output", "📋 Copiar salida"),
    ("⬇️ Download as .txt", "⬇️ Descargar como .txt"),
    ("Copied to clipboard.", "Copiado al portapapeles."),
    ("Output format", "Formato de salida"),
    ("Base64 output", "Salida Base64"),
    ("Original size", "Tamaño original"),
    ("Base64 chars", "Caracteres Base64"),
    ("Dimensions", "Dimensiones"),
    ("Your image", "Tu imagen"),
    ("Encoded: ", "Codificado: "),
    (" image, ", " imagen, "),
    (" Base64 characters.", " caracteres Base64."),
    ("<span>Format</span>", "<span>Formato</span>"),
    ("Clear", "Limpiar"),
]

ES_TOOLS["formateador-json"] = {
"en_slug": "json-formatter",
"name": "Formateador JSON", "h1": "Formateador JSON",
"title": "Formateador JSON online gratis | ToolNova",
"desc": "Formatea, minifica y valida JSON al instante, con sangría de 2 o 4 espacios o tabulaciones. Gratis, sin registro y sin subir tus datos.",
"lead": "Pega un JSON en una sola línea ilegible y devuélvelo formateado con sangría, minificado para enviarlo, o simplemente validado para saber si tiene algún error. Es la herramienta de todos los días para quien trabaja con APIs, archivos de configuración o datos: pega, pulsa un botón y el JSON queda legible o listo para enviar.",
"sections": [
("Qué es JSON y por qué se desordena tanto",
"""<p>JSON (JavaScript Object Notation) es el formato de datos más usado en la web: las APIs lo devuelven, las apps lo guardan y los archivos de configuración lo usan. Su problema es que las máquinas lo escriben sin saltos de línea ni espacios, en una sola línea larguísima, porque a ellas no les hace falta que sea legible. A las personas, sí: un JSON minificado de una API es prácticamente imposible de revisar a ojo, y un solo carácter fuera de sitio (una coma de más, una comilla simple) lo invalida por completo.</p>
<p>Por eso existen tres operaciones básicas, y esta herramienta hace las tres. <strong>Formatear</strong> añade saltos de línea y sangría para que la estructura se vea de un vistazo. <strong>Minificar</strong> hace lo contrario: quita todos los espacios innecesarios para que el JSON pese lo menos posible al enviarlo. <strong>Validar</strong> solo comprueba si el JSON es correcto, sin cambiarlo, y te dice dónde está el error si lo hay.</p>"""),
("Cómo formatear, minificar o validar JSON",
"""<ol>
<li>Pega tu JSON en el cuadro de entrada, tal cual te llegó: en una línea, con saltos de línea, da igual.</li>
<li>Elige la sangría para el formateo: 2 espacios (lo más habitual), 4 espacios o tabulación, según el estilo de tu proyecto.</li>
<li>Pulsa "Formatear / Embellecer" para verlo legible, "Minificar" para comprimirlo, o "Solo validar" para comprobarlo sin tocarlo.</li>
<li>Copia el resultado con "Copiar salida". Todo ocurre en tu navegador: tu JSON nunca se envía a ningún servidor.</li>
</ol>"""),
("Ejemplo práctico",
"""<div class="example"><p>Una API te devuelve esto en una sola línea:</p>
<p><strong>{"nombre":"Ana","ciudad":"Madrid","edad":29}</strong></p>
<p>Al pulsar "Formatear" con 2 espacios, queda así:</p>
<p><strong>{<br>&nbsp;&nbsp;"nombre": "Ana",<br>&nbsp;&nbsp;"ciudad": "Madrid",<br>&nbsp;&nbsp;"edad": 29<br>}</strong></p>
<p>De un vistazo ves los tres campos y sus valores. Si ahora pulsas "Minificar", vuelves a la versión de una línea, lista para enviar en una petición. Y si el JSON trae un error, por ejemplo una coma después del último campo, la herramienta no lo formatea: te muestra el mensaje de error para que lo corrijas antes de seguir.</p></div>"""),
("Consejos prácticos",
"""<ul>
<li><strong>Valida antes de formatear cuando sospeches un error.</strong> "Solo validar" te confirma si el problema es de sintaxis o si el JSON está bien y el fallo está en otro sitio.</li>
<li><strong>Usa la misma sangría que tu proyecto.</strong> Si tu equipo usa 2 espacios, formatea con 2: un JSON reformateado con otra sangría genera cambios innecesarios en el control de versiones.</li>
<li><strong>Minifica solo para enviar.</strong> El JSON minificado ahorra ancho de banda en producción, pero nunca lo guardes así en tu repositorio: la próxima persona que lo abra (posiblemente tú) lo agradecerá formateado.</li>
<li><strong>Copia el error exacto al buscar ayuda.</strong> El mensaje de error del navegador indica la posición aproximada del fallo; pegarlo en tu buscador junto con "JSON" suele llevarte directo a la causa.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Comas finales.</strong> En JSON no se permite una coma después del último elemento de un objeto o una lista. Es el error más frecuente al editar a mano, y JavaScript lo perdona pero JSON no.</li>
<li><strong>Comillas simples.</strong> JSON exige comillas dobles para las claves y los valores de texto. Las comillas simples son válidas en JavaScript, pero no en JSON.</li>
<li><strong>Claves sin comillas.</strong> En JSON todas las claves deben ir entre comillas dobles: {nombre: "Ana"} no es válido, {"nombre": "Ana"} sí.</li>
<li><strong>Comentarios.</strong> JSON no admite comentarios. Si tu archivo los tiene, es JSON5 o un formato parecido, y tendrás que quitarlos antes de validarlo aquí.</li>
</ul>"""),
],
"faqs": [
("¿Cómo sé si mi JSON es válido?", "Pégalo aquí y pulsa «Solo validar». Si es válido, verás la confirmación; si no, verás el mensaje de error del navegador, que normalmente indica qué carácter falló y en qué posición aproximada."),
("¿Qué diferencia hay entre formatear y minificar?", "Formatear añade saltos de línea y sangría para que el JSON sea legible por personas. Minificar quita todos los espacios y saltos innecesarios para que ocupe lo menos posible al enviarlo por red. Son operaciones inversas: puedes pasar de una a otra cuantas veces quieras sin perder datos."),
("¿Qué sangría debo elegir: 2 espacios, 4 espacios o tabulación?", "La que use tu proyecto. 2 espacios es lo más común en JavaScript y en la mayoría de APIs; 4 espacios es habitual en Python; la tabulación aparece en algunos proyectos antiguos. Lo importante es ser constante, no la opción en sí."),
("¿Mi JSON se sube a algún servidor?", "No. El análisis se hace en tu navegador con JavaScript. Ni el JSON de entrada ni el resultado salen de tu dispositivo, así que puedes validar datos de trabajo o con información sensible sin riesgo."),
("¿Puedo validar JSON con comentarios o comillas simples?", "No: eso no es JSON estricto, sino JSON5 o código JavaScript. Esta herramienta aplica las reglas del JSON estándar, así que los comentarios y las comillas simples darán error. Quítalos antes de validar."),
("¿Por qué el error dice algo en inglés aunque la página esté en español?", "El mensaje detallado del error lo genera el propio navegador, no la página, y por eso aparece en el idioma del navegador. La parte importante —qué carácter falló y dónde— se entiende igual: busca esa posición en tu JSON."),
],
"related": [("codificador-decodificador-base64", "Codificador y decodificador Base64"), ("codificador-decodificador-url", "Codificador y decodificador de URL"), ("contador-de-palabras", "Contador de palabras"), ("eliminar-lineas-duplicadas", "Eliminar líneas duplicadas"), ("conversor-mayusculas-minusculas", "Conversor de mayúsculas y minúsculas")],
}

UI_MAP["json-formatter"] = [
    ("Formatted JSON will appear here…", "El JSON formateado aparecerá aquí…"),
    ("Please paste some JSON first.", "Pega primero algún JSON."),
    ("Nothing to copy yet — format something first.", "No hay nada que copiar todavía: formatea algo primero."),
    ("Valid JSON ✔ formatted below.", "JSON válido ✔ formateado abajo."),
    ("Valid JSON ✔ minified below.", "JSON válido ✔ minificado abajo."),
    ("Valid JSON ✔ — no errors found.", "JSON válido ✔: no se encontraron errores."),
    ("{ } Format / Beautify", "{ } Formatear / Embellecer"),
    ("✔ Validate Only", "✔ Solo validar"),
    ("📋 Copy Output", "📋 Copiar salida"),
    ("Output copied ✔", "Salida copiada ✔"),
    ("Invalid JSON: ", "JSON no válido: "),
    ("Input JSON", "JSON de entrada"),
    ("Indentation", "Sangría"),
    ("2 spaces", "2 espacios"),
    ("4 spaces", "4 espacios"),
    ("Minify", "Minificar"),
    ("Clear", "Limpiar"),
    ("Output", "Salida"),
    ("Tab", "Tabulación"),
]

ES_TOOLS["generador-lorem-ipsum"] = {
"en_slug": "lorem-ipsum-generator",
"name": "Generador de Lorem Ipsum", "h1": "Generador de Lorem Ipsum",
"title": "Generador de Lorem Ipsum online gratis | ToolNova",
"desc": "Genera texto de relleno Lorem Ipsum por párrafos, oraciones o palabras, con el inicio clásico opcional. Gratis y sin registro.",
"lead": "Genera texto de relleno Lorem Ipsum en un clic: elige cuántos párrafos, oraciones o palabras necesitas y si quieres empezar por el clásico «Lorem ipsum dolor sit amet…». Es el relleno estándar para maquetar una página, diseñar un folleto o presentar un borrador sin que el contenido real distraiga de lo que de verdad se está revisando: el diseño.",
"sections": [
("Qué es el Lorem Ipsum y por qué todo el mundo lo usa",
"""<p>El Lorem Ipsum es un texto sin sentido, en un latín alterado, que se usa como relleno desde hace siglos: los impresores del siglo XVI ya lo utilizaban para mostrar tipos de letra, y los diseñadores lo heredaron para maquetar páginas. Su origen es un tratado real de Cicerón, <em>De finibus bonorum et malorum</em>, pero las palabras están mezcladas y recortadas hasta que el texto deja de significar nada. Y esa es precisamente su virtud: al no significar nada, nadie se pone a leerlo.</p>
<p>Cuando presentas un diseño con texto real, el cliente lee el texto y opina sobre el texto. Cuando lo presentas con Lorem Ipsum, opina sobre el diseño: los espacios, los tamaños, los colores, la jerarquía. Por eso sigue siendo el estándar en diseño web, editorial y publicitario, por encima de cualquier generador de texto "realista" que acabaría distrayendo exactamente igual que el contenido definitivo.</p>"""),
("Cómo generar tu texto de relleno",
"""<ol>
<li>Escribe la cantidad que necesitas: de 1 a 100 unidades.</li>
<li>Elige el tipo: párrafos para maquetar páginas enteras, oraciones para titulares y bloques cortos, o palabras para rellenar un botón, una etiqueta o un campo.</li>
<li>Marca o desmarca "Empezar con Lorem ipsum dolor sit amet…": activado por defecto, es el inicio clásico que todo el mundo reconoce como relleno.</li>
<li>Pulsa "Generar" y copia el resultado con "Copiar texto". El texto se regenera solo cada vez que cambias la cantidad, el tipo o la casilla.</li>
</ol>"""),
("Ejemplo práctico",
"""<div class="example"><p>Estás maquetando la página principal de una tienda y necesitas tres párrafos de relleno para la sección "Sobre nosotros" antes de que el cliente escriba el texto real. Eliges cantidad 3, tipo "Párrafos" y dejas activado el inicio clásico. El resultado empieza así:</p>
<p><strong>Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.</strong> Y continúan dos párrafos más con la misma estructura: oraciones de longitud variada, con comas y puntos en lugares naturales, para que el bloque se vea como texto real.</p>
<p>Al pegarlo en la maqueta, el cliente ve de inmediato si la columna es demasiado estrecha, si el interlineado respira o si el titular queda huérfano al final de la sección, sin detenerse a corregir una frase que todavía no existe.</p></div>"""),
("Consejos prácticos",
"""<ul>
<li><strong>Genera un poco más de lo que crees necesitar.</strong> Es más fácil recortar un párrafo sobrante que quedarse corto a mitad de una maqueta y tener que regenerar todo con otra longitud.</li>
<li><strong>Usa oraciones para probar titulares.</strong> Un titular real corto y uno de relleno de 15 palabras se comportan de forma muy distinta: genera oraciones sueltas para comprobar cómo se rompen las líneas en móvil.</li>
<li><strong>Desactiva el inicio clásico si el relleno debe pasar desapercibido.</strong> En pruebas con usuarios, el "Lorem ipsum dolor sit amet" delata al instante que es relleno; sin él, el bloque parece texto real a primera vista.</li>
<li><strong>Combínalo con el contador de palabras.</strong> Si tu diseño debe acoger un texto final de unas 300 palabras, genera 300 palabras de relleno y maqueta con esa medida exacta, no con "más o menos tres párrafos".</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Publicar una web con Lorem Ipsum dentro.</strong> Es el error clásico: el relleno que se olvida en una esquina llega a producción, lo indexa Google y lo lee un cliente. Antes de publicar, busca "lorem" en todo el sitio.</li>
<li><strong>Maquetar solo con párrafos perfectos.</strong> El texto real tiene títulos, listas, citas y párrafos de una sola línea. Si solo pruebas con bloques uniformes, el diseño se romperá con el primer contenido real irregular.</li>
<li><strong>Usar relleno en documentos legales o formales.</strong> En un contrato, un informe o una propuesta, un párrafo de relleno olvidado no es un detalle estético: es un error grave. El Lorem Ipsum es solo para diseño.</li>
</ul>"""),
],
"faqs": [
("¿Qué significa Lorem Ipsum?", "Nada, deliberadamente. Viene de un texto latino real de Cicerón, pero las palabras están alteradas y mezcladas para que no formen frases con sentido. Así cumple su función: ocupar espacio sin que nadie se detenga a leerlo."),
("¿Puedo usar el texto generado en proyectos comerciales?", "Sí. El Lorem Ipsum es un texto de relleno tradicional sin derechos de autor que te impidan usarlo. Eso sí: úsalo solo como relleno temporal en maquetas y diseños, nunca como contenido publicado."),
("¿Cuántas palabras, oraciones o párrafos puedo generar?", "De 1 a 100 unidades de cada tipo. Para la mayoría de maquetas basta con 3 a 5 párrafos; 100 párrafos es texto para un libro entero de relleno."),
("¿Por qué casi siempre empieza con «Lorem ipsum dolor sit amet»?", "Porque es el inicio tradicional desde el siglo XVI y funciona como señal universal de «esto es relleno». La casilla lo tiene activado por defecto, pero puedes desactivarla para que el texto empiece con palabras aleatorias."),
("¿El generador produce texto en español?", "No: genera el Lorem Ipsum clásico en latín, que es el estándar del diseño en todo el mundo. Si necesitas relleno en español, el propio texto real de tu proyecto (o su borrador) es mejor opción que un pseudo-español inventado."),
("¿El texto sirve para probar el SEO de una página?", "No. Los buscadores ignoran o penalizan el contenido sin sentido, y una página publicada con Lorem Ipsum da una imagen descuidada. Úsalo solo en maquetas y borradores, y sustitúyelo por texto real antes de publicar."),
],
"related": [("contador-de-palabras", "Contador de palabras"), ("conversor-mayusculas-minusculas", "Conversor de mayúsculas y minúsculas"), ("eliminar-lineas-duplicadas", "Eliminar líneas duplicadas"), ("contador-caracteres-instagram", "Contador de caracteres de Instagram")],
}

UI_MAP["lorem-ipsum-generator"] = [
    ("Start with “Lorem ipsum dolor sit amet…”", "Empezar con “Lorem ipsum dolor sit amet…”"),
    ("Generate some text first.", "Genera primero algún texto."),
    ("Copied to clipboard ✔", "Copiado al portapapeles ✔"),
    ("📄 Generate", "📄 Generar"),
    ("📋 Copy Text", "📋 Copiar texto"),
    ("Generated text", "Texto generado"),
    ("Paragraphs", "Párrafos"),
    ("Sentences", "Oraciones"),
    ("Amount", "Cantidad"),
    ("Generate", "Generar"),
    ("Words", "Palabras"),
]

ES_TOOLS["conversor-de-colores"] = {
"en_slug": "color-converter",
"name": "Conversor de colores", "h1": "Conversor de colores",
"title": "Conversor de colores HEX, RGB y HSL online gratis | ToolNova",
"desc": "Convierte cualquier color entre HEX, RGB y HSL al instante: elige con el selector o escribe el código y copia el valor que necesites.",
"lead": "Elige un color con el selector o escribe su código HEX y obtén al instante sus valores en HEX, RGB y HSL, listos para copiar a tu CSS, a tu herramienta de diseño o a tu documento. Es el conversor que necesitas cuando un cliente te pasa un color en un formato y tu proyecto lo pide en otro.",
"sections": [
("Tres formas de decir el mismo color",
"""<p>Un color se puede escribir de tres maneras, y cada herramienta prefiere una. <strong>HEX</strong> es el formato de la web: un # seguido de 6 dígitos hexadecimales, dos por canal (rojo, verde y azul). Así, #FF0000 es rojo puro: FF de rojo, 00 de verde y 00 de azul. <strong>RGB</strong> dice lo mismo con números del 0 al 255 por canal: rgb(255, 0, 0). <strong>HSL</strong> lo describe de forma más humana: tono (un ángulo de 0 a 360 en la rueda de color), saturación y luminosidad, como hsl(0, 100%, 50%) para ese mismo rojo.</p>
<p>¿Por qué existen los tres? HEX es compacto y es el que usan CSS y la mayoría de herramientas de diseño. RGB es el que entienden los programas de imagen y el que devuelven los selectores de color del sistema. HSL es el más intuitivo para ajustar: subir la luminosidad aclara un color y bajar la saturación lo apaga, sin tener que recalcular tres canales. Saber pasar de uno a otro sin calculadora es lo que hace esta herramienta por ti.</p>"""),
("Cómo convertir un color",
"""<ol>
<li>Elige un color con el selector de color, o escribe su código HEX en el campo (vale con o sin #, y en 3 o 6 dígitos).</li>
<li>La muestra grande cambia al instante y los tres valores se actualizan a la vez: HEX, RGB y HSL.</li>
<li>Pulsa "Copiar" bajo el formato que necesites y pégalo directamente en tu CSS, tu documento o tu herramienta de diseño.</li>
<li>Si escribes un código no válido, verás un aviso: revisa que tenga 3 o 6 dígitos hexadecimales (del 0 al 9 y de la A a la F).</li>
</ol>"""),
("Ejemplo práctico",
"""<div class="example"><p>Un cliente te pasa el color corporativo de su marca: <strong>#0E7C86</strong>, un verde azulado. Lo escribes en el conversor y obtienes:</p>
<p><strong>RGB: rgb(14, 124, 134)</strong> — 14 de rojo, 124 de verde y 134 de azul.<br><strong>HSL: hsl(185, 81%, 29%)</strong> — tono 185 (entre el cian y el azul), saturación 81 % y luminosidad 29 %, un color bastante oscuro e intenso.</p>
<p>Con el HSL ya sabes cómo crear la paleta: sube la luminosidad al 40 % para un botón en hover más claro, o bájala al 20 % para el pie de página, manteniendo el mismo tono 185 para que toda la marca siga siendo coherente. Y con el RGB puedes pasarlo tal cual a cualquier programa de imagen.</p></div>"""),
("Crear una paleta a partir de un solo color",
"""<p>Un color base más tres movimientos en HSL te dan toda una paleta de trabajo, sin adivinar y sin accidentes turbios. Toma el propio verde azulado de ToolNova, <strong>#0E7C86</strong> (rgb(14, 124, 134), hsl(185, 81%, 29%)), y cambia solo un número cada vez:</p>
<ul>
<li><strong>Tono más oscuro:</strong> luminosidad del 29 % al 19 %, con el tono y la saturación intactos: hsl(185, 81%, 19%) es <strong>#095158</strong>, rgb(9, 81, 88). Úsalo para encabezados, pies de página y estados de botón pulsado.</li>
<li><strong>Tono más claro:</strong> luminosidad del 29 % al 39 %: hsl(185, 81%, 39%) es <strong>#13A7B4</strong>, rgb(19, 167, 180). Úsalo para estados hover, destacados y enlaces sobre fondo oscuro.</li>
<li><strong>Versión apagada:</strong> saturación del 81 % al 40 %, con la luminosidad intacta: hsl(185, 40%, 29%) es <strong>#2C6368</strong>, rgb(44, 99, 104). Úsala para zonas grandes de fondo y texto secundario, donde el verde azulado a plena intensidad gritaría demasiado.</li>
</ul>
<p>Tres colores, una sola familia de tonos, cero choques, y todos los valores de arriba puedes comprobarlos en el conversor: escribe cualquiera de los tres códigos HEX y los paneles RGB y HSL lo confirman.</p>"""),
("Consejos prácticos",
"""<ul>
<li><strong>Usa el código de 3 dígitos como atajo.</strong> #F00 es lo mismo que #FF0000, y #0E7 es lo mismo que #00EE77: cada dígito se duplica. Sirve para los colores simples; para un color corporativo exacto, usa siempre los 6 dígitos.</li>
<li><strong>Copia desde el botón, no a mano.</strong> Un dígito cambiado convierte un azul corporativo en un morado: el botón "Copiar" de cada formato evita errores de transcripción.</li>
<li><strong>Diseña variaciones con HSL.</strong> Mantén el tono y mueve solo saturación y luminosidad: así generas toda una paleta armonizada (fondo, botón, hover, texto) a partir de un solo color base.</li>
<li><strong>Comprueba el contraste antes de publicar.</strong> Un color bonito sobre blanco puede ser ilegible como texto. Si el color va a llevar letras encima, verifica que el contraste cumpla al menos el nivel AA de accesibilidad.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Olvidar la # en HEX.</strong> En CSS, 0E7C86 sin # no es un color válido: la almohadilla forma parte del código. Esta herramienta la acepta al escribir, pero tu CSS no la perdonará.</li>
<li><strong>Confundir RGB con CMYK.</strong> RGB es para pantallas (luz) y CMYK para impresión (tinta). Un color RGB vibrante puede salir apagado en papel: si vas a imprimir, convierte a CMYK en tu programa de diseño, no aquí.</li>
<li><strong>Copiar el valor con espacios de más o de menos.</strong> rgb(14,124,134) y rgb(14, 124, 134) son lo mismo en CSS, pero algunos sistemas antiguos o validadores estrictos prefieren el formato con espacios. El botón de copiar entrega el formato estándar.</li>
<li><strong>Guiarte solo por cómo se ve en tu pantalla.</strong> Cada pantalla muestra los colores de forma ligeramente distinta. Para un color de marca, confirma el código exacto con el cliente, no con lo que ves en tu monitor.</li>
</ul>"""),
],
"faqs": [
("¿Qué es un código de color HEX?", "Es la forma de escribir un color para la web: una # seguida de 6 dígitos hexadecimales. Los dos primeros representan el rojo, los dos siguientes el verde y los dos últimos el azul, cada uno de 00 (nada) a FF (máximo). Así, #FFFFFF es blanco, #000000 es negro y #FF0000 es rojo puro."),
("¿Cómo convierto un color RGB a HEX?", "Esta herramienta parte de un código HEX y te da su RGB y su HSL. Para el camino inverso (de RGB a HEX), usa el conversor de HEX a RGB, que incluye la conversión inversa: escribe los tres valores RGB y obtén el HEX equivalente."),
("¿Qué significan los valores de HSL?", "H es el tono: un ángulo de 0 a 360 grados en la rueda de color (0 es rojo, 120 es verde, 240 es azul). S es la saturación: 0 % es gris y 100 % es el color más vivo. L es la luminosidad: 0 % es negro, 50 % es el color puro y 100 % es blanco."),
("¿Puedo usar códigos HEX de 3 dígitos?", "Sí. Un código de 3 dígitos es un atajo: cada dígito se duplica para formar el de 6. #F00 equivale a #FF0000 y #0E7 a #00EE77. Esta herramienta acepta ambos formatos al escribir."),
("¿Por qué el color se ve distinto en pantalla y en papel?", "Porque son sistemas distintos: las pantallas crean color con luz (RGB) y el papel con tinta (CMYK). Algunos colores RGB intensos no se pueden reproducir con tinta y salen más apagados. Para impresión, convierte el color en tu programa de diseño y pide una prueba impresa."),
("¿El conversor guarda los colores que consulto?", "No. Todo el cálculo ocurre en tu navegador en el momento y no se envía ni se guarda nada. Puedes convertir colores de marca o de clientes sin preocuparte."),
("¿De qué color es #0e7c86?", "Un verde azulado oscuro. #0e7c86 se convierte en rgb(14, 124, 134) y hsl(185, 81%, 29%): un verde azulado, más oscuro que el turquesa y más verde que el azul marino. Es el color de marca que se usa en todo ToolNova. Pégalo en el conversor de arriba para verlo con su muestra y sus valores listos para copiar."),
("¿Cómo convierto HEX a RGB?", "Divide el código en tres pares, uno para el rojo, el verde y el azul, y convierte cada par de hexadecimal (base 16) a decimal. Por ejemplo, #FF5733 se divide en FF, 57 y 33, que son 255, 87 y 51 en decimal, así que el valor RGB es rgb(255, 87, 51). Esta página muestra el valor RGB de cualquier color que elijas o escribas, y el conversor de HEX a RGB convierte en ambas direcciones."),
],
"related": [("hex-a-rgb", "Conversor de HEX a RGB"), ("compresor-de-imagenes", "Compresor de imágenes"), ("generador-codigo-qr", "Generador de código QR"), ("contador-de-palabras", "Contador de palabras")],
}

UI_MAP["color-converter"] = [
    ("Enter a valid HEX code, like #0E7C86 or #F00.", "Escribe un código HEX válido, como #0E7C86 o #F00."),
    ("Pick a color", "Elige un color"),
    ("HEX code", "Código HEX"),
    ("Copied: ", "Copiado: "),
    ("Copy", "Copiar"),
]


ES_TOOLS["comprimir-imagen-a-20kb"] = {
"en_slug": "compress-image-to-20kb",
"name": "Comprimir imagen a 20 KB", "h1": "Comprimir imagen a 20 KB",
"title": "Comprimir imagen a 20 KB gratis online | ToolNova",
"desc": "Comprime cualquier foto a 20 KB o menos en un clic: gratis, al instante y sin salir de tu navegador. Ideal para avatares, miniaturas y formularios con el límite más estricto.",
"lead": "Comprime cualquier foto a 20 KB o menos en un clic, gratis y sin que tu imagen salga de tu navegador. Es la herramienta para el límite más estricto de internet: cuando el formulario no acepta ni un kilobyte más, aquí cabe tu foto con la mayor calidad que 20 KB permiten.",
"sections": [
("Por qué algunos formularios exigen solo 20 KB",
"""<p>Veinte kilobytes es el límite más duro que te vas a encontrar en un formulario normal: avatares de foros, fotos pequeñas en firmas de correo, miniaturas de anuncios clasificados y algunos portales antiguos de solicitudes que todavía limitan los adjuntos a 20 KB. Es diminuto a propósito: a ese tamaño un sitio puede mostrar miles de avatares sin volverse lento. Pero está lejísimos de lo que pesa una foto de móvil actual, que suele estar entre 3 y 8 MB, es decir, entre 150 y 400 veces el límite.</p>
<p>La verdad honesta sobre los 20 KB: no se puede conservar una foto a resolución completa con ese presupuesto. Algo tiene que ceder, y son las dimensiones. Un archivo de 20 KB es una imagen para verse en pequeño — un avatar de 100 a 200 píxeles de ancho, una foto de firma, una miniatura —, no una foto para imprimir ni para ver a pantalla completa. Esta página está hecha justo para ese trabajo: busca automáticamente las dimensiones más grandes y la mejor calidad que quepan en 20 KB, y tu foto nunca sale de tu dispositivo.</p>"""),
("Cómo funciona la compresión a 20 KB",
"""<ol>
<li>Haz clic en «Elige una imagen» y selecciona cualquier JPEG, PNG o WebP: la compresión a 20 KB empieza en cuanto carga.</li>
<li>La herramienta recorre las calidades JPEG de alta a baja y se queda con la mejor que siga cabiendo en 20 KB.</li>
<li>Solo si con la calidad no basta, reduce las dimensiones por pasos y vuelve a buscar: así el resultado conserva toda la resolución que el presupuesto permite.</li>
<li>Revisa el resultado — tamaño, dimensiones y vista previa lado a lado — y pulsa «Descargar imagen de 20 KB». Todo en segundos.</li>
</ol>
<p>El formato de salida es JPEG automáticamente: el PNG comprime sin pérdida y no puede alcanzar un tamaño exacto de forma fiable. Todo se procesa en tu navegador: nada se sube, se guarda ni lo ve nadie. Si tu foto de móvil pasa por varios pasos de reducción, es normal a 20 KB, no un fallo: a los tamaños en que estas imágenes se muestran de verdad (un avatar, una miniatura, una firma), el resultado sigue viéndose limpio.</p>"""),
("Ejemplo práctico",
"""<div class="example"><p>Necesitas la foto de un producto en menos de 20 KB para la miniatura de un anuncio en un foro. Tu foto de móvil: <strong>4032 × 3024 píxeles y 3,8 MB</strong>, un solo objeto sobre fondo liso.</p>
<p>La herramienta primero prueba todas las calidades a resolución completa, pero incluso la calidad más baja usable queda muy por encima de 20 KB: sencillamente hay demasiados píxeles. Entonces baja las dimensiones por pasos y vuelve a buscar, hasta quedarse en unos <strong>1050 × 790 píxeles y 19,4 KB</strong>: por debajo del límite, con el producto todavía reconocible. En la página del anuncio, donde la miniatura se muestra a unos 300 × 225 píxeles, la versión comprimida se ve limpia. Tiempo total: unos segundos, sin instalar programas ni crear cuentas.</p>
<p>Si tu formulario permite 50 KB o más, usa esa página: conserva bastante más resolución. Pero cuando el límite es 20 KB, esto es lo máximo que ese presupuesto da de sí.</p></div>"""),
("Consejos para la mejor calidad a 20 KB",
"""<ul>
<li><strong>Recorta primero y comprime después.</strong> A 20 KB cada píxel del presupuesto cuenta. Recortar el fondo vacío antes de subir la foto deja todo el presupuesto para la cara o el objeto que importa.</li>
<li><strong>Empieza desde el original, no desde una copia reguardada.</strong> Cada vez que se guarda un JPEG se pierde detalle; comprimir un archivo ya comprimido se ve peor con los mismos 20 KB.</li>
<li><strong>Evita las fotos muy detalladas si puedes elegir.</strong> Un paisaje lleno de hojas o una multitud necesitan muchos más datos que un retrato sobre fondo liso: con el mismo límite, la foto sencilla quedará más grande y nítida.</li>
<li><strong>Juzga el resultado al tamaño real de uso.</strong> Un archivo de 20 KB visto al 100 % en un monitor grande siempre se verá blando; míralo al tamaño del avatar o la miniatura, que es donde va a vivir.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Subir tu foto de identidad a un compresor cualquiera.</strong> Muchos servicios suben tu imagen a su servidor. Esta herramienta trabaja en tu navegador: para fotos personales, eso no es un detalle menor.</li>
<li><strong>Esperar calidad de impresión con 20 KB.</strong> Si la foto va a imprimirse o a verse a pantalla completa, 20 KB no es el objetivo adecuado: pide el límite real del sitio o usa la página de 100 KB o 200 KB.</li>
<li><strong>Pre-reducir la foto a un tamaño minúsculo «por si acaso».</strong> Deja que la herramienta decida: reduce solo lo que el límite exige y conserva toda la resolución posible.</li>
<li><strong>Usar una captura de pantalla en vez de la foto original.</strong> Las capturas añaden artefactos y pierden resolución; comprime siempre el archivo original.</li>
</ul>"""),
],
"faqs": [
("¿Cómo comprimir una imagen a 20 KB exactos?", "Sube tu foto a esta página: la herramienta busca automáticamente la mejor calidad y las dimensiones más grandes que quepan en 20 KB o menos, y descarga el resultado. No tienes que probar calidades a mano ni adivinar dimensiones."),
("¿Se puede comprimir una foto a 20 KB sin perder calidad?", "No del todo: pasar de varios megabytes a 20 KB exige bajar la calidad y, casi siempre, las dimensiones. Lo que sí hace la herramienta es perder lo mínimo imprescindible: a tamaño de avatar o miniatura, el resultado se ve limpio aunque el archivo original haya encogido un 99 %."),
("¿Por qué mi foto no baja a 20 KB?", "Las fotos muy detalladas (paisajes, multitudes, texturas finas) necesitan más datos. Si la herramienta no alcanza los 20 KB ni con el ajuste más bajo, recorta la foto más ajustada al sujeto o prueba con un objetivo mayor, como 50 KB."),
("¿El archivo descargado es exactamente de 20 KB?", "Es de 20 KB o menos, nunca más: la herramienta garantiza que no supera el límite, así que el formulario lo aceptará. El tamaño final exacto (por ejemplo 19,4 KB) depende del contenido de la foto."),
("¿Mis fotos se suben a algún servidor?", "No. Toda la compresión ocurre en tu navegador con JavaScript. Cierra la pestaña y la foto desaparece: nada se transmite ni se guarda."),
("¿20 KB sirve para una foto de perfil de WhatsApp o de un foro?", "Para un foro con límite de 20 KB, sí: es justo su caso de uso. Para WhatsApp no necesitas comprimir antes, porque la propia aplicación reduce la foto al enviarla."),
],
"related": [("comprimir-imagen-a-50kb", "Comprimir imagen a 50 KB"), ("comprimir-imagen-a-100kb", "Comprimir imagen a 100 KB"), ("compresor-de-imagenes", "Compresor de imágenes"), ("jpg-a-pdf", "JPG a PDF")],
}

UI_MAP["compress-image-to-20kb"] = [
    ("Choose an image (JPEG, PNG or WebP)", "Elige una imagen (JPEG, PNG o WebP)"),
    ("🎯 20 KB target", "🎯 Objetivo: 20 KB"),
    ("Compressed (≤ 20 KB)", "Comprimida (≤ 20 KB)"),
    ("⬇️ Download 20KB Image", "⬇️ Descargar imagen de 20 KB"),
    ("Compressed size", "Tamaño comprimido"),
    ("Original size", "Tamaño original"),
    ("Dimensions", "Dimensiones"),
    ("Saved", "Ahorrado"),
    ("That file is not an image. Please choose a JPEG, PNG or WebP.", "Ese archivo no es una imagen. Elige un JPEG, PNG o WebP."),
    ("Even the smallest setting couldn\\u2019t reach ", "Ni siquiera el ajuste más bajo alcanzó los "),
    (" KB for this image. Try cropping it tighter or a higher target.", " KB en esta imagen. Recórtala más o prueba un objetivo mayor."),
    ("Compressing to ", "Comprimiendo a "),
    (" KB — this can take a few seconds on large photos…", " KB — puede tardar unos segundos con fotos grandes…"),
    ("Compressed to ", "Comprimida a "),
    (" (target ≤ ", " (objetivo ≤ "),
    (" at quality ", " con calidad "),
    ("Choose an image first.", "Elige primero una imagen."),
]

ES_TOOLS["comprimir-imagen-a-50kb"] = {
"en_slug": "compress-image-to-50kb",
"name": "Comprimir imagen a 50 KB", "h1": "Comprimir imagen a 50 KB",
"title": "Comprimir imagen a 50 KB gratis online | ToolNova",
"desc": "Comprime cualquier foto a 50 KB o menos en un clic: gratis, al instante y sin salir de tu navegador. Perfecta para solicitudes de empleo, portales de admisión y fotos de identidad.",
"lead": "Comprime cualquier foto a 50 KB o menos en un clic, gratis y sin que tu foto salga de tu navegador. Cincuenta kilobytes es el límite que más se repite en el papeleo de internet: solicitudes, admisiones, becas y ofertas de empleo. Aquí tu foto cabe en ese límite con la mejor calidad posible.",
"sections": [
("Por qué 50 KB es el número que piden todos",
"""<p>Cincuenta kilobytes es el límite más común en el papeleo online. Portales de solicitudes de gobiernos y universidades, formularios de becas y sitios de empleo ponen el tope exactamente en 50 KB para la foto y la firma. Los sistemas de correo también rechazan adjuntos demasiado grandes, y esos fallos de «archivo demasiado grande» suelen llegar minutos antes de la fecha límite.</p>
<p>La regla existe porque millones de estos archivos viven en un mismo servidor, y cada megabyte ahorrado es un coste ahorrado. El problema: una foto normal de móvil pesa hoy entre 3 y 8 MB, unas cien veces más de lo permitido. Reducirla a mano en un editor exige ir probando; y muchos compresores online suben tu foto de identidad al servidor de otra persona. Esta página evita todo eso: una subida, un pase automático, un archivo garantizado en 50 KB o menos, y tu foto nunca sale de tu dispositivo.</p>"""),
("Cómo funciona la compresión a 50 KB",
"""<ol>
<li>Haz clic en «Elige una imagen» y selecciona cualquier JPEG, PNG o WebP: la compresión a 50 KB empieza en cuanto carga.</li>
<li>La herramienta recorre las calidades JPEG de alta a baja y se queda con la mejor que siga cabiendo en 50 KB.</li>
<li>Si con la calidad no basta, reduce las dimensiones por pasos y vuelve a buscar.</li>
<li>Revisa el resultado — tamaño, dimensiones y vista previa lado a lado — y pulsa «Descargar imagen de 50 KB». Todo en segundos.</li>
</ol>
<p>El formato de salida es JPEG automáticamente, porque el PNG comprime sin pérdida y no puede alcanzar un tamaño exacto de forma fiable. Todo se procesa en tu navegador: nada se sube, se guarda ni lo ve nadie.</p>"""),
("Ejemplo práctico",
"""<div class="example"><p>Necesitas una foto tipo carnet para un formulario de admisión con límite de 50 KB. Tu foto de móvil: <strong>4032 × 3024 píxeles y 4,2 MB</strong>.</p>
<p>La herramienta primero prueba el tamaño completo en JPEG: con calidad 72 % queda en unos 210 KB, todavía demasiado grande. Baja la calidad al mínimo y sigue en 96 KB, así que reduce las dimensiones a unos <strong>1400 × 1050 píxeles</strong> y vuelve a buscar. Con calidad 68 %, el archivo queda en <strong>48,3 KB</strong>: por debajo del límite con la mejor calidad posible. En el formulario, donde la foto se muestra a unos 200 × 200 píxeles, la versión comprimida no se distingue del original. Tiempo total: unos segundos, sin instalar programas ni crear cuentas.</p></div>"""),
("Consejos para llegar a 50 KB con la mejor calidad",
"""<ul>
<li><strong>Recorta primero.</strong> Una foto de identidad rodeada de fondo vacío desperdicia la mitad de su presupuesto de 50 KB en nada. Recorta a la cara o al sujeto antes de subirla y el resultado será visiblemente más nítido.</li>
<li><strong>Empieza desde el original, no desde una copia reguardada.</strong> Cada guardado JPEG desecha detalle; comprimir un archivo ya comprimido se ve peor con los mismos 50 KB. Sube siempre la copia más fresca que tengas.</li>
<li><strong>No reduzcas de antemano a dimensiones diminutas.</strong> Deja que la herramienta decida: solo reduce las dimensiones lo que el límite de 50 KB exige, conservando toda la resolución posible.</li>
<li><strong>Para escaneos y firmas, usa imagen oscura sobre fondo claro.</strong> Los documentos de alto contraste comprimen mucho mejor que las imágenes coloridas y recargadas con el mismo tamaño: a menudo caben con mayor calidad.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Subir tu foto de identidad a un sitio cualquiera.</strong> Muchos compresores guardan una copia en su servidor. Para documentos personales, usa solo herramientas que trabajen en tu navegador, como esta.</li>
<li><strong>Comprimir una foto ya comprimida varias veces.</strong> Cada pase JPEG pierde detalle; si la foto ya pasó por WhatsApp o por otro compresor, el resultado a 50 KB será peor que partiendo del original.</li>
<li><strong>Dejar fondo vacío alrededor de la cara.</strong> En una foto tipo carnet, el fondo es presupuesto desperdiciado: recorta ajustado antes de comprimir.</li>
<li><strong>Confundir 50 KB con 50 MB.</strong> Algunos formularios escriben el límite en KB y otros en MB; revisa la unidad antes de comprimir, porque 50 MB no necesita ninguna compresión.</li>
</ul>"""),
],
"faqs": [
("¿Cómo comprimir una foto a 50 KB para un formulario?", "Sube la foto a esta página: la herramienta ajusta automáticamente calidad y dimensiones hasta quedar en 50 KB o menos, y descarga el resultado listo para adjuntar. No necesitas ningún programa ni probar valores a mano."),
("¿50 KB es suficiente para una foto de identidad?", "Sí, para mostrarse en un formulario: la foto se ve a unos 200 × 200 píxeles, y a ese tamaño una foto bien recortada de 48 KB se ve nítida. No sirve para imprimir en grande, pero los portales no la imprimen: la muestran en pantalla."),
("¿Por qué piden justo 50 KB en solicitudes y admisiones?", "Porque gestionan millones de archivos: un límite bajo mantiene bajos el almacenamiento y el coste. Es el estándar de facto en portales de empleo, becas y admisión en muchos países."),
("¿La foto comprimida se ve borrosa?", "Depende de la foto original. Un retrato bien iluminado y recortado a la cara queda limpio a 50 KB; una foto oscura o muy detallada perderá algo de nitidez, pero seguirá siendo perfectamente reconocible en el formulario."),
("¿Puedo comprimir una firma escaneada a 50 KB?", "Sí, y las firmas son un caso ideal: trazo oscuro sobre fondo blanco comprime muy bien, así que una firma escaneada suele caber en 50 KB con alta calidad."),
("¿Mis fotos se suben a algún servidor?", "No. Toda la compresión ocurre en tu navegador. Cierra la pestaña y la foto desaparece: nada se transmite ni se guarda."),
],
"related": [("comprimir-imagen-a-20kb", "Comprimir imagen a 20 KB"), ("comprimir-imagen-a-100kb", "Comprimir imagen a 100 KB"), ("compresor-de-imagenes", "Compresor de imágenes"), ("jpg-a-pdf", "JPG a PDF")],
}

UI_MAP["compress-image-to-50kb"] = [
    ("Choose an image (JPEG, PNG or WebP)", "Elige una imagen (JPEG, PNG o WebP)"),
    ("🎯 50 KB target", "🎯 Objetivo: 50 KB"),
    ("Compressed (≤ 50 KB)", "Comprimida (≤ 50 KB)"),
    ("⬇️ Download 50KB Image", "⬇️ Descargar imagen de 50 KB"),
    ("Compressed size", "Tamaño comprimido"),
    ("Original size", "Tamaño original"),
    ("Dimensions", "Dimensiones"),
    ("Saved", "Ahorrado"),
    ("That file is not an image. Please choose a JPEG, PNG or WebP.", "Ese archivo no es una imagen. Elige un JPEG, PNG o WebP."),
    ("Even the smallest setting couldn\\u2019t reach ", "Ni siquiera el ajuste más bajo alcanzó los "),
    (" KB for this image. Try cropping it tighter or a higher target.", " KB en esta imagen. Recórtala más o prueba un objetivo mayor."),
    ("Compressing to ", "Comprimiendo a "),
    (" KB — this can take a few seconds on large photos…", " KB — puede tardar unos segundos con fotos grandes…"),
    ("Compressed to ", "Comprimida a "),
    (" (target ≤ ", " (objetivo ≤ "),
    (" at quality ", " con calidad "),
    ("Choose an image first.", "Elige primero una imagen."),
]

ES_TOOLS["comprimir-imagen-a-100kb"] = {
"en_slug": "compress-image-to-100kb",
"name": "Comprimir imagen a 100 KB", "h1": "Comprimir imagen a 100 KB",
"title": "Comprimir imagen a 100 KB gratis online | ToolNova",
"desc": "Comprime cualquier foto a 100 KB o menos en un clic: gratis, al instante y sin salir de tu navegador. Ideal para fotos de perfil, formularios, avatares y adjuntos de correo.",
"lead": "Comprime cualquier foto a 100 KB o menos en un clic, gratis y sin que tu imagen salga de tu navegador. Cien kilobytes es el límite que aparece una y otra vez en fotos de perfil, formularios y anuncios: lo bastante pequeño para que las páginas carguen rápido y lo bastante grande para que un retrato o una foto de producto se vea limpio.",
"sections": [
("Por qué 100 KB es un límite tan frecuente",
"""<p>Cien kilobytes es el número que se repite en formulario tras formulario: fotos de perfil, solicitudes y admisiones, portales de becas, avatares de foros y perfiles de comunidades suelen poner el tope en 100 KB. Las firmas de correo con foto, los directorios de colegios y clubes y los anuncios clasificados con foto caen en la misma cifra. Es lo bastante pequeño para que las páginas sean rápidas y el almacenamiento barato, pero lo bastante grande para un retrato limpio o una foto de producto a tamaño de pantalla.</p>
<p>El problema es que una foto de móvil actual pesa entre 3 y 8 MB, de 30 a 80 veces más que el límite. Un editor de escritorio puede hacerlo, pero exige varios pasos manuales, y la mayoría de compresores gratuitos suben tu foto a su servidor primero. Esta página lo hace en un pase automático, con la mejor calidad que quepa en 100 KB, y tu foto nunca sale de tu dispositivo.</p>"""),
("Cómo funciona la compresión a 100 KB",
"""<ol>
<li>Haz clic en «Elige una imagen» y selecciona cualquier JPEG, PNG o WebP: la compresión a 100 KB empieza en cuanto carga.</li>
<li>La herramienta recorre las calidades JPEG de alta a baja y se queda con la mejor que siga cabiendo en 100 KB.</li>
<li>Solo si con la calidad no basta, reduce las dimensiones por pasos y vuelve a buscar: así el resultado conserva toda la resolución que el presupuesto permite.</li>
<li>Revisa el resultado — tamaño, dimensiones y vista previa lado a lado — y pulsa «Descargar imagen de 100 KB». Todo en segundos.</li>
</ol>
<p>El formato de salida es JPEG automáticamente, porque el PNG comprime sin pérdida y no puede alcanzar un tamaño exacto de forma fiable. Y un matiz honesto: a diferencia del objetivo de 200 KB, una foto detallada a resolución completa normalmente no cabe en 100 KB, así que espera uno o dos pasos de reducción; a los tamaños en que estas fotos se muestran de verdad (una foto de perfil, una miniatura de formulario), el resultado sigue viéndose limpio.</p>"""),
("Ejemplo práctico",
"""<div class="example"><p>Necesitas la foto de un producto en menos de 100 KB para un anuncio clasificado. Tu foto de móvil: <strong>4032 × 3024 píxeles y 4,2 MB</strong>, un solo objeto sobre fondo liso.</p>
<p>La herramienta primero recorre las calidades a resolución completa, pero incluso la calidad más baja usable queda muy por encima de 100 KB: sencillamente hay demasiados píxeles. Entonces baja las dimensiones por pasos y vuelve a buscar, hasta quedarse en unos <strong>1650 × 1240 píxeles, calidad 72 % y 96 KB</strong>: por debajo del límite, con el producto todavía nítido. En la página del anuncio, donde la foto se muestra a unos 800 × 600 píxeles, la versión comprimida se ve limpia y detallada. Tiempo total: unos segundos, sin instalar programas ni crear cuentas.</p>
<p>Si tu formulario permite 200 KB, esa página conserva más resolución; pero cuando el límite es 100 KB, esto es lo máximo que el presupuesto da de sí.</p></div>"""),
("Consejos para la mejor calidad a 100 KB",
"""<ul>
<li><strong>Recorta primero y comprime después.</strong> A 100 KB cada píxel del presupuesto cuenta. Quitar el fondo vacío antes de subir la foto deja todo el presupuesto para la cara o el producto que importa.</li>
<li><strong>Empieza desde el original, no desde una copia reguardada.</strong> Cada guardado JPEG desecha detalle; comprimir un archivo ya comprimido se ve peor con los mismos 100 KB.</li>
<li><strong>No reduzcas de antemano «por si acaso».</strong> Deja que la herramienta decida: solo reduce las dimensiones lo que el límite exige.</li>
<li><strong>Para fotos de perfil, ilumina bien la cara.</strong> Una cara bien iluminada y enfocada comprime mucho mejor que una foto oscura o movida, y a 100 KB la diferencia se nota.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Subir tu foto a un compresor que la guarda en su servidor.</strong> Para fotos personales, usa solo herramientas que trabajen en tu navegador, como esta.</li>
<li><strong>Usar 100 KB para imprimir.</strong> Es un tamaño de pantalla, no de impresión: si la foto va a imprimirse, conserva el original y entrega ese archivo.</li>
<li><strong>Comprimir una captura de pantalla en vez de la foto original.</strong> Las capturas añaden artefactos y pierden resolución; comprime siempre el archivo original.</li>
<li><strong>Pasar la foto por varios compresores seguidos.</strong> Cada pase JPEG pierde detalle; un solo pase directo desde el original da mejor resultado que tres pases encadenados.</li>
</ul>"""),
],
"faqs": [
("¿Cómo comprimir una imagen a 100 KB?", "Sube tu foto a esta página: la herramienta ajusta automáticamente calidad y dimensiones hasta quedar en 100 KB o menos, y descarga el resultado. No necesitas probar valores a mano ni instalar nada."),
("¿100 KB es suficiente para una foto de perfil?", "Sí, de sobra para pantalla: las fotos de perfil se muestran entre 200 y 800 píxeles de ancho, y una foto de 96 KB a 1650 píxeles se ve nítida a esos tamaños. Solo se queda corta si vas a imprimir."),
("¿Cuál es la diferencia entre comprimir a 100 KB y a 200 KB?", "El presupuesto: con 200 KB la mayoría de fotos caben sin reducir dimensiones, mientras que con 100 KB casi siempre hay que bajar uno o dos pasos de tamaño. Si el formulario admite 200 KB, úsalo; si exige 100 KB, esta página exprime ese límite al máximo."),
("¿Por qué mi foto pesa 4 MB si se ve igual que una de 100 KB?", "Porque la cámara guarda muchos más píxeles de los que muestra la pantalla: una foto de 4032 píxeles de ancho en una pantalla de 800 se ve igual que una reducida, pero pesa 30 veces más. Comprimir elimina justo ese exceso invisible."),
("¿Puedo comprimir un PNG a 100 KB?", "Sí: sube el PNG y la herramienta lo convierte a JPEG para alcanzar el objetivo exacto. Ten en cuenta que el JPEG no guarda transparencia: si tu imagen necesita fondo transparente, usa el compresor general con salida PNG y acepta un tamaño aproximado."),
("¿Mis fotos se suben a algún servidor?", "No. Toda la compresión ocurre en tu navegador. Cierra la pestaña y la foto desaparece: nada se transmite ni se guarda."),
],
"related": [("comprimir-imagen-a-50kb", "Comprimir imagen a 50 KB"), ("comprimir-imagen-a-200kb", "Comprimir imagen a 200 KB"), ("compresor-de-imagenes", "Compresor de imágenes"), ("jpg-a-pdf", "JPG a PDF")],
}

UI_MAP["compress-image-to-100kb"] = [
    ("Choose an image (JPEG, PNG or WebP)", "Elige una imagen (JPEG, PNG o WebP)"),
    ("🎯 100 KB target", "🎯 Objetivo: 100 KB"),
    ("Compressed (≤ 100 KB)", "Comprimida (≤ 100 KB)"),
    ("⬇️ Download 100KB Image", "⬇️ Descargar imagen de 100 KB"),
    ("Compressed size", "Tamaño comprimido"),
    ("Original size", "Tamaño original"),
    ("Dimensions", "Dimensiones"),
    ("Saved", "Ahorrado"),
    ("That file is not an image. Please choose a JPEG, PNG or WebP.", "Ese archivo no es una imagen. Elige un JPEG, PNG o WebP."),
    ("Even the smallest setting couldn\\u2019t reach ", "Ni siquiera el ajuste más bajo alcanzó los "),
    (" KB for this image. Try cropping it tighter or a higher target.", " KB en esta imagen. Recórtala más o prueba un objetivo mayor."),
    ("Compressing to ", "Comprimiendo a "),
    (" KB — this can take a few seconds on large photos…", " KB — puede tardar unos segundos con fotos grandes…"),
    ("Compressed to ", "Comprimida a "),
    (" (target ≤ ", " (objetivo ≤ "),
    (" at quality ", " con calidad "),
    ("Choose an image first.", "Elige primero una imagen."),
]

ES_TOOLS["comprimir-imagen-a-200kb"] = {
"en_slug": "compress-image-to-200kb",
"name": "Comprimir imagen a 200 KB", "h1": "Comprimir imagen a 200 KB",
"title": "Comprimir imagen a 200 KB gratis online | ToolNova",
"desc": "Comprime cualquier foto a 200 KB o menos en un clic: gratis, al instante y sin salir de tu navegador. Ideal para tiendas online, portales de empleo y adjuntos de correo.",
"lead": "Comprime cualquier foto a 200 KB o menos en un clic, gratis y sin que tu imagen salga de tu navegador. Doscientos kilobytes están en un punto ideal: lo bastante pequeños para casi cualquier límite de subida, pero lo bastante grandes para que una foto siga pareciendo una foto.",
"sections": [
("Por qué 200 KB es el punto ideal para fotos de todos los días",
"""<p>Doscientos kilobytes están en un punto medio muy útil: lo bastante pequeños para casi cualquier límite de subida que te encuentres, pero lo bastante grandes para que una foto siga pareciendo una foto. Muchos portales de empleo, formularios de becas y sitios oficiales ponen el tope en 200 KB. Los vendedores online se topan con el mismo número al publicar fotos de producto. Los avatares de foros, las imágenes de blogs y los perfiles de comunidades suelen permitir hasta 200 KB. Y cuando un adjunto de correo o una app de mensajería se atasca con un original de varios megabytes, 200 KB es el tamaño que pasa sin problemas incluso con conexiones lentas.</p>
<p>El inconveniente es que una foto de móvil actual pesa entre 3 y 8 MB, de 15 a 40 veces más que el límite. Un editor de escritorio puede hacerlo, pero exige varios pasos manuales, y la mayoría de compresores gratuitos suben tu foto a su servidor primero. Esta página lo hace en un pase automático, con la mejor calidad que quepa en 200 KB, y tu foto nunca sale de tu dispositivo.</p>"""),
("Cómo funciona la compresión a 200 KB",
"""<ol>
<li>Haz clic en «Elige una imagen» y selecciona cualquier JPEG, PNG o WebP: la compresión a 200 KB empieza en cuanto carga.</li>
<li>La herramienta recorre las calidades JPEG de alta a baja y se queda con la mejor que siga cabiendo en 200 KB.</li>
<li>Solo si con la calidad no basta, reduce las dimensiones por pasos y vuelve a buscar: así, una foto que cabe a resolución completa conserva su resolución completa.</li>
<li>Revisa el resultado — tamaño, dimensiones y vista previa lado a lado — y pulsa «Descargar imagen de 200 KB». Todo en segundos.</li>
</ol>
<p>El formato de salida es JPEG automáticamente, porque el PNG comprime sin pérdida y no puede alcanzar un tamaño exacto de forma fiable. Todo se procesa en tu navegador: nada se sube, se guarda ni lo ve nadie.</p>"""),
("Ejemplo práctico",
"""<div class="example"><p>Tienes una pequeña tienda online y necesitas la foto de un producto en menos de 200 KB para un anuncio. Tu foto de móvil: <strong>4032 × 3024 píxeles y 4,2 MB</strong>.</p>
<p>La herramienta primero prueba el tamaño completo en JPEG: con calidad 88 % queda en unos 620 KB, todavía demasiado grande. Baja la calidad paso a paso y encuentra que con calidad 78 % el archivo queda en <strong>186 KB</strong>: por debajo del límite, a resolución completa de 4032 × 3024, sin reducir ni un píxel. En la página del anuncio, donde la foto se muestra a unos 800 × 800 píxeles, la versión comprimida es visualmente idéntica al original. Tiempo total: unos segundos, sin instalar programas ni crear cuentas.</p>
<p>Esa es la ventaja del objetivo de 200 KB frente al de 50 KB: para la mayoría de fotos, no tienes que renunciar a ningún píxel.</p></div>"""),
("Consejos para la mejor calidad a 200 KB",
"""<ul>
<li><strong>Deja que la herramienta conserve la resolución completa cuando pueda.</strong> La mayoría de fotos de móvil caben en 200 KB solo ajustando la calidad: no reduzcas de antemano a 1000 píxeles «por si acaso», o tirarás detalle que la herramienta habría conservado.</li>
<li><strong>Empieza desde el original, no desde una copia reguardada.</strong> Cada guardado JPEG desecha detalle; comprimir un archivo ya comprimido se ve peor con los mismos 200 KB. Sube siempre la copia más fresca que tengas.</li>
<li><strong>Para fotos de producto, dispara sobre fondo liso.</strong> Los fondos lisos y sin distracciones comprimen mucho mejor que los recargados, así que los mismos 200 KB te compran una calidad visiblemente mayor.</li>
<li><strong>Recorta el espacio muerto antes de subir.</strong> Quitar el fondo vacío deja todo el presupuesto para el producto, y a 200 KB eso se traduce en más nitidez donde importa.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Reducir la foto a mano antes de comprimir.</strong> Es el error más común con 200 KB: la herramienta ya habría conservado la resolución completa, y tu reducción previa es detalle perdido para siempre.</li>
<li><strong>Subir fotos personales a un compresor cualquiera.</strong> Muchos servicios guardan una copia en su servidor. Para fotos de producto con tu marca o personales, usa solo herramientas que trabajen en tu navegador.</li>
<li><strong>Comprimir una foto ya comprimida varias veces.</strong> Cada pase JPEG pierde detalle; parte siempre del original de la cámara.</li>
<li><strong>Usar 200 KB cuando el sitio admite más.</strong> Si el portal acepta 2 MB, no hace falta bajar a 200 KB: guarda el objetivo bajo solo para los límites que lo exigen.</li>
</ul>"""),
],
"faqs": [
("¿Cómo comprimir una imagen a 200 KB?", "Sube tu foto a esta página: la herramienta ajusta automáticamente la calidad (y las dimensiones solo si hace falta) hasta quedar en 200 KB o menos, y descarga el resultado. No necesitas probar valores a mano."),
("¿Una foto de 200 KB se ve igual que la original?", "En pantalla, prácticamente sí: la mayoría de fotos caben en 200 KB sin reducir dimensiones, solo bajando la calidad JPEG a un 75-80 %, un cambio invisible a tamaño de visualización normal. Solo al ampliar mucho se nota alguna diferencia."),
("¿200 KB sirve para subir fotos a una tienda online?", "Sí, es el caso típico: la mayoría de marketplaces y tiendas aceptan 200 KB o más, y a ese tamaño las fotos de producto se ven nítidas en la página de venta sin ralentizar la carga."),
("¿Por qué 200 KB y no 100 KB?", "Porque con 200 KB casi nunca hay que reducir dimensiones, mientras que con 100 KB casi siempre sí. Si el formulario admite 200 KB, úsalo: conservas toda la resolución. Si exige 100 KB o 50 KB, usa la página de ese límite."),
("¿Puedo comprimir varias fotos a 200 KB a la vez?", "Esta herramienta procesa una imagen cada vez, pero sin límite de usos: repite el proceso con cada foto, que tarda solo unos segundos por imagen."),
("¿Mis fotos se suben a algún servidor?", "No. Toda la compresión ocurre en tu navegador. Cierra la pestaña y la foto desaparece: nada se transmite ni se guarda."),
],
"related": [("comprimir-imagen-a-100kb", "Comprimir imagen a 100 KB"), ("comprimir-imagen-a-50kb", "Comprimir imagen a 50 KB"), ("compresor-de-imagenes", "Compresor de imágenes"), ("jpg-a-pdf", "JPG a PDF")],
}

UI_MAP["compress-image-to-200kb"] = [
    ("Choose an image (JPEG, PNG or WebP)", "Elige una imagen (JPEG, PNG o WebP)"),
    ("🎯 200 KB target", "🎯 Objetivo: 200 KB"),
    ("Compressed (≤ 200 KB)", "Comprimida (≤ 200 KB)"),
    ("⬇️ Download 200KB Image", "⬇️ Descargar imagen de 200 KB"),
    ("Compressed size", "Tamaño comprimido"),
    ("Original size", "Tamaño original"),
    ("Dimensions", "Dimensiones"),
    ("Saved", "Ahorrado"),
    ("That file is not an image. Please choose a JPEG, PNG or WebP.", "Ese archivo no es una imagen. Elige un JPEG, PNG o WebP."),
    ("Even the smallest setting couldn\\u2019t reach ", "Ni siquiera el ajuste más bajo alcanzó los "),
    (" KB for this image. Try cropping it tighter or a higher target.", " KB en esta imagen. Recórtala más o prueba un objetivo mayor."),
    ("Compressing to ", "Comprimiendo a "),
    (" KB — this can take a few seconds on large photos…", " KB — puede tardar unos segundos con fotos grandes…"),
    ("Compressed to ", "Comprimida a "),
    (" (target ≤ ", " (objetivo ≤ "),
    (" at quality ", " con calidad "),
    ("Choose an image first.", "Elige primero una imagen."),
]

ES_TOOLS["compresor-de-imagenes"] = {
"en_slug": "image-compressor",
"name": "Compresor de imágenes", "h1": "Compresor de imágenes",
"title": "Compresor de imágenes gratis online | ToolNova",
"desc": "Comprime imágenes gratis sin perder calidad visible: sube un JPEG o PNG, ajusta la calidad, compara antes y después y descarga. Tus archivos nunca salen de tu dispositivo.",
"lead": "Comprime imágenes gratis sin perder calidad visible: sube un JPEG o PNG, ajusta la calidad con un control deslizante, elige el formato de salida y compara el antes y el después antes de descargar. Tus archivos nunca salen de tu dispositivo, así que también sirve para fotos personales.",
"sections": [
("Por qué el tamaño de una imagen importa más de lo que parece",
"""<p>Las cámaras de móvil actuales son maravillosas y enormes. Una sola foto puede pesar entre 4 y 8 MB: en tu teléfono no pasa nada, pero en casi cualquier otro sitio sí. Tarda en subir a una web con conexión lenta, consume los datos móviles de quien la ve, supera el límite de adjuntos de un correo y hace que tus páginas tarden segundos más en cargar, y las páginas lentas pierden visitantes: los estudios de comportamiento web coinciden en que la gente abandona las páginas que tardan más de unos segundos en aparecer.</p>
<p>Comprimir una imagen la vuelve a codificar de forma más eficiente, cambiando una cantidad pequeña (y a menudo invisible) de detalle por un archivo que pesa una fracción. ¿Quién comprime imágenes a diario? Dueños de webs y blogueros que mantienen sus páginas rápidas, vendedores online cuyas fotos deben cumplir límites de tamaño, estudiantes y oficinistas que reducen escaneos para portales con topes estrictos, y cualquiera que se haya topado con un «archivo demasiado grande» en el peor momento. Y como esta herramienta trabaja en local, también es la opción adecuada para fotos personales que no querrías entregar a un servidor desconocido.</p>"""),
("Cómo usar el compresor de imágenes",
"""<ol>
<li>Haz clic en «Elige una imagen» y selecciona un archivo JPEG, PNG o WebP de tu dispositivo.</li>
<li>Ajusta el control de calidad. Empieza en 80 %, el punto ideal para la mayoría de fotos: el tamaño cae en picado y la diferencia cuesta verla.</li>
<li>Elige el formato de salida. JPEG es el más pequeño para fotos; WebP es aún más pequeño y lo aceptan todos los navegadores modernos; PNG conserva el fondo transparente.</li>
<li>Compara las vistas previas del original y del comprimido con sus tamaños, y pulsa «Descargar imagen comprimida».</li>
<li>¿Necesitas un tamaño exacto? Usa los botones de 20, 50, 100 o 200 KB: la herramienta buscará la mejor calidad que quepa en ese objetivo.</li>
</ol>
<p>Puedes comprimir tantas imágenes como quieras, de una en una, gratis.</p>"""),
("Ejemplo práctico",
"""<div class="example"><p>Has fotografiado un producto para tu tienda online: una foto de móvil de <strong>4032 × 3024 píxeles y 4,6 MB</strong>.</p>
<p>Con la calidad por defecto del 80 % y guardada como JPEG, vuelve en unos <strong>620 KB: una reducción del 87 %</strong>. A tamaño normal de visualización en la página de producto, puestas lado a lado, costaría distinguirlas. Baja el control al 60 % y el archivo cae a unos 380 KB, todavía perfectamente presentable para un anuncio web. Esa diferencia es que tu página cargue en menos de un segundo en vez de en cuatro: en el teléfono de un cliente, con señal irregular, eso es la diferencia entre una venta y un abandono.</p></div>"""),
("Consejos para grandes resultados",
"""<ul>
<li><strong>Empieza en 80 % y experimenta.</strong> Para la mayoría de fotos, entre 75 % y 85 % es donde el ahorro de tamaño es enorme y la pérdida de calidad mínima. Baja más para miniaturas y sube más para imágenes que la gente vaya a ampliar.</li>
<li><strong>Elige el formato según la imagen.</strong> Fotografías: JPEG o WebP. Logos, capturas de pantalla y cualquier cosa con transparencia o texto nítido: PNG, pero espera un archivo mayor.</li>
<li><strong>Conserva el original.</strong> La compresión no tiene vuelta atrás: el detalle desechado no vuelve. Guarda la copia comprimida con otro nombre y deja intacto el archivo maestro.</li>
<li><strong>Comprime para el tamaño de visualización.</strong> Una foto de 4000 píxeles de ancho mostrada en un hueco de 800 es peso desperdiciado antes incluso de comprimir. Si tu plataforma te deja cambiar el tamaño, haz las dos cosas.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Comprimir un archivo ya comprimido una y otra vez.</strong> Cada pase JPEG pierde detalle. Parte siempre del original de la cámara, no de la copia que ya pasó por WhatsApp o por otro compresor.</li>
<li><strong>Guardar una foto como PNG «para no perder calidad».</strong> Para fotografías, el PNG pesa varias veces más que el JPEG sin verse mejor; reserva el PNG para logos, capturas y transparencias.</li>
<li><strong>Bajar la calidad al mínimo para ahorrar unos kilobytes más.</strong> Por debajo del 50 %, los artefactos ya se ven a simple vista; el ahorro extra rara vez compensa.</li>
<li><strong>Subir fotos personales a un compresor desconocido.</strong> Si la foto es privada, usa solo herramientas que trabajen en tu navegador, como esta.</li>
</ul>"""),
],
"faqs": [
("¿Cómo comprimir una imagen sin perder calidad?", "Usa calidad 80 % en JPEG o WebP: el archivo se reduce alrededor de un 85 % y la diferencia es prácticamente invisible a tamaño normal de pantalla. La «pérdida» existe técnicamente, pero el ojo no la percibe en ese rango."),
("¿Qué formato elijo: JPEG, PNG o WebP?", "JPEG para fotos cuando buscas el menor tamaño compatible con todo. WebP si quieres archivos aún más pequeños y tu público usa navegadores modernos. PNG solo para logos, capturas de pantalla o imágenes con transparencia, porque para fotos pesa mucho más."),
("¿Cuál es la mejor calidad para comprimir fotos para una web?", "Entre 75 % y 85 %. Por debajo de 70 % empiezan a verse artefactos en cielos y degradados; por encima de 90 % el archivo crece mucho sin mejora visible."),
("¿Cómo comprimir una imagen a un tamaño exacto, como 100 KB?", "Usa los botones de tamaño exacto (20, 50, 100 o 200 KB) de esta misma herramienta: buscará automáticamente la mejor calidad que quepa en ese objetivo. También tienes páginas dedicadas para cada tamaño."),
("¿Mis imágenes se suben a algún servidor?", "No. Toda la compresión ocurre en tu navegador. Cierra la pestaña y la imagen desaparece: nada se transmite ni se guarda."),
("¿Puedo comprimir varias imágenes a la vez?", "Esta herramienta procesa una imagen cada vez, sin límite de usos. Para lotes grandes, repite el proceso foto a foto: cada una tarda solo unos segundos."),
],
"related": [("comprimir-imagen-a-100kb", "Comprimir imagen a 100 KB"), ("comprimir-imagen-a-200kb", "Comprimir imagen a 200 KB"), ("jpg-a-pdf", "JPG a PDF"), ("imagen-a-base64", "Imagen a Base64")],
}

UI_MAP["image-compressor"] = [
    ("Choose an image (JPEG, PNG or WebP)", "Elige una imagen (JPEG, PNG o WebP)"),
    ("Compress to an exact size", "Comprimir a un tamaño exacto"),
    ("JPEG (smallest for photos)", "JPEG (el más pequeño para fotos)"),
    ("PNG (keeps transparency look)", "PNG (conserva la transparencia)"),
    ("WebP (modern, very small)", "WebP (moderno, muy pequeño)"),
    ("⬇️ Download Compressed Image", "⬇️ Descargar imagen comprimida"),
    ("Compressed size", "Tamaño comprimido"),
    ("Original size", "Tamaño original"),
    ("Dimensions", "Dimensiones"),
    ("Output format", "Formato de salida"),
    ("Quality: ", "Calidad: "),
    ("Saved", "Ahorrado"),
    ("That file is not an image. Please choose a JPEG, PNG or WebP.", "Ese archivo no es una imagen. Elige un JPEG, PNG o WebP."),
    ("Choose an image first, then pick a target size.", "Elige primero una imagen y luego un tamaño objetivo."),
    ("Even the smallest setting couldn\\u2019t reach ", "Ni siquiera el ajuste más bajo alcanzó los "),
    (" KB for this image. Try a photo with fewer pixels or a higher target.", " KB en esta imagen. Prueba con una foto de menos píxeles o un objetivo mayor."),
    ("Compressing to ", "Comprimiendo a "),
    (" KB — this can take a few seconds on large photos…", " KB — puede tardar unos segundos con fotos grandes…"),
    ("Compressed to ", "Comprimida a "),
    (" (target ≤ ", " (objetivo ≤ "),
    (" at quality ", " con calidad "),
    (" px. JPEG keeps photos this small; PNG can\\u2019t hit exact targets.", " px. El JPEG logra estos tamaños en fotos; el PNG no puede alcanzar objetivos exactos."),
    ("Compressed", "Comprimida"),
]

ES_TOOLS["jpg-a-pdf"] = {
"en_slug": "jpg-to-pdf",
"name": "JPG a PDF", "h1": "JPG a PDF",
"title": "Convertir JPG a PDF gratis online | ToolNova",
"desc": "Convierte imágenes JPG a PDF gratis: combina varias fotos en un solo PDF, en A4 o a tamaño original, en segundos. Todo en tu navegador, sin registro ni subidas.",
"lead": "Convierte imágenes JPG a PDF gratis: combina varias fotos en un solo documento, en A4 o a tamaño original, en segundos. Todo se monta en tu navegador, así que tus fotos de identidad y certificados nunca salen de tu dispositivo.",
"sections": [
("Por qué convertir JPG a PDF",
"""<p>Las fotos son fáciles de tomar pero incómodas de entregar. Los portales de solicitudes, empleadores, universidades y oficinas públicas casi siempre piden un solo archivo PDF, no una carpeta de fotos sueltas. Un PDF mantiene tus páginas en orden, se abre igual en cualquier dispositivo, se imprime limpio y no lo puede reordenar por accidente una app de galería. Los documentos escaneados — carnets de identidad, certificados, formularios firmados, recibos — se convierten en un único archivo con aspecto profesional en vez de cinco adjuntos separados.</p>
<p>El problema de la mayoría de conversores «gratis»: suben tus documentos al servidor de otra persona antes de convertirlos. Esta página nunca lo hace. El PDF se arma en tu propio dispositivo, así que tus fotos de identidad y certificados se quedan en privado.</p>"""),
("Cómo funciona la conversión de JPG a PDF aquí",
"""<ol>
<li>Haz clic en «Elige imágenes» y selecciona una o varias fotos, desde la galería de tu teléfono o desde tu ordenador. Se aceptan JPG, PNG y WebP.</li>
<li>Reordénalas con las flechas ↑ y ↓ para que la página 1 quede primera. Quita con ✕ cualquier foto que no quieras.</li>
<li>Elige el tamaño de página: A4 vertical es el estándar para documentos; «Tamaño original» conserva las dimensiones propias de cada foto.</li>
<li>Pulsa «Descargar PDF»: cada imagen se convierte en una página, ajustada dentro de la página con un pequeño margen, y el archivo se descarga al instante.</li>
</ol>
<p>Las imágenes se vuelven a codificar como JPEG dentro del PDF con alta calidad (92 %). Las subidas en PNG y WebP se convierten automáticamente, con fondo blanco detrás de cualquier transparencia.</p>"""),
("Ejemplo práctico",
"""<div class="example"><p>Has fotografiado las dos caras de tu carnet de identidad y un formulario firmado — tres fotos: <em>frente.jpg</em> (2,1 MB), <em>reverso.jpg</em> (1,9 MB) y <em>formulario.jpg</em> (3,4 MB) — y el portal de solicitud quiere un solo PDF.</p>
<p>Sube las tres, comprueba el orden (frente, reverso, formulario), deja el tamaño de página en A4 vertical y descarga. El resultado: <strong>un PDF de 3 páginas</strong>, cada foto ajustada a una página A4, de unos 5-6 MB en total, listo para adjuntar. Tiempo total: menos de un minuto, sin instalar programas, sin crear cuentas, y tus fotos de identidad nunca salieron de tu teléfono.</p></div>"""),
("Consejos para un PDF limpio",
"""<ul>
<li><strong>Fotografía los documentos planos y con buena luz.</strong> Una foto torcida y con sombras sigue torcida y con sombras dentro del PDF: volver a tomarla vale más que cualquier arreglo.</li>
<li><strong>Ordena las páginas antes de descargar.</strong> Los portales leen primero la página 1: un formulario antes de su carnet se ve descuidado. Usa las flechas para revisar la secuencia.</li>
<li><strong>Adapta el tamaño de página al portal.</strong> La mayoría de formularios esperan A4. Si un portal especifica Carta (frecuente en solicitudes de EE. UU.), elige Carta EE. UU. en su lugar.</li>
<li><strong>Si el PDF queda demasiado grande, comprime primero.</strong> Si un portal limita las subidas a 5 MB, reduce tus fotos con el compresor de imágenes antes de convertir: el PDF se reducirá con ellas.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Subir documentos de identidad a conversores desconocidos.</strong> Muchos conversores guardan una copia en su servidor. Para documentos personales, usa solo herramientas que conviertan en tu navegador, como esta.</li>
<li><strong>Hacer una captura de pantalla de una foto para «crear un PDF».</strong> Las capturas pierden resolución y añaden artefactos de pantalla. Convierte el archivo de foto original.</li>
<li><strong>Enviar un PDF por foto.</strong> Los portales que piden «un archivo» quieren decir un archivo: combina todo en un solo PDF antes de subirlo.</li>
<li><strong>Olvidar el orden de las páginas.</strong> Las galerías ordenan por fecha, no por lógica. Revisa siempre la secuencia con las flechas antes de descargar.</li>
</ul>"""),
],
"faqs": [
("¿Cómo convertir varias fotos JPG en un solo PDF?", "Sube todas las fotos a esta página, ordénalas con las flechas ↑ y ↓, elige el tamaño de página y pulsa «Descargar PDF»: cada foto se convierte en una página del mismo documento, en el orden que elegiste."),
("¿Puedo convertir PNG o WebP a PDF, o solo JPG?", "También PNG y WebP: la herramienta los convierte automáticamente a JPEG dentro del PDF, con fondo blanco detrás de cualquier transparencia."),
("¿Qué tamaño de página debo elegir: A4 o tamaño original?", "A4 vertical para casi todos los formularios y solicitudes: es el estándar que esperan los portales. «Tamaño original» solo si necesitas conservar las dimensiones exactas de cada foto, por ejemplo para imprimirlas tal cual."),
("¿El PDF tiene límite de páginas o de tamaño?", "No hay un límite fijado, pero los PDF muy grandes (decenas de fotos de varios megabytes) pueden tardar o superar el límite del portal. Si tu PDF pesa demasiado, comprime las fotos antes de convertir."),
("¿Mis documentos se suben a algún servidor?", "No. El PDF se arma por completo en tu navegador. Cierra la pestaña y tus fotos desaparecen: nada se transmite ni se guarda."),
("¿El PDF resultante se puede imprimir bien?", "Sí: cada foto queda centrada en su página con un margen, así que al imprimir en A4 sale limpia y sin recortes. Si el portal pide Carta en vez de A4, elige ese tamaño antes de descargar."),
],
"related": [("compresor-de-imagenes", "Compresor de imágenes"), ("comprimir-imagen-a-200kb", "Comprimir imagen a 200 KB"), ("imagen-a-base64", "Imagen a Base64"), ("base64-a-imagen", "Base64 a imagen")],
}

ES_TOOLS["png-a-jpg"] = {
"en_slug": "png-to-jpg",
"name": "PNG a JPG", "h1": "PNG a JPG",
"title": "Convertir PNG a JPG gratis online | ToolNova",
"desc": "Convierte PNG a JPG gratis: archivos más pequeños para las fotos, control de calidad y fondo para transparencias. En tu navegador, sin registro ni subidas.",
"lead": "Convierte imágenes PNG a JPG en segundos: archivos más pequeños para las fotos, un control de calidad y un fondo para las zonas transparentes. Gratis, al instante, <strong>100 % local en tu navegador · sin registro</strong>. Perfecto para fotos demasiado grandes para enviar por correo, subir a un portal o adjuntar como PNG.",
"sections": [
("Por qué convertir PNG a JPG",
"""<p>El PNG es un formato maravilloso: sin pérdida y el único habitual que admite transparencia. También es un derroche para las fotos. El PNG guarda cada píxel tal cual, así que una foto llena de pequeñas variaciones de color se dispara: una foto de 1920 × 1080 guardada como PNG pesa unos 2,99 MB, mientras que la misma foto como JPG con calidad 90 pesa unos 922 KB. Esa es la diferencia entre un adjunto que rebota y uno que se envía, entre una subida que falla por el límite de tamaño y una que pasa, y entre una página web que carga lenta y una que se siente instantánea.</p>
<p>El JPG también es el formato que acepta todo el mundo. Algunos portales antiguos, clientes de correo e impresoras se llevan mal con el PNG o no lo admiten; el JPG funciona en todas partes, en cualquier dispositivo fabricado en los últimos veinte años. Y como la conversión aquí se hace por completo en tu navegador, tus fotos nunca salen de tu dispositivo, a diferencia de los sitios de conversión «gratis» que suben tus imágenes a sus servidores primero.</p>"""),
("Cómo funciona la conversión de PNG a JPG aquí",
"""<ol>
<li>Haz clic en «Elige imágenes PNG» y selecciona una o varias fotos, desde la galería de tu teléfono o desde tu ordenador.</li>
<li>Ajusta la calidad JPG. El 90 es el valor por defecto: para las fotos se ve igual que el original con un tercio del tamaño. Baja al 80 para subidas web en las que cada kilobyte cuenta.</li>
<li>Elige un color de fondo para las zonas transparentes. El JPG no puede guardar la transparencia, así que los píxeles transparentes se vuelven sólidos: blanco por defecto, o negro, o cualquier color personalizado.</li>
<li>Descarga cada JPG desde su fila, o pulsa «Descargar todos los JPG» para guardarlos todos a la vez. Cada archivo conserva su nombre original, con la extensión cambiada a .jpg.</li>
</ol>
<p>Por dentro, la imagen se dibuja en un lienzo, se pinta el fondo detrás de los píxeles transparentes y el lienzo se vuelve a codificar como JPEG con la calidad que elegiste. No se sube nada a ningún sitio.</p>"""),
("Un ejemplo resuelto",
"""<div class="example"><p>Tomaste una foto de 1920 × 1080 y la guardaste como PNG: <strong>2,99 MB</strong>. El portal de empleo al que te presentas limita los adjuntos a 1 MB, así que el PNG no se sube.</p>
<p>Abre esta página, sube el PNG, deja la calidad en 90 y descarga. El resultado: <strong>un JPG de unos 922 KB</strong>, aproximadamente un tercio del tamaño, un ahorro de alrededor del 70 %, y a una distancia normal de visión se ve idéntico al original. Baja la calidad al 80 y cae a unos 659 KB, aún lo bastante nítido para cualquier pantalla. Los 2,99 MB del PNG guardaban sobre todo ruido de color que tu ojo no puede ver; el JPG lo desecha y se queda con la foto.</p></div>"""),
("Cuando el JPG sale más grande: conserva el PNG",
"""<p>Convertir no siempre es una victoria. El JPG está hecho para fotos; para gráficos planos es peor que inútil: el archivo sale más grande <em>y</em> más feo. Medimos cuatro casos reales con calidad 90:</p>
<table class="legal">
<tr><th>Imagen</th><th>Como PNG</th><th>Como JPG (calidad 90)</th><th>Veredicto</th></tr>
<tr><td>Foto, 1920 × 1080</td><td>2,99 MB</td><td>922 KB</td><td>Convertir: 70 % más pequeño</td></tr>
<tr><td>Captura de pantalla detallada, 1280 × 720</td><td>6,0 KB</td><td>151 KB</td><td>Conservar el PNG: el JPG es 25 veces más grande</td></tr>
<tr><td>Banner plano, 240 × 120</td><td>433 bytes</td><td>2.719 bytes</td><td>Conservar el PNG: el JPG es 6 veces más grande</td></tr>
<tr><td>Logotipo con transparencia, 800 × 800</td><td>6,0 KB</td><td>25,7 KB</td><td>Conservar el PNG: más grande, y se pierde la transparencia</td></tr>
</table>
<p>La regla práctica: <strong>fotos → JPG, gráficos → PNG</strong>. Las capturas de pantalla, los iconos, los logotipos, los gráficos y cualquier cosa con texto o bordes duros pertenecen al PNG. Las fotos, las tomas de cámara y cualquier cosa con degradados suaves y detalle fino pertenecen al JPG.</p>"""),
("Consejos para el mejor JPG",
"""<ul>
<li><strong>Deja la calidad en 90 para las fotos.</strong> Es el punto ideal: visualmente idéntica al original con aproximadamente un tercio del tamaño del PNG. Baja al 80 solo cuando un portal imponga un límite de tamaño estricto.</li>
<li><strong>Iguala el fondo con el lugar donde vivirá el JPG.</strong> Un logotipo con transparencia convertido sobre fondo blanco se ve bien en una página blanca, y muestra una caja blanca sobre una oscura. Elige el color personalizado que coincida con el destino.</li>
<li><strong>Cambia el tamaño antes de convertir si la imagen es enorme.</strong> Una foto de 4000 píxeles de ancho no necesita tener 4000 píxeles de ancho para un formulario web. Redúcela primero con el compresor de imágenes y luego conviértela: el JPG se reduce con ella.</li>
<li><strong>Guarda el PNG original.</strong> El JPG desecha detalle cada vez que se guarda. Convierte una copia y guarda el PNG como archivo maestro: siempre puedes hacer un JPG nuevo a partir de él, pero nunca podrás recuperar el detalle perdido de un JPG.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Convertir gráficos planos a JPG.</strong> Una captura de pantalla o un logotipo convertido a JPG sale más grande <em>y</em> borroso en los bordes. Mira la tabla de arriba: si la imagen es sobre todo de color plano, déjala en PNG.</li>
<li><strong>Convertir de un lado a otro.</strong> PNG → JPG → PNG no restaura el original: el paso por JPG ya desechó detalle, y el PNG nuevo solo guarda la versión dañada sin pérdida. Convierte una sola vez, desde el original.</li>
<li><strong>Olvidar el color de fondo.</strong> Un logotipo transparente convertido con el fondo blanco por defecto conserva una caja blanca al colocarlo sobre una página de color. Ajusta el fondo al destino antes de descargar.</li>
<li><strong>Subir fotos personales a sitios de conversión al azar.</strong> Muchos conversores guardan una copia en su servidor. Para fotos personales, usa solo una herramienta que convierta localmente en tu navegador, como esta.</li>
</ul>"""),
],
"faqs": [
("¿Cómo convierto un PNG a JPG?", "Sube tus imágenes PNG aquí arriba, elige una calidad (90 es el valor por defecto y se ve idéntico al original en las fotos), elige un color de fondo para las zonas transparentes y pulsa Descargar JPG. Cada imagen se descarga como su propio archivo JPG, y la conversión ocurre por completo en tu navegador."),
("¿Convertir PNG a JPG reduce el tamaño del archivo?", "Para las fotos, sí, normalmente mucho. Una foto de 1920 × 1080 que pesa 2,99 MB como PNG se convierte en unos 922 KB como JPG con calidad 90, aproximadamente un 70 % más pequeña. Para gráficos planos, capturas de pantalla y logotipos ocurre lo contrario: una captura detallada que pesa 6,0 KB como PNG se convierte en unos 151 KB como JPG, así que consérvala como PNG."),
("¿Qué pasa con la transparencia al convertir PNG a JPG?", "El JPG no tiene transparencia, así que cada píxel transparente tiene que convertirse en un color sólido. Esta herramienta rellena las zonas transparentes con el color de fondo que elijas: blanco por defecto, o negro, o cualquier color personalizado. Elige un color que coincida con la página o el documento donde se usará el JPG, o los bordes de un logotipo pueden mostrar un halo visible."),
("¿Puedo convertir PNG a JPG en el móvil?", "Sí: esta página funciona igual en los teléfonos. Ábrela en el navegador de tu móvil, toca Elige imágenes PNG, elige fotos de tu galería y descarga los JPG. No hace falta instalar ninguna app ni crear una cuenta."),
("¿PNG o JPG tiene mejor calidad?", "El PNG no tiene pérdida, así que conserva cada píxel tal cual; el JPG tiene pérdida, así que desecha detalle que tu ojo apenas nota. Para una foto con calidad 90 la diferencia es invisible en una visualización normal, y el JPG pesa un tercio. Para texto, dibujos de líneas y bordes duros, el PNG sigue siendo visiblemente más limpio porque el JPG difumina los bordes duros."),
("¿Puedo convertir varios archivos PNG a JPG a la vez?", "Sí: selecciona tantos archivos PNG como quieras y cada uno se convierte por turnos. Usa Descargar todos los JPG para guardar todos los archivos convertidos, o descárgalos uno a uno desde cada fila."),
("¿Mis imágenes se suben a algún servidor al convertirlas?", "No. La conversión se ejecuta dentro de tu navegador, en tu propio dispositivo, usando el elemento canvas. Tus imágenes nunca salen de tu máquina, lo que hace que sea seguro para fotos personales, capturas de pantalla y documentos."),
],
"related": [("compresor-de-imagenes", "Compresor de imágenes"), ("jpg-a-pdf", "JPG a PDF"), ("imagen-a-base64", "Imagen a Base64"), ("base64-a-imagen", "Base64 a imagen")],
}

ES_TOOLS["jpg-a-png"] = {
"en_slug": "jpg-to-png",
"name": "JPG a PNG", "h1": "JPG a PNG",
"title": "Convertir JPG a PNG gratis online | ToolNova",
"desc": "Convierte JPG a PNG gratis en tu navegador: una copia sin pérdida para editar y para subidas que solo aceptan PNG. Sin registro ni subidas.",
"lead": "Convierte imágenes JPG a PNG en segundos: una copia sin pérdida para editar y para subidas que solo aceptan PNG. Gratis, al instante, <strong>100 % local en tu navegador · sin registro</strong>. Advertencia honesta: el PNG será más grande, y no puede devolver el detalle que el JPG ya perdió.",
"sections": [
("Por qué convertir JPG a PNG",
"""<p>El JPG es el formato de las fotos porque es pequeño, y es pequeño porque desecha detalle. Cada vez que se guarda un JPG, el codificador descarta detalle fino que tu ojo apenas nota, y ese detalle se pierde para siempre. Vuelve a guardar el mismo JPG y se pierde un poco más. Tras varias rondas de edición y guardado, el daño se ve: bloques en los cielos lisos, manchas alrededor del texto, bandas en los degradados.</p>
<p>El PNG es el trato opuesto. No tiene pérdida: cada píxel se guarda tal cual, y volver a guardar un PNG no pierde nada. Eso lo convierte en el <strong>formato maestro para editar</strong>: convierte una vez, y luego edita y guarda el PNG tantas veces como quieras sin más daño. El PNG es también el formato que exigen algunas herramientas: ciertas apps de diseño, servicios de impresión, creadores de pegatinas y portales de subida aceptan PNG y rechazan el JPG, sea cual sea la imagen. Y como la conversión aquí se hace por completo en tu navegador, tus fotos nunca salen de tu dispositivo, a diferencia de los sitios de conversión «gratis» que suben tus imágenes a sus servidores primero.</p>"""),
("Cómo funciona la conversión de JPG a PNG aquí",
"""<ol>
<li>Haz clic en «Elige imágenes JPG» y selecciona una o varias, desde la galería de tu teléfono o desde tu ordenador.</li>
<li>Cada JPG se decodifica y se dibuja en un lienzo, y luego se vuelve a codificar como PNG. No hay control de calidad porque el PNG no tiene pérdida: lo que sale es exactamente lo que entró, píxel a píxel.</li>
<li>Descarga cada PNG desde su fila, o pulsa «Descargar todos los PNG» para guardarlos todos a la vez. Cada archivo conserva su nombre original, con la extensión cambiada a .png.</li>
</ol>
<p>Una advertencia honesta, que se muestra en cada fila: el PNG será más grande que el JPG, a menudo más de diez veces más grande. No es un error: es lo que significa «sin pérdida». Convierte solo cuando necesites de verdad un PNG.</p>"""),
("Un ejemplo resuelto",
"""<div class="example"><p>Tienes una foto de 1920 × 1080 guardada como JPG con calidad 90: <strong>199,3 KB</strong>. Una herramienta de diseño que necesitas usar solo acepta subidas en PNG, así que el JPG no entra.</p>
<p>Abre esta página, sube el JPG y descarga el PNG. El resultado: <strong>un PNG de 3,55 MB</strong>, unas 18 veces el tamaño del JPG (medido con esta herramienta en el navegador). Se ve idéntico al JPG, porque <em>es</em> los píxeles del JPG guardados tal cual. Ahora puedes editar ese PNG — recortarlo, añadir texto, guardarlo diez veces — y cada guardado es perfecto, porque el PNG nunca desecha nada. Cuando termines la edición, exporta un JPG nuevo para la web y el archivo vuelve a ser pequeño. El PNG fue el paso intermedio seguro, no el destino final.</p></div>"""),
("Qué le pasa de verdad al tamaño del archivo",
"""<p>Medimos cuatro conversiones con esta misma herramienta en el navegador: JPG guardados con calidad 90, decodificados y vueltos a codificar como PNG por el codificador canvas de tu navegador:</p>
<table class="legal">
<tr><th>Imagen</th><th>Como JPG (calidad 90)</th><th>Como PNG</th><th>Veredicto</th></tr>
<tr><td>Foto, 1920 × 1080</td><td>199,3 KB</td><td>3,55 MB</td><td>El PNG es unas 18 veces más grande: convierte solo si necesitas PNG</td></tr>
<tr><td>Captura de pantalla detallada, 1280 × 720</td><td>105,8 KB</td><td>1,28 MB</td><td>El PNG es unas 12 veces más grande: el desenfoque del JPG queda dentro</td></tr>
<tr><td>Banner plano, 240 × 120</td><td>2,8 KB</td><td>45,0 KB</td><td>El PNG es unas 16 veces más grande</td></tr>
<tr><td>Logotipo, 800 × 800</td><td>26,3 KB</td><td>883,2 KB</td><td>El PNG es unas 34 veces más grande</td></tr>
</table>
<p>Fíjate en el patrón: el PNG es más grande en todos los casos, incluso en los gráficos planos, porque el PNG debe guardar tal cual los artefactos de compresión del JPG, y esos artefactos son ruido que el PNG no puede comprimir. Un PNG hecho a partir de un original limpio es diminuto (ese mismo logotipo como PNG nativo pesa solo 6,3 KB); un PNG hecho a partir de un JPG carga con el daño del JPG. La conversión conserva la calidad, nunca la mejora.</p>
<p>Una nota honesta sobre estos números: son lo que esta herramienta en el navegador produce de verdad. El codificador PNG integrado del navegador es mucho menos eficiente que el de una app de escritorio, así que la misma conversión en software de escritorio daría normalmente un PNG más pequeño. Si te importa el PNG más pequeño posible, usa una app de escritorio; si solo necesitas un PNG válido rápido y privado, esta página lo hace sin subir tu foto.</p>"""),
("Consejos para el mejor PNG",
"""<ul>
<li><strong>Empieza por el JPG de mayor calidad que tengas.</strong> Un JPG guardado con calidad 95 lleva más detalle que uno guardado con 70, y el PNG conserva el que le des. Si aún tienes la foto original o una copia menos comprimida, convierte esa.</li>
<li><strong>Usa el PNG como archivo maestro de edición, no como archivo final.</strong> Edita el PNG y guárdalo tantas veces como quieras: nunca se degrada. Cuando el trabajo esté terminado, exporta un JPG para compartir, enviar por correo o publicar en la web, donde el tamaño pequeño importa.</li>
<li><strong>Convierte solo la copia que necesites.</strong> Si un portal exige PNG, convierte solo esa imagen. Guarda el JPG como tu original compacto: no hay razón para almacenar un PNG de 3,55 MB cuando un JPG de 199,3 KB contiene la misma foto.</li>
<li><strong>¿Necesitas un archivo más pequeño?</strong> Ese es el trabajo opuesto: usa nuestro compresor de imágenes o el conversor de PNG a JPG, que reducen los archivos eligiendo el formato adecuado para cada imagen.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Convertir para «mejorar» la calidad.</strong> JPG a PNG no puede añadir detalle, afinar bordes ni quitar desenfoque. Congela el JPG tal cual es. Si el JPG se ve mal, el PNG se verá exactamente igual de mal, solo que más grande.</li>
<li><strong>Convertir de un lado a otro.</strong> JPG → PNG → JPG no restaura el original: el primer paso por JPG ya desechó detalle, y el PNG solo guarda la versión dañada sin pérdida. Convierte una sola vez, desde la mejor copia que tengas.</li>
<li><strong>Convertir para ahorrar espacio.</strong> Eso es al revés: el PNG es más grande que el JPG para la misma imagen, casi siempre. Si el problema es el tamaño, convierte PNG a JPG o comprime la imagen.</li>
<li><strong>Subir fotos personales a sitios de conversión al azar.</strong> Muchos conversores guardan una copia en su servidor. Para fotos personales, usa solo una herramienta que convierta localmente en tu navegador, como esta.</li>
</ul>"""),
],
"faqs": [
("¿Cómo convierto un JPG a PNG?", "Sube tus imágenes JPG aquí arriba y cada una se convierte por turnos. Pulsa Descargar PNG en una fila para guardar ese archivo, o Descargar todos los PNG para guardarlos todos a la vez. La conversión ocurre por completo en tu navegador: el JPG se dibuja en un lienzo y se vuelve a codificar como PNG, sin subir nada a ningún sitio."),
("¿Convertir JPG a PNG reduce el tamaño del archivo?", "No: casi siempre ocurre lo contrario. Una foto de 1920 × 1080 que pesa 199,3 KB como JPG se convierte aquí en un PNG de 3,55 MB, unas 18 veces más grande. El PNG guarda cada píxel tal cual, incluidos los artefactos de compresión del JPEG, así que el PNG tiene que ser más grande. Convierte a PNG porque necesitas el formato PNG, nunca para ahorrar espacio."),
("¿Convertir JPG a PNG mejora la calidad?", "No. El PNG no tiene pérdida, así que conserva exactamente lo que hay en el JPG, pero no puede recuperar el detalle que el JPG ya desechó al comprimirse. Un JPG borroso o con bloques se queda exactamente igual de borroso o con bloques como PNG; la conversión solo evita que se pierda más."),
("¿Por qué convertir JPG a PNG?", "Tres razones reales: algunas herramientas, servicios de impresión y portales de subida solo aceptan PNG; el PNG es el formato maestro adecuado para editar, porque volver a guardar un PNG no pierde nada mientras que cada guardado de un JPG desecha un poco más de detalle; y algunos flujos de trabajo (pegatinas, superposiciones, archivos de diseño) son solo PNG aunque la imagen en sí no tenga transparencia."),
("¿Puedo convertir JPG a PNG en el móvil?", "Sí: esta página funciona igual en los teléfonos. Ábrela en el navegador de tu móvil, toca Elige imágenes JPG, elige fotos de tu galería y descarga los PNG. No hace falta instalar ninguna app ni crear una cuenta."),
("¿Puedo convertir varios archivos JPG a PNG a la vez?", "Sí: selecciona tantos archivos JPG como quieras y cada uno se convierte por turnos. Usa Descargar todos los PNG para guardar todos los archivos convertidos, o descárgalos uno a uno desde cada fila."),
("¿Mis imágenes se suben a algún servidor al convertirlas?", "No. La conversión se ejecuta dentro de tu navegador, en tu propio dispositivo, usando el elemento canvas. Tus imágenes nunca salen de tu máquina, lo que hace que sea seguro para fotos personales, capturas de pantalla y documentos."),
],
"related": [("compresor-de-imagenes", "Compresor de imágenes"), ("png-a-jpg", "PNG a JPG"), ("jpg-a-pdf", "JPG a PDF"), ("imagen-a-base64", "Imagen a Base64"), ("webp-a-png", "WebP a PNG")],
}

ES_TOOLS["jpg-a-webp"] = {
"en_slug": "jpg-to-webp",
"name": "JPG a WebP", "h1": "JPG a WebP",
"title": "Convertir JPG a WebP gratis online | ToolNova",
"desc": "Convierte JPG a WebP gratis en tu navegador: archivos mucho más pequeños con la misma calidad y control de calidad. Sin registro ni subidas.",
"lead": "Convierte imágenes JPG a WebP en segundos: archivos mucho más pequeños que se ven igual, para webs más rápidas y subidas más ligeras. Gratis, al instante, <strong>100 % local en tu navegador · sin registro</strong>. Elige una calidad, convierte una imagen o un lote entero.",
"sections": [
("Por qué convertir JPG a WebP",
"""<p>WebP es el formato moderno de Google, creado para hacer el trabajo del JPG con menos bytes. Usa una compresión más lista — predice mejor lo que debería valer cada píxel, así que hay que guardar menos datos — y el propio estudio de WebP de Google encontró archivos WebP con pérdida <strong>un 25–34 % más pequeños que los JPEG comparables con la misma calidad</strong>. Nuestra propia prueba, más abajo, lo hizo aún mejor con una foto real: alrededor de un 80 % más pequeña. Por eso WebP es hoy el formato de imagen por defecto en YouTube, Google Play y Facebook, y por eso todos los navegadores modernos lo admiten desde 2020.</p>
<p>Los archivos más pequeños no son solo más ordenados: son más rápidos. Una página llena de imágenes WebP carga antes, puntúa mejor en las Core Web Vitals de Google y gasta menos datos móviles de tus visitas. Las subidas que antes fallaban por el límite de tamaño pasan, los correos con fotos adjuntas se envían en vez de rebotar, y una galería entera ocupa una fracción del espacio. Y como la conversión aquí se hace por completo en tu navegador, tus fotos nunca salen de tu dispositivo, a diferencia de los sitios de conversión «gratis» que suben tus imágenes a sus servidores primero.</p>"""),
("Cómo funciona la conversión de JPG a WebP aquí",
"""<ol>
<li>Haz clic en «Elige imágenes JPG» y selecciona una o varias, desde la galería de tu teléfono o desde tu ordenador.</li>
<li>Elige una calidad WebP. 80 es el valor por defecto: archivos pequeños sin diferencia visible respecto al JPG original. Baja a 75 para los archivos web más pequeños, o sube a 90 o más para fotos que vayas a imprimir.</li>
<li>Cada JPG se decodifica y se dibuja en un lienzo, y luego se vuelve a codificar como WebP con la calidad que elegiste. Descarga cada WebP desde su fila, o pulsa «Descargar todos los WebP» para guardarlos todos a la vez. Cada archivo conserva su nombre original, con la extensión cambiada a .webp.</li>
</ol>
<p>Al mover el control de calidad, cada imagen se vuelve a codificar desde el JPG original, nunca desde un WebP anterior: puedes probar 90, luego 75, luego 80, y cada resultado es una conversión de primera generación.</p>"""),
("Un ejemplo resuelto",
"""<div class="example"><p>Tomaste una foto de 4032 × 3024 y la guardaste como JPG con calidad 90: <strong>244,6 KB</strong>. La herramienta de subida de imágenes de tu web acepta WebP, y la página carga lenta.</p>
<p>Abre esta página, sube el JPG, deja la calidad en 80 y descarga el WebP. El resultado: <strong>un WebP de unos 37,1 KB</strong>, alrededor de un 85 % más pequeño que el JPG, y a distancia normal de visión se ve idéntico. Incluso con calidad 90 el WebP es solo de unos 49,8 KB, alrededor de un 80 % más pequeño. Sube el WebP en vez del JPG y la página cargará más rápido para cada visita, mientras el JPG original queda guardado en tu ordenador para todo lo que aún lo necesite.</p></div>"""),
("Qué le pasa de verdad al tamaño del archivo",
"""<p>Medimos seis conversiones reales: un JPG guardado con calidad 90, decodificado y vuelto a codificar como WebP, exactamente lo que hace esta herramienta:</p>
<table class="legal">
<tr><th>Imagen</th><th>Como JPG (calidad 90)</th><th>Como WebP (calidad 90)</th><th>Veredicto</th></tr>
<tr><td>Foto real, 4032 × 3024</td><td>244,6 KB</td><td>49,8 KB</td><td>El WebP es un 80 % más pequeño: el triunfo clásico</td></tr>
<tr><td>Foto suave, 1920 × 1080</td><td>272,7 KB</td><td>209,1 KB</td><td>El WebP es un 23 % más pequeño</td></tr>
<tr><td>Foto con grano, 1920 × 1080</td><td>676,9 KB</td><td>751,8 KB</td><td>El WebP es un 11 % MÁS GRANDE con calidad 90, pero 428,1 KB (un 37 % más pequeño) con calidad 80</td></tr>
<tr><td>Captura de pantalla detallada, 1280 × 720</td><td>134,1 KB</td><td>5,3 KB</td><td>El WebP es un 96 % más pequeño: las zonas planas se comprimen de maravilla</td></tr>
<tr><td>Banner plano, 240 × 120</td><td>3,3 KB</td><td>458 bytes</td><td>El WebP es un 87 % más pequeño (un PNG del mismo banner pesa 452 bytes: un empate)</td></tr>
<tr><td>Logotipo, 800 × 800</td><td>26,1 KB</td><td>8,3 KB</td><td>El WebP es un 68 % más pequeño</td></tr>
</table>
<p>Fíjate en la única excepción: la foto con grano. El grano aleatorio es lo más difícil del mundo de comprimir — para cualquier codificador parece ruido — y con el mismo número de calidad el WebP es más estricto que el JPG a la hora de conservarlo, así que el WebP sale más grande. La solución es simple: baja la calidad a 80, donde la misma foto pesa 428,1 KB, un 37 % menos que el JPG, sin diferencia visible. Por eso el control viene en 80 por defecto, y no en 90.</p>"""),
("Consejos para el mejor WebP",
"""<ul>
<li><strong>Deja la calidad en 80 para la web.</strong> Es el punto ideal: archivos mucho más pequeños que el JPG sin diferencia visible. Súbela a 90 o más solo para fotos que vayas a imprimir o archivar.</li>
<li><strong>Empieza por el mejor JPG que tengas.</strong> Un JPG guardado con calidad 95 lleva más detalle que uno guardado con 70, y el WebP conserva el que le des. Si aún tienes la foto original o una copia menos comprimida, convierte esa.</li>
<li><strong>Comprueba dónde se va a usar el WebP.</strong> Todos los navegadores modernos y WordPress 5.8 en adelante lo admiten sin problema, pero algunas herramientas antiguas y servicios de impresión aún solo aceptan JPG o PNG. Convierte para la web y guarda el JPG como tu original universal.</li>
<li><strong>Convierte una sola vez, desde el original.</strong> Cada conversión con pérdida desecha un poco de detalle. JPG → WebP es una generación de pérdida; WebP → JPG → WebP serían tres. Esta herramienta siempre vuelve a codificar desde el JPG original que subiste, así que probar distintas calidades no te cuesta nada.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Esperar que el WebP siempre sea más pequeño.</strong> Normalmente lo es, pero una foto con mucho grano y calidad 90 puede salir más grande que el JPG. Si una fila muestra el WebP más grande, baja la calidad a 80 en vez de pensar que la herramienta está rota.</li>
<li><strong>Usar calidad 100.</strong> Eso es WebP casi sin pérdida: el archivo crece mucho por un detalle que tu ojo no puede ver. Para la web, 75–85 te da casi toda la calidad con una fracción del tamaño.</li>
<li><strong>Convertir de un lado a otro.</strong> JPG → WebP → JPG no restaura el original: el primer paso por JPG ya desechó detalle, y cada paso con pérdida desecha un poco más. Convierte una sola vez, desde la mejor copia que tengas, y guárdala.</li>
<li><strong>Subir WebP donde solo se acepta JPG o PNG.</strong> Algunos portales antiguos, formularios de subida y servicios de impresión aún rechazan el WebP. Si un sitio rechaza tu archivo, esa es la razón: envía el JPG original.</li>
<li><strong>Subir fotos personales a sitios de conversión al azar.</strong> Muchos conversores guardan una copia en su servidor. Para fotos personales, usa solo una herramienta que convierta localmente en tu navegador, como esta.</li>
</ul>"""),
],
"faqs": [
("¿Cómo convierto un JPG a WebP?", "Sube tus imágenes JPG aquí arriba, elige una calidad (80 es el valor por defecto y el punto ideal para la web) y cada una se convierte por turnos. Pulsa Descargar WebP en una fila para guardar ese archivo, o Descargar todos los WebP para guardarlos todos a la vez. La conversión ocurre por completo en tu navegador: el JPG se dibuja en un lienzo y se vuelve a codificar como WebP, sin subir nada a ningún sitio."),
("¿Convertir JPG a WebP reduce el tamaño del archivo?", "Normalmente sí, y a menudo mucho. El propio estudio de WebP de Google encontró archivos WebP con pérdida un 25–34 % más pequeños que los JPEG comparables con la misma calidad, y nuestra propia prueba con una foto real de 4032 × 3024 pasó de 244,6 KB como JPG a 49,8 KB como WebP con calidad 90, alrededor de un 80 % más pequeña. La única excepción son las fotos con mucho grano: con calidad 90 una foto ruidosa puede salir algo más grande como WebP, así que baja la calidad a 80 y vuelve a encoger."),
("¿El WebP pierde calidad comparado con el JPG?", "Los dos formatos tienen pérdida, así que la comparación justa es con la misma calidad visible, y ahí gana el WebP, porque llega al mismo aspecto con menos bytes. Un WebP con calidad 80 se ve más o menos igual que un JPG con calidad 90. Si no quieres ninguna pérdida visible, calidad 90 o más es casi sin pérdida para la mayoría de las fotos, a cambio de un archivo más grande."),
("¿Qué calidad debo usar para WebP?", "80 es el valor por defecto aquí y la respuesta correcta para la mayoría de los usos web: archivos pequeños sin diferencia visible respecto al JPG original. Usa 75–85 para páginas web, imágenes de blog y subidas donde cada kilobyte cuenta, y 90 o más para fotos que vayas a imprimir o archivar. Evita 100 salvo que necesites un maestro casi sin pérdida: el archivo crece mucho por un detalle que tu ojo no puede ver."),
("¿Todos los navegadores y apps admiten WebP?", "Todos los navegadores modernos: Chrome, Edge, Firefox y Safari 14 y más recientes, que cubren prácticamente todos los teléfonos y ordenadores en uso hoy. WordPress admite subidas WebP desde la versión 5.8. Algunas herramientas antiguas y servicios de impresión aún solo aceptan JPG o PNG, así que guarda también tu JPG original además del WebP."),
("¿Puedo convertir JPG a WebP en el móvil?", "Sí: esta página funciona igual en los teléfonos. Ábrela en el navegador de tu móvil, toca Elige imágenes JPG, elige fotos de tu galería y descarga los WebP. No hace falta instalar ninguna app ni crear una cuenta."),
("¿Puedo convertir varios archivos JPG a WebP a la vez?", "Sí: selecciona tantos archivos JPG como quieras y cada uno se convierte por turnos con la calidad que elegiste. Usa Descargar todos los WebP para guardar todos los archivos convertidos, o descárgalos uno a uno desde cada fila."),
("¿Mis imágenes se suben a algún servidor al convertirlas?", "No. La conversión se ejecuta dentro de tu navegador, en tu propio dispositivo, usando el elemento canvas. Tus imágenes nunca salen de tu máquina, lo que hace que sea seguro para fotos personales, capturas de pantalla y documentos."),
],
"related": [("compresor-de-imagenes", "Compresor de imágenes"), ("png-a-jpg", "PNG a JPG"), ("jpg-a-png", "JPG a PNG"), ("jpg-a-pdf", "JPG a PDF")],
}

ES_TOOLS["webp-a-jpg"] = {
"en_slug": "webp-to-jpg",
"name": "WebP a JPG", "h1": "WebP a JPG",
"title": "Convertir WebP a JPG gratis online | ToolNova",
"desc": "Convierte WebP a JPG gratis en tu navegador: para portales y apps que solo aceptan JPG, con control de calidad y fondo para transparencias. Sin registro.",
"lead": "Convierte imágenes WebP a JPG en segundos — para portales, imprentas y apps que solo aceptan JPG. Gratis, al instante y <strong>100 % local en tu navegador · sin registro</strong>. Control de calidad, fondo para transparencias y conversión por lotes.",
"sections": [
("Por qué convertir WebP a JPG",
"""<p>Seamos honestos primero: WebP es el formato mejor. Comprime las fotos con menos bytes que el JPG con la misma calidad, admite transparencia y todos los navegadores modernos lo leen. Convertir WebP a JPG no es una mejora: es un arreglo de compatibilidad. Lo haces porque algo del otro lado aún solo acepta JPG: un formulario oficial, un portal de empleo o de visado, un servicio de impresión, una app de fotos antigua, un cliente de correo que muestra un icono roto en los adjuntos WebP o un cliente que no puede abrir el archivo que le enviaste.</p>
<p>Esa es toda la razón de esta herramienta. Toma el archivo pequeño y moderno y lo convierte en el universal — en tu navegador, sin subir nada — para que la subida pase, el formulario acepte la foto y la imprenta la imprima. Pagas esa compatibilidad con un archivo más grande (mira la tabla de abajo), por eso debes conservar el WebP original y convertir solo una copia.</p>"""),
("Cómo funciona la conversión de WebP a JPG aquí",
"""<ol>
<li>Haz clic en «Elige imágenes WebP» y selecciona una o varias, desde la galería de tu teléfono o desde tu ordenador.</li>
<li>Elige la calidad JPG. 90 es el valor por defecto: para fotos se ve idéntico al original. Baja a 80 para subidas web donde cada kilobyte cuenta.</li>
<li>Elige un color de fondo para las zonas transparentes. El WebP puede guardar transparencia y el JPG no, así que los píxeles transparentes se vuelven sólidos: blanco por defecto, o negro, o cualquier color personalizado.</li>
<li>Descarga cada JPG desde su fila, o pulsa «Descargar todos los JPG» para guardarlos todos a la vez. Cada archivo conserva su nombre original, con la extensión cambiada a .jpg.</li>
</ol>
<p>Por dentro, el WebP se decodifica y se dibuja en un lienzo, el fondo se pinta detrás de los píxeles transparentes y el lienzo se vuelve a codificar como JPEG con la calidad que elegiste. No se sube nada a ningún sitio.</p>"""),
("Un ejemplo resuelto",
"""<div class="example"><p>Tomaste una foto de 4032 × 3024 y la guardaste como WebP con calidad 90: <strong>49,8 KB</strong>. El formulario donde tienes que subirla solo acepta JPG, así que el WebP es rechazado.</p>
<p>Abre esta página, sube el WebP, deja la calidad en 90 y descarga. El resultado: <strong>un JPG de unos 239,5 KB</strong>, unas 4,8 veces más grande que el WebP, porque el JPG necesita más bytes para guardar la misma foto. Baja la calidad a 80 y cae a unos 219,1 KB, aún nítido para cualquier pantalla. El JPG ya se sube sin problema, y el WebP original se queda en tu ordenador para todo lo que lo acepte.</p></div>"""),
("Qué le pasa de verdad al tamaño del archivo",
"""<p>Medimos seis conversiones reales: un WebP decodificado y vuelto a codificar como JPG con calidad 90, exactamente lo que hace esta herramienta. El patrón es el inverso de la dirección JPG a WebP:</p>
<table class="legal">
<tr><th>Imagen</th><th>Como WebP</th><th>Como JPG (calidad 90)</th><th>Veredicto</th></tr>
<tr><td>Foto real, 4032 × 3024</td><td>49,8 KB (calidad 90)</td><td>239,5 KB</td><td>El JPG es 4,8 veces más grande: convierte solo por compatibilidad</td></tr>
<tr><td>Foto suave, 1920 × 1080</td><td>63,1 KB (calidad 90)</td><td>124,0 KB</td><td>El JPG es unas 2 veces más grande</td></tr>
<tr><td>Foto con grano, 1920 × 1080</td><td>1,33 MB (calidad 90)</td><td>1,26 MB</td><td>La única excepción: el JPG es un 6 % más pequeño</td></tr>
<tr><td>Captura de pantalla detallada, 1280 × 720</td><td>746 bytes (sin pérdida)</td><td>110,1 KB</td><td>El JPG es 151 veces más grande: conserva el WebP</td></tr>
<tr><td>Banner plano, 240 × 120</td><td>90 bytes (sin pérdida)</td><td>4,4 KB</td><td>El JPG es 50 veces más grande: conserva el WebP</td></tr>
<tr><td>Logotipo transparente, 800 × 800</td><td>1,3 KB (sin pérdida, con alfa)</td><td>26,0 KB</td><td>El JPG es 20 veces más grande, y la transparencia se pierde</td></tr>
</table>
<p>La regla de oro: <strong>convierte solo cuando algo exige un JPG</strong>. Si nada te obliga a cambiar de formato, el WebP es el archivo mejor: más pequeño, y transparente donde hace falta. La foto con grano es la única excepción: el grano aleatorio es lo más difícil del mundo de comprimir, y ahí el JPG le gana al WebP por unos pocos puntos.</p>"""),
("Consejos para el mejor JPG",
"""<ul>
<li><strong>Deja la calidad en 90 para las fotos.</strong> Es el punto ideal: visualmente idéntico al WebP original. Baja a 80 solo cuando un portal imponga un límite de tamaño estricto.</li>
<li><strong>Iguala el fondo con el lugar donde vivirá el JPG.</strong> Un logotipo con transparencia convertido sobre fondo blanco se ve bien en una página blanca, y muestra una caja blanca sobre una oscura. Elige el color personalizado que coincida con el destino.</li>
<li><strong>Convierte una copia y conserva el WebP original.</strong> El JPG desecha detalle cada vez que se guarda. Guarda el WebP como tu archivo maestro: siempre puedes hacer un JPG nuevo desde él, pero nunca recuperarás el detalle perdido de un JPG.</li>
<li><strong>Cambia el tamaño antes de convertir si la imagen es enorme.</strong> Una foto de 4000 píxeles de ancho no necesita tener 4000 píxeles para un formulario web. Redúcela primero con nuestro compresor de imágenes y luego convierte: el JPG se achica con ella.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Convertir WebP a JPG para ahorrar espacio.</strong> Esa es la dirección equivocada: el JPG sale más grande en casi todos los casos. Si el tamaño es el problema, conserva el WebP; si la compatibilidad es el problema, acepta el JPG más grande.</li>
<li><strong>Convertir de un lado a otro.</strong> WebP → JPG → WebP no restaura el original: el paso por JPG ya desechó detalle, y el nuevo WebP solo guarda la versión dañada. Convierte una sola vez, desde el original.</li>
<li><strong>Olvidar el color de fondo.</strong> Un logotipo transparente convertido sobre el fondo blanco por defecto conserva una caja blanca al colocarlo sobre una página de color. Ajusta el fondo para que coincida con el destino antes de descargar.</li>
<li><strong>Esperar que el JPG se vea mejor que el WebP.</strong> No puede. Un JPG hecho desde un WebP es, en el mejor de los casos, una copia fiel de él, normalmente un poco más suave. Si el WebP se veía mal, el JPG se verá igual o peor.</li>
<li><strong>Subir fotos personales a sitios de conversión al azar.</strong> Muchos conversores guardan una copia en su servidor. Para fotos personales, usa solo una herramienta que convierta localmente en tu navegador, como esta.</li>
</ul>"""),
],
"faqs": [
("¿Cómo convierto un WebP a JPG?", "Sube tus imágenes WebP aquí arriba, elige una calidad (90 es el valor por defecto y se ve idéntico al original para las fotos), elige un color de fondo para las zonas transparentes y pulsa Descargar JPG. Cada imagen se descarga como su propio archivo JPG, y la conversión ocurre por completo en tu navegador."),
("¿Convertir WebP a JPG reduce el tamaño del archivo?", "No: casi siempre es al revés. El WebP comprime mejor que el JPG, así que el JPG sale más grande: en nuestro ejemplo medido se pasó de 49,8 KB como WebP a 239,5 KB como JPG con calidad 90, unas 4,8 veces más grande. La única excepción es una foto con mucho grano, donde el JPG puede salir un poco más pequeño. Convierte WebP a JPG por compatibilidad, nunca para ahorrar espacio."),
("¿Qué pasa con la transparencia al convertir WebP a JPG?", "El WebP admite transparencia y el JPG no, así que cada píxel transparente tiene que volverse un color sólido. Esta herramienta rellena las zonas transparentes con el color de fondo que elijas: blanco por defecto, o negro, o cualquier color personalizado. Elige un color que coincida con la página o el documento donde se usará el JPG, o los bordes de un logotipo pueden mostrar un halo visible."),
("¿Convertir WebP a JPG pierde calidad?", "Si el WebP tenía pérdida, sí, un poco. Un WebP con pérdida ya desechó detalle una vez, y el paso a JPG desecha un poco más, así que el JPG es una copia de segunda generación. Si el WebP era sin pérdida, la primera pérdida ocurre en esta conversión. En cualquier caso, no se gana detalle: un JPG hecho desde un WebP nunca puede verse mejor que el WebP del que salió. Guarda el WebP original como tu archivo maestro."),
("¿Puedo convertir WebP a JPG en el móvil?", "Sí: esta página funciona igual en los teléfonos. Ábrela en el navegador de tu móvil, toca Elige imágenes WebP, elige fotos de tu galería y descarga los JPG. No hace falta instalar ninguna app ni crear una cuenta."),
("¿Puedo convertir varios archivos WebP a JPG a la vez?", "Sí: selecciona tantos archivos WebP como quieras y cada uno se convierte por turnos. Usa Descargar todos los JPG para guardar todos los archivos convertidos, o descárgalos uno a uno desde cada fila."),
("¿Mis imágenes se suben a algún servidor al convertirlas?", "No. La conversión se ejecuta dentro de tu navegador, en tu propio dispositivo, usando el elemento canvas. Tus imágenes nunca salen de tu máquina, lo que hace que sea seguro para fotos personales, capturas de pantalla y documentos."),
],
"related": [("jpg-a-webp", "JPG a WebP"), ("png-a-jpg", "PNG a JPG"), ("jpg-a-png", "JPG a PNG"), ("compresor-de-imagenes", "Compresor de imágenes"), ("webp-a-png", "WebP a PNG")],
}

ES_TOOLS["png-a-webp"] = {
"en_slug": "png-to-webp",
"name": "PNG a WebP", "h1": "PNG a WebP",
"title": "Convertir PNG a WebP gratis online | ToolNova",
"desc": "Convierte PNG a WebP gratis en tu navegador: fotos hasta un 90 % más pequeñas, transparencia intacta y control de calidad. Sin registro ni subidas.",
"lead": "Convierte imágenes PNG a WebP en segundos: fotos hasta un 90 % más pequeñas, la transparencia intacta, para webs más rápidas y subidas más ligeras. Gratis, al instante, <strong>100 % local en tu navegador · sin registro</strong>. Elige una calidad, convierte una imagen o un lote entero.",
"sections": [
("Por qué convertir PNG a WebP",
"""<p>El PNG no tiene pérdida: guarda cada píxel tal cual. Eso es perfecto para logotipos y gráficos planos, pero para las fotos es un derroche: una foto de 4032 × 3024 que pesa 244,6 KB como JPG pesa <strong>428,8 KB como PNG</strong>, porque el PNG debe guardar tal cual hasta el último grano de ruido del sensor. El modo con pérdida del WebP desecha el detalle que tu ojo no puede ver y guarda el resto mucho más eficientemente: el propio estudio WebP de Google encontró archivos WebP con pérdida <strong>un 25–34 % más pequeños que los JPEG comparables con la misma calidad</strong>, y frente al PNG la diferencia es aún mayor, porque el PNG no desecha nada en absoluto. Nuestra propia prueba, más abajo, lo hizo aún mejor con una foto real: alrededor de un 88 % más pequeña con calidad 90, alrededor de un 91 % con calidad 80.</p>
<p>Los archivos más pequeños no son solo más ordenados: son más rápidos. Una página llena de imágenes WebP carga antes, puntúa mejor en las Core Web Vitals de Google y gasta menos datos móviles de tus visitas. Las subidas que antes fallaban por el límite de tamaño pasan, los correos con fotos adjuntas se envían en vez de rebotar, y una galería entera ocupa una fracción del espacio. Y a diferencia del JPG, el WebP conserva la transparencia: un PNG transparente sigue siendo transparente tras la conversión, sin ningún relleno de fondo blanco. Como la conversión aquí se hace por completo en tu navegador, tus fotos nunca salen de tu dispositivo, a diferencia de los sitios de conversión «gratis» que suben tus imágenes a sus servidores primero.</p>
<p>Un límite honesto: el PNG ya comprime los colores planos de maravilla, así que para logotipos, iconos y banners sencillos el WebP puede salir <em>más grande</em> que el PNG. La tabla de abajo muestra las dos caras: las grandes victorias y los dos casos en los que conservar el PNG es lo correcto.</p>"""),
("Cómo funciona la conversión de PNG a WebP aquí",
"""<ol>
<li>Haz clic en «Elige imágenes PNG» y selecciona una o varias, desde la galería de tu teléfono o desde tu ordenador.</li>
<li>Elige una calidad WebP. 80 es el valor por defecto: archivos pequeños sin diferencia visible respecto al PNG original. Baja a 75 para los archivos web más pequeños, o sube a 90 o más para fotos que vayas a imprimir.</li>
<li>Cada PNG se decodifica y se dibuja en un lienzo, y luego se vuelve a codificar como WebP con la calidad que elegiste, transparencia incluida. Descarga cada WebP desde su fila, o pulsa «Descargar todos los WebP» para guardarlos todos a la vez. Cada archivo conserva su nombre original, con la extensión cambiada a .webp.</li>
</ol>
<p>Al mover el control de calidad, cada imagen se vuelve a codificar desde el PNG original, nunca desde un WebP anterior: puedes probar 90, luego 75, luego 80, y cada resultado es una conversión de primera generación.</p>"""),
("Un ejemplo resuelto",
"""<div class="example"><p>Tomaste una foto de 4032 × 3024 y tu teléfono la guardó como PNG: <strong>428,8 KB</strong>. La herramienta de subida de imágenes de tu web acepta WebP, y la página carga lenta.</p>
<p>Abre esta página, sube el PNG, deja la calidad en 80 y descarga el WebP. El resultado: <strong>un WebP de unos 37,1 KB</strong>, alrededor de un 91 % más pequeño que el PNG, y a distancia normal de visión se ve idéntico. Incluso con calidad 90 el WebP es solo de unos 49,8 KB, alrededor de un 88 % más pequeño. Sube el WebP en vez del PNG y la página cargará más rápido para cada visita, mientras el PNG original queda guardado en tu ordenador para todo lo que aún lo necesite.</p></div>"""),
("Qué le pasa de verdad al tamaño del archivo",
"""<p>Medimos seis conversiones reales: un PNG decodificado y vuelto a codificar como WebP, exactamente lo que hace esta herramienta:</p>
<table class="legal">
<tr><th>Imagen</th><th>Como PNG</th><th>Como WebP (calidad 90)</th><th>Veredicto</th></tr>
<tr><td>Foto real, 4032 × 3024</td><td>428,8 KB</td><td>49,8 KB</td><td>El WebP es un 88 % más pequeño: el triunfo clásico</td></tr>
<tr><td>Foto suave, 1920 × 1080</td><td>29,9 KB</td><td>5,5 KB</td><td>El WebP es un 82 % más pequeño</td></tr>
<tr><td>Foto con grano, 1920 × 1080</td><td>5,94 MB</td><td>1,66 MB</td><td>El WebP es un 72 % más pequeño</td></tr>
<tr><td>Captura de pantalla, 1280 × 720</td><td>22,4 KB</td><td>5,2 KB</td><td>El WebP es un 77 % más pequeño</td></tr>
<tr><td>Banner plano, 240 × 120</td><td>462 bytes</td><td>548 bytes</td><td>El WebP es un 19 % MÁS GRANDE con calidad 90: 454 bytes (más o menos lo mismo) con calidad 80</td></tr>
<tr><td>Logotipo transparente, 800 × 800</td><td>7,0 KB</td><td>9,6 KB</td><td>El WebP es un 37 % MÁS GRANDE con calidad 90: 7,9 KB (un 13 % más grande) con calidad 80</td></tr>
</table>
<p>Fíjate en el patrón: cualquier cosa con detalle fotográfico — fotos reales, fotos con grano, capturas de pantalla — se encoge un 70–90 %, porque el PNG guardaba todo ese detalle tal cual. Pero los dos gráficos planos van al revés: un banner de colores sólidos y un logotipo sobre fondo transparente ya son diminutos como PNG, y la sobrecarga del WebP con pérdida los hace más grandes. La solución es simple: para logotipos, iconos y banners planos, conserva el PNG. Por eso cada fila de esta página te muestra los dos tamaños y el porcentaje, para que decidas por imagen en vez de adivinar.</p>"""),
("Consejos para el mejor WebP",
"""<ul>
<li><strong>Deja la calidad en 80 para la web.</strong> Es el punto ideal: archivos mucho más pequeños que el PNG sin diferencia visible. Súbela a 90 o más solo para fotos que vayas a imprimir o archivar.</li>
<li><strong>Convierte fotos, conserva los PNG para logotipos y gráficos planos.</strong> Las fotos y las capturas de pantalla se encogen un 70–90 %; un logotipo o un banner plano puede salir más grande como WebP. Revisa el porcentaje de cada fila antes de descargar.</li>
<li><strong>La transparencia sobrevive al viaje.</strong> A diferencia de PNG a JPG, aquí no hace falta ningún relleno de fondo: el WebP conserva el canal alfa, así que un logotipo transparente sigue siendo transparente.</li>
<li><strong>Comprueba dónde se va a usar el WebP.</strong> Todos los navegadores modernos y WordPress 5.8 en adelante lo admiten sin problema, pero algunas herramientas antiguas y servicios de impresión aún solo aceptan JPG o PNG. Convierte para la web y guarda el PNG como tu original universal.</li>
<li><strong>Convierte una sola vez, desde el original.</strong> Cada conversión con pérdida desecha un poco de detalle. PNG → WebP es una generación de pérdida; WebP → PNG → WebP serían más. Esta herramienta siempre vuelve a codificar desde el PNG original que subiste, así que probar distintas calidades no te cuesta nada.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Esperar que el WebP siempre sea más pequeño.</strong> Normalmente lo es para las fotos, pero un banner plano o un logotipo puede salir más grande que el PNG. Si una fila muestra el WebP más grande, conserva el PNG en vez de pensar que la herramienta está rota.</li>
<li><strong>Usar calidad 100.</strong> Eso es WebP casi sin pérdida: el archivo crece mucho por un detalle que tu ojo no puede ver. Para la web, 75–85 te da casi toda la calidad con una fracción del tamaño.</li>
<li><strong>Convertir de un lado a otro.</strong> PNG → WebP → PNG no restaura el original: el paso por WebP ya desechó detalle, y cada paso con pérdida desecha un poco más. Convierte una sola vez, desde la mejor copia que tengas, y guárdala.</li>
<li><strong>Subir WebP donde solo se acepta PNG o JPG.</strong> Algunos portales antiguos, formularios de subida y servicios de impresión aún rechazan el WebP. Si un sitio rechaza tu archivo, esa es la razón: envía el PNG original.</li>
<li><strong>Subir fotos personales a sitios de conversión al azar.</strong> Muchos conversores guardan una copia en su servidor. Para fotos personales, usa solo una herramienta que convierta localmente en tu navegador, como esta.</li>
</ul>"""),
],
"faqs": [
("¿Cómo convierto un PNG a WebP?", "Sube tus imágenes PNG aquí arriba, elige una calidad (80 es el valor por defecto y el punto ideal para la web) y cada una se convierte por turnos. Pulsa Descargar WebP en una fila para guardar ese archivo, o Descargar todos los WebP para guardarlos todos a la vez. La conversión ocurre por completo en tu navegador: el PNG se dibuja en un lienzo y se vuelve a codificar como WebP, sin subir nada a ningún sitio."),
("¿Convertir PNG a WebP reduce el tamaño del archivo?", "Para las fotos, sí, y a menudo mucho. Una foto real de 4032 × 3024 pasó de 428,8 KB como PNG a 49,8 KB como WebP con calidad 90, alrededor de un 88 % más pequeña, porque el PNG guarda cada píxel tal cual, incluido el ruido del sensor, mientras que el WebP desecha el detalle que tu ojo no puede ver. La excepción son los gráficos planos: un banner de 240 × 120 pesaba 462 bytes como PNG y 548 bytes como WebP con calidad 90, porque el PNG ya comprime de maravilla los colores planos. Para logotipos y gráficos sencillos, conserva el PNG."),
("¿El WebP mantiene la transparencia del PNG?", "Sí. El WebP admite un canal alfa, así que las zonas transparentes siguen siendo transparentes: el logotipo transparente de nuestra prueba conservó su transparencia tras la conversión. Esa es la gran diferencia con el JPG, que no tiene canal alfa y necesita un relleno de fondo blanco o de color. Si un sitio solo acepta JPG, usa el conversor de PNG a JPG."),
("¿Qué calidad debo usar para WebP?", "80 es el valor por defecto aquí y la respuesta correcta para la mayoría de los usos web: archivos pequeños sin diferencia visible respecto al PNG original. Usa 75–85 para páginas web, imágenes de blog y subidas donde cada kilobyte cuenta, y 90 o más para fotos que vayas a imprimir o archivar. Evita 100 salvo que necesites un maestro casi sin pérdida: el archivo crece mucho por un detalle que tu ojo no puede ver."),
("¿Todos los navegadores y apps admiten WebP?", "Todos los navegadores modernos: Chrome, Edge, Firefox y Safari 14 y más recientes, que cubren prácticamente todos los teléfonos y ordenadores en uso hoy. WordPress admite subidas WebP desde la versión 5.8. Algunas herramientas antiguas y servicios de impresión aún solo aceptan JPG o PNG, así que guarda también tu PNG original además del WebP."),
("¿Puedo convertir PNG a WebP en el móvil?", "Sí: esta página funciona igual en los teléfonos. Ábrela en el navegador de tu móvil, toca Elige imágenes PNG, elige fotos de tu galería y descarga los WebP. No hace falta instalar ninguna app ni crear una cuenta."),
("¿Puedo convertir varios archivos PNG a WebP a la vez?", "Sí: selecciona tantos archivos PNG como quieras y cada uno se convierte por turnos con la calidad que elegiste. Usa Descargar todos los WebP para guardar todos los archivos convertidos, o descárgalos uno a uno desde cada fila."),
("¿Mis imágenes se suben a algún servidor al convertirlas?", "No. La conversión se ejecuta dentro de tu navegador, en tu propio dispositivo, usando el elemento canvas. Tus imágenes nunca salen de tu máquina, lo que hace que sea seguro para fotos personales, capturas de pantalla y documentos."),
],
"related": [("compresor-de-imagenes", "Compresor de imágenes"), ("jpg-a-webp", "JPG a WebP"), ("webp-a-jpg", "WebP a JPG"), ("png-a-jpg", "PNG a JPG"), ("webp-a-png", "WebP a PNG")],
}

ES_TOOLS["webp-a-png"] = {
"en_slug": "webp-to-png",
"name": "WebP a PNG", "h1": "WebP a PNG",
"title": "Convertir WebP a PNG gratis online | ToolNova",
"desc": "Convierte WebP a PNG gratis en tu navegador: salida PNG sin pérdida, transparencia intacta y conversión por lotes. Sin registro ni subidas.",
"lead": "Convierte imágenes WebP a PNG en segundos: para portales de subida, impresoras y apps que aún solo aceptan PNG. Salida sin pérdida, transparencia intacta. Gratis, al instante, <strong>100 % local en tu navegador · sin registro</strong>. Convierte una imagen o un lote entero.",
"sections": [
("Por qué convertir WebP a PNG",
"""<p>Seamos honestos primero: <strong>el WebP es el mejor formato</strong>. Una foto real de 4032 × 3024 que pesa 428,8 KB como PNG pesa solo <strong>49,8 KB como WebP</strong> con calidad 90: alrededor de un 88 % menos, viéndose idéntica a distancia normal. Para webs, galerías y subidas, el WebP gana siempre. Entonces, ¿para qué volver al PNG? Porque el resto del mundo aún no se ha puesto al día: algunos portales de subida, formularios, herramientas de diseño y servicios de impresión siguen rechazando el WebP y solo aceptan JPG o PNG. Cuando el destino exige PNG, esta página te lleva allí en segundos, y como la conversión se hace por completo en tu navegador, tus imágenes nunca salen de tu dispositivo.</p>
<p>El otro límite honesto: convertir a PNG <strong>no puede devolver el detalle</strong> que el WebP ya desechó. El modo con pérdida del WebP descarta detalle que tu ojo no puede ver; una vez perdido, ningún formato puede restaurarlo. El PNG que obtienes es una copia perfecta del WebP, incluidos sus artefactos de compresión, solo que guardada sin pérdida. Una sorpresa: el PNG que hace esta página es mucho más grande que el PNG del que partió la imagen. El PNG original de nuestra foto de prueba pesaba 428,8 KB, pero el PNG hecho desde su WebP de 49,8 KB pesa 15,12 MB, unas 36 veces más, porque los navegadores usan un codificador PNG rápido y sencillo que guarda los píxeles fotográficos mucho peor que una app de escritorio. La imagen se ve igual; solo el archivo es más grande. Guarda tus archivos originales además de la conversión, y convierte una sola vez, desde la mejor copia que tengas.</p>
<p>Una razón más para elegir PNG frente a JPG en este trabajo: la transparencia. El WebP admite un canal alfa, y el PNG también, así que un logotipo o un icono transparente sigue siendo transparente. El JPG no tiene canal alfa y necesitaría un relleno de fondo blanco o de color.</p>"""),
("Cómo funciona la conversión de WebP a PNG aquí",
"""<ol>
<li>Haz clic en «Elige imágenes WebP» y selecciona una o varias, desde la galería de tu teléfono o desde tu ordenador.</li>
<li>Cada WebP se decodifica y se dibuja en un lienzo, y luego se vuelve a codificar como PNG. No hay ajuste de calidad que elegir, porque el PNG no tiene pérdida: cada conversión es la mejor calidad posible por definición.</li>
<li>Descarga cada PNG desde su fila, o pulsa «Descargar todos los PNG» para guardarlos todos a la vez. Cada archivo conserva su nombre original, con la extensión cambiada a .png. Si un archivo no se puede decodificar, su fila lo dice en vez de saltárselo en silencio.</li>
</ol>
<p>Como el PNG no tiene pérdida, el resultado nunca depende de un ajuste: el mismo WebP siempre da el mismo PNG, byte a byte.</p>"""),
("Un ejemplo resuelto",
"""<div class="example"><p>Descargaste una foto de 4032 × 3024 como WebP: <strong>49,8 KB</strong>. El cargador de tu servicio de impresión solo acepta JPG o PNG, y rechaza el WebP.</p>
<p>Abre esta página, sube el WebP y descarga el PNG. El resultado: <strong>un PNG de unos 15,12 MB</strong>, unas 310 veces más grande que el WebP, porque el PNG guarda cada píxel tal cual y el codificador PNG del navegador es mucho menos eficiente que el de una app de escritorio. Se ve igual que el WebP, y el servicio de impresión lo acepta. Es unas 36 veces más grande que el PNG de 428,8 KB con el que empezó la foto, pero nada de lo que el WebP perdió puede volver, así que guarda también el WebP además del PNG.</p></div>"""),
("Qué le pasa de verdad al tamaño del archivo",
"""<p>Medimos seis conversiones reales en el navegador: un WebP con calidad 90 decodificado y recodificado como PNG por esta herramienta, exactamente lo que obtienes al usarla:</p>
<table class="legal">
<tr><th>Imagen</th><th>Como WebP (calidad 90)</th><th>Como PNG</th><th>Veredicto</th></tr>
<tr><td>Foto real, 4032 × 3024</td><td>49,8 KB</td><td>15,12 MB</td><td>El PNG es unas 310× más grande (+30.983 %): el clásico intercambio por compatibilidad</td></tr>
<tr><td>Foto suave, 1920 × 1080</td><td>5,3 KB</td><td>2,53 MB</td><td>El PNG es unas 485× más grande (+48.373 %)</td></tr>
<tr><td>Foto con grano, 1920 × 1080</td><td>821,1 KB</td><td>5,16 MB</td><td>El PNG es unas 6× más grande (+543 %): el aumento más pequeño que medimos</td></tr>
<tr><td>Captura de pantalla, 1280 × 720</td><td>4,3 KB</td><td>1,15 MB</td><td>El PNG es unas 273× más grande (+27.226 %)</td></tr>
<tr><td>Banner plano, 240 × 120</td><td>458 bytes</td><td>38,9 KB</td><td>El PNG es unas 87× más grande (+8.590 %)</td></tr>
<tr><td>Logotipo transparente, 800 × 800</td><td>7,6 KB</td><td>296,2 KB</td><td>El PNG es unas 39× más grande (+3.814 %): transparencia intacta, a diferencia del JPG</td></tr>
</table>
<p>Fíjate en el patrón: el PNG es más grande en todos los casos, y la brecha es mayor donde el WebP rinde mejor. Una foto suave que el WebP aprieta hasta 5,3 KB se convierte en un PNG de 2,53 MB, unas 485 veces más grande, porque el WebP comprime las zonas suaves de maravilla mientras el codificador PNG del navegador las guarda derrochando. La foto con grano tiene la proporción más pequeña, unas 6 veces más grande, solo porque su WebP ya pesaba 821,1 KB: el WebP tampoco pudo comprimir el grano. En términos absolutos, la foto real es la más dramática: 49,8 KB como WebP se convierten en 15,12 MB como PNG. Por eso cada fila de esta página te muestra ambos tamaños y el porcentaje, para que decidas imagen a imagen en vez de adivinar, y por eso, siempre que el destino lo acepte, deberías enviar el WebP y saltarte esta conversión por completo.</p>"""),
("Consejos para el mejor PNG",
"""<ul>
<li><strong>Convierte solo cuando el destino exige PNG.</strong> Si un sitio, un portal o una app acepta WebP, envía el WebP: es de 6 a casi 500 veces más pequeño y se ve igual. Convierte por compatibilidad, no por tamaño.</li>
<li><strong>La transparencia sobrevive al viaje.</strong> A diferencia de WebP a JPG, aquí no hace falta ningún relleno de fondo: el PNG conserva el canal alfa, así que un logotipo transparente sigue siendo transparente.</li>
<li><strong>Convierte una sola vez, desde la mejor copia que tengas.</strong> WebP → PNG → WebP no restaura el original: el primer paso a WebP ya desechó detalle, y cada paso con pérdida desecha un poco más. Guarda tus originales.</li>
<li><strong>Revisa el tamaño del archivo antes de subirlo.</strong> Una foto real puede saltar de 49,8 KB como WebP a 15,12 MB como PNG. Si el destino tiene un límite de tamaño, comprime primero la imagen y luego convierte, o pregunta si al final acepta WebP.</li>
<li><strong>Para imprimir, el PNG es la elección correcta.</strong> Los servicios de impresión y las herramientas de diseño que rechazan el WebP suelen aceptar el PNG sin problema, y el guardado sin pérdida del PNG es lo que esperan los flujos de impresión.</li>
<li><strong>Espera un archivo mucho más grande que el de un conversor de escritorio.</strong> Los navegadores usan un codificador PNG rápido y sencillo: la misma foto guardada como PNG por una app de escritorio pesaba 428,8 KB, mientras que el PNG de esta página pesa 15,12 MB. La imagen se ve igual; solo el archivo es más grande. Si necesitas el PNG más pequeño posible, convierte con una app de escritorio.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Convertir a PNG para ahorrar espacio.</strong> Es al revés: el PNG siempre es más grande, normalmente de 6 a casi 500 veces más grande en el navegador. Si quieres archivos más pequeños, convierte en la otra dirección: PNG a WebP.</li>
<li><strong>Esperar que el PNG se vea mejor que el WebP.</strong> Se ve igual. El PNG no puede devolver el detalle que el WebP ya desechó; solo guarda lo que queda, sin pérdida.</li>
<li><strong>Convertir de ida y vuelta.</strong> WebP → PNG → WebP no restaura la calidad del WebP original, y cada paso con pérdida desecha un poco más de detalle. Convierte una sola vez, desde la mejor copia que tengas, y guárdala.</li>
<li><strong>Subir WebP donde solo se acepta PNG o JPG.</strong> Algunos portales antiguos, formularios y servicios de impresión aún rechazan el WebP. Si un sitio rechaza tu archivo, esa es la razón: conviértelo aquí primero.</li>
<li><strong>Subir fotos personales a sitios conversores cualquiera.</strong> Muchos conversores guardan una copia en su servidor. Para fotos personales, usa solo una herramienta que convierta localmente en tu navegador, como esta.</li>
</ul>"""),
],
"faqs": [
("¿Cómo convierto un WebP a PNG?", "Sube tus imágenes WebP arriba y cada una se convierte por turnos. Pulsa Descargar PNG en una fila para guardar ese archivo, o Descargar todos los PNG para guardarlos todos a la vez. La conversión se hace por completo en tu navegador: el WebP se dibuja en un lienzo y se vuelve a codificar como PNG, sin subir nada a ningún sitio."),
("¿El PNG será más grande que el WebP?", "Sí, siempre, y normalmente mucho más de lo que adivinarías. En nuestras pruebas, una foto real de 4032 × 3024 pasó de 49,8 KB como WebP a 15,12 MB como PNG, unas 310 veces más grande, porque el PNG no tiene pérdida: debe guardar cada píxel tal cual, incluidos los artefactos de compresión que introdujo el WebP, y los navegadores usan un codificador PNG rápido y sencillo que guarda los píxeles fotográficos mucho peor que una app de escritorio. El aumento más pequeño que medimos fue una foto con grano de 821,1 KB como WebP y 5,16 MB como PNG, unas 6 veces más grande. Eso es normal, no un fallo de la herramienta."),
("¿El PNG mantiene la transparencia del WebP?", "Sí. El PNG admite un canal alfa, así que las zonas transparentes de tu WebP siguen transparentes en el PNG: el logotipo transparente de nuestra prueba conservó su transparencia tras la conversión. Esa es la gran ventaja del PNG frente al JPG en este trabajo: el JPG no tiene canal alfa y necesita un relleno de fondo blanco o de color."),
("¿Para qué convertir a PNG si el WebP es más pequeño?", "Solo por compatibilidad. El WebP es el mejor formato para la web (archivos más pequeños, el mismo aspecto), pero algunos portales de subida, formularios, herramientas de diseño y servicios de impresión aún rechazan el WebP y solo aceptan JPG o PNG. Convierte cuando el destino exige PNG; para todo lo demás, guarda el WebP. Convertir a PNG tampoco puede devolver el detalle que el WebP ya desechó."),
("¿Puedo convertir WebP a PNG en el móvil?", "Sí: esta página funciona igual en los teléfonos. Ábrela en el navegador de tu móvil, toca Elige imágenes WebP, elige archivos de tu galería y descarga los PNG. No hace falta instalar ninguna app ni crear una cuenta."),
("¿Puedo convertir varios archivos WebP a PNG a la vez?", "Sí: selecciona tantos archivos WebP como quieras y cada uno se convierte por turnos. Usa Descargar todos los PNG para guardar todos los archivos convertidos, o descárgalos uno a uno desde cada fila."),
("¿Mis imágenes se suben a algún servidor al convertirlas?", "No. La conversión se ejecuta dentro de tu navegador, en tu propio dispositivo, usando el elemento canvas. Tus imágenes nunca salen de tu máquina, lo que hace que sea seguro para fotos personales, capturas de pantalla y documentos."),
],
"related": [("compresor-de-imagenes", "Compresor de imágenes"), ("png-a-webp", "PNG a WebP"), ("jpg-a-png", "JPG a PNG"), ("webp-a-jpg", "WebP a JPG"), ("png-a-jpg", "PNG a JPG")],
}

UI_MAP["webp-to-png"] = [
    ("Choose WebP images (multiple allowed)", "Elige imágenes WebP (se permiten varias)"),
    ("PNG is lossless, so the PNG is always bigger than the WebP — and in the browser it is usually far bigger than you would expect: our tests show 6 to almost 500 times bigger. That is expected: PNG must store every pixel exactly, including the compression artefacts the WebP introduced — and browsers use a fast, simple PNG encoder that stores photographic pixels far less efficiently than a desktop app does. Transparency is kept — PNG supports an alpha channel, so a transparent WebP stays transparent (JPG cannot do this).", "El PNG no tiene pérdida, así que el PNG siempre es más grande que el WebP, y en el navegador normalmente es mucho más grande de lo que esperarías: nuestras pruebas muestran de 6 a casi 500 veces más grande. Es lo esperado: el PNG debe guardar cada píxel tal cual, incluidos los artefactos de compresión que introdujo el WebP, y los navegadores usan un codificador PNG rápido y sencillo que guarda los píxeles fotográficos mucho peor que una app de escritorio. La transparencia se mantiene: el PNG admite un canal alfa, así que un WebP transparente sigue siendo transparente (el JPG no puede hacer esto)."),
    ("🖼️ Try a sample image", "🖼️ Probar una imagen de ejemplo"),
    ("⬇️ Download all PNGs", "⬇️ Descargar todos los PNG"),
    ("No images yet \\u2014 choose WebP files above, or try the sample image.", "Aún no hay imágenes: elige archivos WebP arriba o prueba la imagen de ejemplo."),
    ("(PNG is bigger \\u2014 expected, it is lossless)", "(el PNG es más grande: es lo esperado, no tiene pérdida)"),
    ("PNG downloaded \\u2014 ", "PNG descargado — "),
    (" PNG'+(items.length>1?'s':'')+' downloaded.", " PNG descargado(s)."),
    ("Could not decode \\u2014 ", "No se pudo decodificar — "),
    (" \\u2014 it may not be a valid WebP file.", " — puede que no sea un archivo WebP válido."),
]

UI_MAP["jpg-to-pdf"] = [
    ("Choose images (JPG, PNG or WebP — multiple allowed)", "Elige imágenes (JPG, PNG o WebP; se permiten varias)"),
    ("A4 portrait (210 × 297 mm)", "A4 vertical (210 × 297 mm)"),
    ("A4 landscape (297 × 210 mm)", "A4 horizontal (297 × 210 mm)"),
    ("US Letter portrait", "Carta EE. UU. vertical"),
    ("Original image size", "Tamaño original de la imagen"),
    ("⬇️ Download PDF", "⬇️ Descargar PDF"),
    ("Page size", "Tamaño de página"),
    ("No images yet — choose images above to start.", "Aún no hay imágenes: elige imágenes arriba para empezar."),
    ("Building your PDF…", "Creando tu PDF…"),
    ("PDF downloaded — ", "PDF descargado — "),
    ("Could not build the PDF in this browser. Try fewer or smaller images.", "No se pudo crear el PDF en este navegador. Prueba con menos imágenes o más pequeñas."),
    (" page", " página"),
    ("Page ", "Página "),
]

UI_MAP["png-to-jpg"] = [
    ("Choose PNG images (multiple allowed)", "Elige imágenes PNG (se permiten varias)"),
    ("JPG quality: ", "Calidad JPG: "),
    ("(higher = better looking, bigger file)", "(más alta = mejor aspecto, archivo más grande)"),
    ("Background for transparent areas", "Fondo para las zonas transparentes"),
    ("> White</label>", "> Blanco</label>"),
    ("> Black</label>", "> Negro</label>"),
    ("> Custom</label>", "> Personalizado</label>"),
    ('aria-label="Custom background colour"', 'aria-label="Color de fondo personalizado"'),
    ("🖼️ Try a sample image", "🖼️ Probar una imagen de ejemplo"),
    ("⬇️ Download all JPGs", "⬇️ Descargar todos los JPG"),
    ("No images yet — choose PNG files above, or try the sample image.", "Aún no hay imágenes: elige archivos PNG arriba o prueba la imagen de ejemplo."),
    ("(JPG is bigger — keep the PNG)", "(el JPG es más grande: conserva el PNG)"),
    ("JPG downloaded — ", "JPG descargado — "),
    (" JPG'+(items.length>1?'s':'')+' downloaded.", " JPG descargado(s)."),
]

UI_MAP["jpg-to-png"] = [
    ("Choose JPG images (multiple allowed)", "Elige imágenes JPG (se permiten varias)"),
    ("PNG is lossless, so there is no quality setting to choose — the PNG keeps exactly what is in your JPG. It will be a bigger file: that is the price of lossless.", "El PNG no tiene pérdida, así que no hay ningún ajuste de calidad que elegir: el PNG conserva exactamente lo que hay en tu JPG. Será un archivo más grande: ese es el precio de no tener pérdida."),
    ("🖼️ Try a sample image", "🖼️ Probar una imagen de ejemplo"),
    ("⬇️ Download all PNGs", "⬇️ Descargar todos los PNG"),
    ("No images yet — choose JPG files above, or try the sample image.", "Aún no hay imágenes: elige archivos JPG arriba o prueba la imagen de ejemplo."),
    ("(PNG is bigger — expected, it is lossless)", "(el PNG es más grande: es lo esperado, no tiene pérdida)"),
    ("PNG downloaded — ", "PNG descargado — "),
    (" PNG'+(items.length>1?'s':'')+' downloaded.", " PNG descargado(s)."),
]

UI_MAP["jpg-to-webp"] = [
    ("Choose JPG images (multiple allowed)", "Elige imágenes JPG (se permiten varias)"),
    ("WebP quality: ", "Calidad WebP: "),
    ("(lower = smaller file; 80 is the sweet spot for the web)", "(más baja = archivo más pequeño; 80 es el punto ideal para la web)"),
    ("WebP is lossy like JPG, so quality is a trade-off: lower quality means a smaller file. Changing the slider re-encodes every image from the original, so nothing is ever converted twice.", "El WebP tiene pérdida como el JPG, así que la calidad es un compromiso: a menor calidad, menor archivo. Al mover el control, cada imagen se vuelve a codificar desde la original, así que nunca se convierte dos veces."),
    ("🖼️ Try a sample image", "🖼️ Probar una imagen de ejemplo"),
    ("⬇️ Download all WebPs", "⬇️ Descargar todos los WebP"),
    ("No images yet — choose JPG files above, or try the sample image.", "Aún no hay imágenes: elige archivos JPG arriba o prueba la imagen de ejemplo."),
    ("(WebP is bigger — try a lower quality)", "(el WebP es más grande: prueba con una calidad más baja)"),
    ("WebP encoding is not supported in this browser — try Chrome, Edge, Firefox, or Safari 14 or newer", "Este navegador no admite la codificación WebP: prueba con Chrome, Edge, Firefox o Safari 14 o más reciente"),
    ("WebP downloaded — ", "WebP descargado — "),
    (" WebP'+(items.length>1?'s':'')+' downloaded.", " WebP descargado(s)."),
]

UI_MAP["webp-to-jpg"] = [
    ("Choose WebP images (multiple allowed)", "Elige imágenes WebP (se permiten varias)"),
    ("JPG quality: ", "Calidad JPG: "),
    ("(higher = better looking, bigger file)", "(más alta = mejor aspecto, archivo más grande)"),
    ("Background for transparent areas", "Fondo para las zonas transparentes"),
    ("> White</label>", "> Blanco</label>"),
    ("> Black</label>", "> Negro</label>"),
    ("> Custom</label>", "> Personalizado</label>"),
    ('aria-label="Custom background colour"', 'aria-label="Color de fondo personalizado"'),
    ("🖼️ Try a sample image", "🖼️ Probar una imagen de ejemplo"),
    ("⬇️ Download all JPGs", "⬇️ Descargar todos los JPG"),
    ("No images yet — choose WebP files above, or try the sample image.", "Aún no hay imágenes: elige archivos WebP arriba o prueba la imagen de ejemplo."),
    ("(JPG is bigger — normal, WebP compresses better)", "(el JPG es más grande: es lo normal, el WebP comprime mejor)"),
    ("JPG downloaded — ", "JPG descargado — "),
    (" JPG'+(items.length>1?'s':'')+' downloaded.", " JPG descargado(s)."),
    ("This browser cannot create WebP images — try Chrome, Edge, Firefox, or Safari 14 or newer.", "Este navegador no puede crear imágenes WebP: prueba con Chrome, Edge, Firefox o Safari 14 o más reciente."),
    (" file(s) could not be opened as WebP in this browser — try Chrome, Edge, Firefox, or Safari 14 or newer.", " archivo(s) no se pudieron abrir como WebP en este navegador: prueba con Chrome, Edge, Firefox o Safari 14 o más reciente."),
]

UI_MAP["png-to-webp"] = [
    ("Choose PNG images (multiple allowed)", "Elige imágenes PNG (se permiten varias)"),
    ("WebP quality: ", "Calidad WebP: "),
    ("(lower = smaller file; 80 is the sweet spot for the web)", "(más baja = archivo más pequeño; 80 es el punto ideal para la web)"),
    ("Transparency is kept — WebP supports an alpha channel, so a transparent PNG stays transparent (JPG cannot do this). PNG is lossless, so the only quality loss happens in the WebP step: changing the slider re-encodes every image from the original PNG, so nothing is ever converted twice.", "La transparencia se mantiene: el WebP admite un canal alfa, así que un PNG transparente sigue siendo transparente (el JPG no puede hacer esto). El PNG no tiene pérdida, así que la única pérdida de calidad ocurre en el paso a WebP: al mover el control, cada imagen se vuelve a codificar desde el PNG original, así que nunca se convierte dos veces."),
    ("🖼️ Try a sample image", "🖼️ Probar una imagen de ejemplo"),
    ("⬇️ Download all WebPs", "⬇️ Descargar todos los WebP"),
    ("No images yet — choose PNG files above, or try the sample image.", "Aún no hay imágenes: elige archivos PNG arriba o prueba la imagen de ejemplo."),
    ("(WebP is bigger — for flat graphics and logos, keeping the PNG is usually better)", "(el WebP es más grande: para gráficos planos y logotipos, conservar el PNG suele ser mejor)"),
    ("WebP encoding is not supported in this browser — try Chrome, Edge, Firefox, or Safari 14 or newer", "Este navegador no admite la codificación WebP: prueba con Chrome, Edge, Firefox o Safari 14 o más reciente"),
    ("WebP downloaded — ", "WebP descargado — "),
    (" WebP'+(items.length>1?'s':'')+' downloaded.", " WebP descargado(s)."),
]

ES_TOOLS["generador-contrasenas-memorables"] = {
"en_slug": "memorable-password-generator",
"name": "Generador de contraseñas memorables", "h1": "Generador de contraseñas memorables",
"title": "Generador de contraseñas memorables gratis | ToolNova",
"desc": "Genera una contraseña memorable con palabras aleatorias: una frase que de verdad puedes recordar, con una estimación honesta de su seguridad. Gratis y en tu navegador.",
"lead": "Genera una contraseña memorable a partir de palabras aleatorias: una frase que de verdad puedes recordar, con una estimación honesta de su seguridad. Si las contraseñas aleatorias de símbolos te resultan imposibles de memorizar, esta es la alternativa que los expertos recomiendan.",
"sections": [
("Por qué una frase vence a una contraseña «ingeniosa»",
"""<p>Las personas somos terribles siendo aleatorias. Pide a cien personas que inventen una contraseña memorable y obtendrás nombres de mascotas, años de nacimiento, equipos de fútbol y recorridos de teclado: exactamente los patrones que el software de descifrado prueba primero, miles de millones de veces por segundo, usando listas de contraseñas reales filtradas en brechas anteriores.</p>
<p>Una frase de contraseña le da la vuelta al problema: en vez de una cadena corta que debes complicar, usas varias palabras corrientes, y la longitud hace el trabajo. Cuatro o seis palabras aleatorias son mucho más largas que cualquier contraseña que la mayoría teclea, y sin embargo están hechas de palabras que ya conoces. Hay una regla que lo decide todo: las palabras deben elegirse al azar. Si las eliges tú, escogerás palabras que van juntas — colores, animales, comidas — y los atacantes conocen esos grupos también. Esta herramienta elige cada palabra de forma independiente con el generador aleatorio criptográficamente seguro de tu navegador, de una lista de 346 palabras cotidianas. Nada se sube, nada se guarda, y cada clic es un resultado nuevo e independiente.</p>"""),
("Cómo usar el generador de contraseñas memorables",
"""<ol>
<li>Elige el número de palabras. Seis es el valor por defecto y la opción correcta para cualquier cosa importante; cuatro vale para una cuenta de poco valor que no te importaría perder.</li>
<li>Deja activadas las opciones de número y símbolo salvo que un sitio las rechace: añaden unos 6,3 bits de seguridad y cumplen las reglas de «debe contener un número y un símbolo» que imponen la mayoría de formularios.</li>
<li>Haz clic en «Generar nueva frase de contraseña». ¿No te gusta cómo suena? Genera otra: cada clic es un resultado nuevo, y que te guste el sonido de una no es un fallo de seguridad mientras las palabras se hayan elegido al azar.</li>
<li>Inventa una historia vívida y absurda que enlace las palabras en orden, imagínala diez segundos y escribe la frase varias veces al día durante la primera semana.</li>
<li>Guárdala en tu gestor de contraseñas en la misma sesión: nunca la dejes solo en el portapapeles.</li>
</ol>
<p>Un detalle honesto: la lista de palabras de la herramienta está en inglés, con palabras cortas y corrientes (animales, instrumentos, lugares, comidas). Son fáciles de recordar incluso sin ser tu idioma, y la historia absurda que inventes puede ser perfectamente en español.</p>"""),
("Ejemplo práctico: la matemática honesta",
"""<div class="example"><p>Supón que la herramienta genera <strong>coffee-river-piano-tiger-garden7!</strong>: seis palabras, un dígito y un símbolo. La lista tiene 346 palabras, así que cada palabra vale log<sub>2</sub>(346) ≈ 8,4 bits. Seis palabras dan unos 50,6 bits, el dígito añade unos 3,3 bits y el símbolo (uno de ocho) añade 3 bits: un total de unos <strong>56,9 bits</strong>.</p>
<p>¿Qué significan 56,9 bits en la práctica? Frente a un formulario online que limita los intentos a 100 por segundo, probar todas las combinaciones llevaría unos <strong>43 millones de años</strong>: sobradamente seguro. Frente a un ataque offline sobre una base de contraseñas filtrada, donde un equipo de descifrado prueba unos 10.000 millones de intentos por segundo, la misma frase caería en unos <strong>159 días</strong>. Esa brecha es la razón honesta de usar seis palabras y no cuatro para lo importante: una frase de cuatro palabras con dígito y símbolo (unos 40,1 bits) dura unos 360 años frente al formulario limitado, pero solo unos <strong>2 minutos</strong> frente al equipo offline. La longitud es lo que te compra tiempo, y la herramienta muestra los bits de tu configuración exacta para que nunca tengas que adivinar.</p></div>"""),
("Consejos para frases que de verdad te protejan",
"""<ul>
<li><strong>Usa seis palabras para lo importante.</strong> Correo, banca y cuentas principales merecen seis; cuatro solo para cuentas desechables.</li>
<li><strong>Una frase por cuenta, sin excepciones.</strong> Cuando un sitio filtra datos, solo esa cuenta queda expuesta. Reutilizar convierte una cuenta olvidada de un foro en un correo hackeado.</li>
<li><strong>Activa la autenticación en dos pasos (2FA)</strong> para el correo, la banca y las redes sociales. Una frase robada por sí sola ya no bastará para entrar.</li>
<li><strong>La opción de mayúsculas es cosmética.</strong> Poner en mayúscula cada palabra hace que la frase parezca más fuerte, pero no añade seguridad real: no la uses como sustituto de una palabra más.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Elegir tú las palabras.</strong> «gato-perro-pájaro-pez» parece aleatorio y no lo es: los grupos temáticos son lo primero que prueban los atacantes. Deja que la herramienta elija.</li>
<li><strong>Quitar el número y el símbolo «por comodidad».</strong> Pierdes unos 6,3 bits y, peor, muchos formularios rechazarán la frase por no cumplir sus reglas.</li>
<li><strong>Usar cuatro palabras para tu correo.</strong> El correo es la llave maestra de todas tus cuentas (allí llegan los restablecimientos). Para el correo, seis palabras como mínimo.</li>
<li><strong>Guardar la frase en una nota sin cifrar o en una foto.</strong> Las notas simples se sincronizan en todas partes. Guárdala en un gestor de contraseñas; si la escribes en papel, que sea en un lugar seguro.</li>
</ul>"""),
],
"faqs": [
("¿Una contraseña de palabras es segura de verdad?", "Sí, si las palabras son aleatorias y son suficientes: seis palabras aleatorias de una lista de 346 dan unos 57 bits con dígito y símbolo, lo que resiste millones de años frente a un inicio de sesión limitado y meses frente a un ataque offline. Cuatro palabras, en cambio, solo aguantan minutos offline: úsalas solo para cuentas sin valor."),
("¿Por qué las palabras están en inglés?", "Porque la lista de la herramienta usa 346 palabras cotidianas cortas en inglés, fáciles de escribir y de recordar. La seguridad viene de que sean aleatorias, no del idioma; y la historia que inventes para recordarlas puede ser en español."),
("¿Cuántas palabras debo usar?", "Seis para el correo, la banca y cualquier cuenta importante. Cuatro solo para cuentas desechables que no te importaría perder. La herramienta muestra los bits exactos de tu configuración para que decidas con datos."),
("¿Poner las palabras en mayúscula hace la frase más segura?", "No de forma real: la propia herramienta lo advierte. La mayúscula inicial es predecible y no añade entropía; si quieres más seguridad, añade una palabra más en vez de mayúsculas."),
("¿Qué diferencia hay con el generador de contraseñas normal?", "El generador normal crea cadenas aleatorias de símbolos (más seguridad por carácter, imposibles de memorizar). El memorable crea frases de palabras (menos seguridad por carácter, pero memorizables). Para cuentas que escribes a mano a menudo, la frase es la opción práctica; para el resto, la cadena aleatoria con gestor es mejor."),
("¿La herramienta guarda o ve mi frase?", "No. Todo se genera en tu navegador y la frase nunca se transmite ni se guarda. Cierra la pestaña y solo existirá donde tú la guardaste."),
],
"related": [("generador-de-contrasenas", "Generador de contraseñas"), ("contador-de-palabras", "Contador de palabras"), ("generador-codigo-qr", "Generador de código QR"), ("eliminar-lineas-duplicadas", "Eliminar líneas duplicadas")],
}

ES_TOOLS["comprimir-imagen-para-foto-de-pasaporte"] = {
"en_slug": "compress-image-for-passport-photo",
"name": "Comprimir imagen para foto de pasaporte", "h1": "Comprimir imagen para foto de pasaporte",
"title": "Comprimir imagen para foto de pasaporte gratis online | ToolNova",
"desc": "Convierte cualquier foto del móvil en una foto de pasaporte del tamaño exacto — EE. UU. 2×2 pulg. (600×600 px), Reino Unido/UE 35×45 mm (413×531 px), Canadá 50×70 mm — y comprímela por debajo del límite de tu portal. Gratis, al instante y 100 % local en tu navegador.",
"lead": "Convierte cualquier foto del móvil en una foto de pasaporte del <strong>tamaño exacto que pide tu solicitud</strong> — EE. UU. 2×2 pulg. (600×600 px), Reino Unido/UE 35×45 mm (413×531 px), Canadá 50×70 mm (591×827 px) — comprimida por debajo del límite de tamaño de tu portal. Gratis, al instante y <strong>100 % local en tu navegador · sin registro</strong>.",
"sections": [
("Por qué se rechazan las fotos de pasaporte",
"""<p>La mayoría de los rechazos no tienen nada que ver con la cámara. Fallan por tres cosas: <strong>dimensiones incorrectas</strong> (una foto de móvil de 4000 píxeles subida tal cual, o una foto cuadrada enviada a un formulario de 35×45 mm), <strong>tamaño de archivo incorrecto</strong> (el portal limita las subidas a 50, 100 o 200 KB y la foto pesa 4 MB) y <strong>encuadre incorrecto</strong> (la cabeza demasiado grande, cortada, o un fondo con demasiadas cosas). Esta página corrige las dos primeras automáticamente — dimensiones exactas y tamaño de archivo exacto — y los consejos de abajo cubren la tercera.</p>
<p>Los tamaños en píxeles salen del estándar de impresión de 300 PPP (puntos por pulgada). A 300 PPP, una pulgada son 300 píxeles y un milímetro son unos 11,81 píxeles. Así, una foto de pasaporte de EE. UU. de 2×2 pulgadas son 600×600 px, una del Reino Unido de 35×45 mm son 413×531 px y una de Canadá de 50×70 mm son 591×827 px. Los portales comprueban estos números, así que acertar de forma exacta importa más que acertar de forma aproximada.</p>"""),
("Tamaños de foto de pasaporte por país",
"""<table class="legal">
  <tr><th>País / uso</th><th>Tamaño impreso</th><th>Píxeles a 300 PPP</th></tr>
  <tr><td>Pasaporte y visado de EE. UU.</td><td>2 × 2 pulg. (51 × 51 mm)</td><td>600 × 600</td></tr>
  <tr><td>Pasaporte del Reino Unido</td><td>35 × 45 mm (1,38 × 1,77 pulg.)</td><td>413 × 531</td></tr>
  <tr><td>Pasaporte de la India</td><td>2 × 2 pulg. (51 × 51 mm)</td><td>600 × 600</td></tr>
  <tr><td>Pasaporte de Canadá</td><td>50 × 70 mm (1,97 × 2,76 pulg.)</td><td>591 × 827</td></tr>
  <tr><td>Visado Schengen</td><td>35 × 45 mm (1,38 × 1,77 pulg.)</td><td>413 × 531</td></tr>
  <tr><td>Pasaporte de Australia</td><td>35 × 45 mm (1,38 × 1,77 pulg.)</td><td>413 × 531</td></tr>
</table>"""),
("Cómo funciona la herramienta de foto de pasaporte",
"""<ol>
<li>Elige el tamaño de pasaporte de tu país y haz clic en «Elige una foto» para seleccionar cualquier JPEG, PNG o WebP. El procesado empieza en cuanto carga la foto.</li>
<li>La herramienta recorta la foto desde el centro hasta la proporción del pasaporte y luego la redimensiona al tamaño exacto en píxeles de ese país: 600×600 para EE. UU., 413×531 para el Reino Unido y la UE, 591×827 para Canadá.</li>
<li>Después busca de mayor a menor calidad JPEG y se queda con la <em>mejor</em> calidad que siga cabiendo en el límite de tamaño que elegiste (50, 100 o 200 KB). Las dimensiones exactas no se tocan nunca para alcanzar el tamaño: solo cambia la calidad.</li>
<li>Revisa el resultado — tamaño, dimensiones y vista previa lado a lado — y pulsa «Descargar foto de pasaporte». Listo en segundos.</li>
</ol>
<p>La salida es JPEG porque la compresión PNG no tiene pérdida y no puede alcanzar un tamaño exacto de forma fiable. Tu foto se procesa por completo en tu navegador: no se sube, no se guarda y no la ve nadie.</p>"""),
("Un ejemplo resuelto",
"""<div class="example"><p>Necesitas una foto de pasaporte de EE. UU. para una solicitud de visado online. Tu foto del móvil: <strong>4032 × 3024 px y 4,2 MB</strong>.</p>
<p>Eliges «EE. UU. · 2×2 pulg.» y un límite de 100 KB. La herramienta recorta el cuadrado central de tu foto — 3024 × 3024 px — y lo redimensiona a exactamente <strong>600 × 600 px</strong> (2 pulgadas a 300 PPP). Después busca la calidad JPEG: al 90 % el archivo queda en unos 36 KB, al 85 % en unos 28 KB, así que se queda con la calidad más alta por debajo de 100 KB y descargas una foto de pasaporte de <strong>600 × 600 px y unos 36 KB</strong>.</p>
<p>Para una solicitud del Reino Unido, la misma foto se recortaría a la proporción 35:45 (unos 2352 × 3024 px desde el centro) y se redimensionaría a <strong>413 × 531 px</strong>: un rectángulo vertical en vez de un cuadrado. La misma foto, el mismo proceso de un clic, un tamaño exacto distinto. Tiempo total: unos segundos, sin instalar programas ni crear cuentas.</p></div>"""),
("Consejos para una foto de pasaporte que acepten",
"""<ul>
<li><strong>Haz la foto contra una pared blanca lisa.</strong> La herramienta cambia el tamaño y comprime, pero no puede cambiar tu fondo. Una pared blanca con luz brillante y uniforme es el factor de aceptación más importante de todos.</li>
<li><strong>Mantén la cabeza centrada, con espacio por encima.</strong> La herramienta recorta desde el centro, así que una cabeza pegada al borde del encuadre se corta. Para una foto de EE. UU., tu cabeza (de la barbilla a la parte superior del pelo) debe medir de 1 a 1⅜ pulgadas: de 300 a 412 píxeles a 300 PPP.</li>
<li><strong>Mira a la cámara de frente, con expresión neutra y los ojos abiertos.</strong> Sin sonreír enseñando los dientes, sin inclinar la cabeza y sin pelo sobre los ojos. Las gafas se permiten en la mayoría de los países solo si no hay reflejos en las lentes: más seguro quitárselas.</li>
<li><strong>Parte de la foto original, no de una copia reguardada.</strong> Cada vez que se guarda un JPEG se pierde detalle; comprimir un archivo ya comprimido se ve peor con el mismo tamaño. Sube siempre la copia más fresca que tengas.</li>
<li><strong>Comprueba el límite de tu portal antes de elegir.</strong> La foto del visado online de EE. UU. (DS-160) debe ser un JPEG de entre 600×600 y 1200×1200 px y de menos de 240 KB; otros portales suelen limitar a 50, 100 o 200 KB. Elige el límite que indique tu formulario.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Subir tu foto de identidad a cualquier web «gratis».</strong> Muchas herramientas de fotos envían tu archivo a su servidor y no tienes ni idea de qué pasa después. Esta herramienta funciona por completo en tu dispositivo: comprueba eso en cualquier herramienta antes de confiarle una foto de identidad.</li>
<li><strong>Estirar una foto para que encaje.</strong> Aplastar una foto apaisada hasta convertirla en un cuadrado deforma la cara y la rechazan. Esta herramienta recorta hasta la forma adecuada en vez de estirar: recorta siempre, nunca estires.</li>
<li><strong>Usar un selfi hecho con el brazo extendido.</strong> Los selfis de cerca deforman la cara (nariz ancha, proporciones desiguales) y suelen fallar la regla del tamaño de la cabeza. Pide a alguien que haga la foto desde un metro y medio, o apoya el móvil y usa el temporizador.</li>
<li><strong>Enviar una foto con sombras o fondo de color.</strong> Una sombra en la pared detrás de ti o una pared de color crema pueden fallar la regla del fondo blanco liso. La luz brillante y uniforme sobre una pared blanca arregla ambas cosas.</li>
<li><strong>Volver a pasar la foto de pasaporte terminada por la herramienta.</strong> Recodificar un JPEG comprimido pierde más detalle cada vez. Comprime una sola vez, desde el original, y guarda la original.</li>
</ul>"""),
],
"faqs": [
("¿Cómo comprimo una foto para una solicitud de pasaporte?", "Sube tu foto aquí arriba, elige el tamaño de pasaporte de tu país (EE. UU. 2×2 pulg., Reino Unido/UE 35×45 mm, Canadá 50×70 mm) y escoge el límite de tamaño de archivo de tu portal (50, 100 o 200 KB). La herramienta recorta la foto a las dimensiones exactas del pasaporte y la comprime por debajo del límite, con la mejor calidad que siga cabiendo."),
("¿Qué tamaño en píxeles debe tener una foto de pasaporte?", "Con la resolución estándar de impresión de 300 PPP, una foto de pasaporte de EE. UU. (2×2 pulgadas) son 600×600 píxeles, una del Reino Unido o la UE (35×45 mm) son 413×531 píxeles y una de Canadá (50×70 mm) son 591×827 píxeles. Esta herramienta produce esos tamaños exactos en píxeles."),
("¿Cuál es el límite de tamaño de archivo para una foto de pasaporte?", "Depende del portal. La foto del visado online de EE. UU. (DS-160) debe ser un JPEG de entre 600×600 y 1200×1200 píxeles y de menos de 240 KB. Muchos otros portales de solicitud limitan las subidas a 50 KB, 100 KB o 200 KB. Elige el límite que indique tu formulario: esta herramienta comprime a 50, 100 o 200 KB."),
("¿Puedo usar una foto del móvil como foto de pasaporte?", "Sí, si cumple las normas: fondo blanco liso o casi blanco, la cara mirando directamente a la cámara con expresión neutra, sin sombras, sin reflejos en las gafas y con la cabeza del tamaño adecuado en el encuadre (EE. UU.: de 1 a 1⅜ pulgadas, 25–35 mm). Haz la foto contra una pared blanca lisa con luz brillante y uniforme, y luego usa esta herramienta para recortarla a las dimensiones exactas del pasaporte."),
("¿Qué fondo necesita una foto de pasaporte?", "Un fondo blanco liso o casi blanco, sin dibujos, objetos ni sombras. Esta herramienta cambia el tamaño y comprime tu foto, pero no puede cambiar el fondo: haz la foto contra una pared blanca lisa. Si tu foto tiene un fondo con demasiadas cosas, vuelve a hacerla en vez de intentar borrar el fondo."),
("¿El recorte cambiará el tamaño de mi cabeza en la foto?", "La herramienta recorta desde el centro de tu foto hasta la proporción del pasaporte, así que encuadra tu cabeza en el centro al hacer la foto, con algo de espacio por encima. Para una foto de EE. UU., tu cabeza (de la barbilla a la parte superior del pelo) debe medir de 1 a 1⅜ pulgadas: de 300 a 412 píxeles a 300 PPP. Si tu cabeza llena todo el encuadre, aléjate y vuelve a hacer la foto antes de subirla."),
("¿Mis fotos se suben a algún servidor?", "No. Todo ocurre dentro de tu navegador, usando el procesador de tu dispositivo. Tus fotos nunca salen de tu equipo, así que es seguro para fotos de pasaporte y de identidad."),
],
"related": [("comprimir-imagen-para-foto-de-visa", "Comprimir imagen para foto de visado"), ("comprimir-imagen-a-100kb", "Comprimir imagen a 100 KB"), ("comprimir-imagen-a-50kb", "Comprimir imagen a 50 KB"), ("compresor-de-imagenes", "Compresor de imágenes"), ("jpg-a-pdf", "JPG a PDF")],
}

ES_TOOLS["comprimir-imagen-para-foto-de-visa"] = {
"en_slug": "compress-image-for-visa-photo",
"name": "Comprimir imagen para foto de visado", "h1": "Comprimir imagen para foto de visado",
"title": "Comprimir imagen para foto de visado gratis | ToolNova",
"desc": "Convierte cualquier foto del móvil en una foto de visado del tamaño exacto — EE. UU. 2×2 pulg. (600×600 px), Schengen 35×45 mm (413×531 px), China 33×48 mm (390×567 px) — y comprímela por debajo del límite de tu portal. Gratis, al instante y 100 % local en tu navegador.",
"lead": "Convierte cualquier foto del móvil en una foto de visado del <strong>tamaño exacto que pide tu país</strong> — EE. UU. 2×2 pulg. (600×600 px), Schengen 35×45 mm (413×531 px), China 33×48 mm (390×567 px), e-visa de la India 2×2 pulg. (600×600 px), Canadá 50×70 mm (591×827 px) — comprimida por debajo del límite de tamaño de tu portal. Gratis, al instante y <strong>100 % local en tu navegador · sin registro</strong>.",
"sections": [
("Por qué se rechazan las fotos de visado",
"""<p>Las fotos de visado fallan por un motivo distinto al que la mayoría espera: <strong>cada país quiere un tamaño distinto</strong>. Una foto de 35×45 mm perfecta para un visado Schengen tiene el tamaño equivocado para un visado de EE. UU. (2×2 pulg.) y para uno de China (33×48 mm: más alta y estrecha que 35×45). Luego está el <strong>límite de tamaño de archivo</strong>: el formulario DS-160 de EE. UU. rechaza todo lo que supere 240 KB, el formulario online de China quiere entre 40 y 120 KB, y el portal normal de visados de la India pone el tope en 300 KB mientras su e-visa permite hasta 1 MB. Súmale la <strong>regla de antigüedad</strong> — EE. UU. y China exigen una foto tomada en los últimos 6 meses — y la <strong>regla de las gafas</strong> (la e-visa de la India rechaza fotos con gafas, incluso graduadas), y se entiende por qué una foto que sirvió para una solicitud falla en la siguiente. Esta página corrige el tamaño y el peso del archivo de forma automática; los consejos de abajo cubren el resto.</p>
<p>Los tamaños en píxeles salen del estándar de impresión de 300 PPP (puntos por pulgada). A 300 PPP, una pulgada son 300 píxeles y un milímetro son unos 11,81 píxeles. Así, una foto de visado de EE. UU. de 2×2 pulgadas son 600×600 px, una de visado Schengen de 35×45 mm son 413×531 px, una de visado de China de 33×48 mm son 390×567 px y una de visado de Canadá de 50×70 mm son 591×827 px. Los portales comprueban estos números, así que acertar de forma exacta importa más que acertar de forma aproximada.</p>"""),
("Tamaños de foto de visado por país",
"""<table class="legal">
  <tr><th>País / visado</th><th>Tamaño impreso</th><th>Píxeles a 300 PPP</th><th>Límite de tamaño de archivo</th></tr>
  <tr><td>Visado de EE. UU. (DS-160)</td><td>2 × 2 pulg. (51 × 51 mm)</td><td>600 × 600</td><td>JPEG, menos de 240 KB</td></tr>
  <tr><td>Visado Schengen</td><td>35 × 45 mm (1,38 × 1,77 pulg.)</td><td>413 × 531</td><td>Varía según el consulado</td></tr>
  <tr><td>Visado de China</td><td>33 × 48 mm (1,30 × 1,89 pulg.)</td><td>390 × 567</td><td>Formulario online: JPEG de 40–120 KB</td></tr>
  <tr><td>E-visa de la India</td><td>2 × 2 pulg. (51 × 51 mm)</td><td>600 × 600</td><td>JPEG, de 10 KB a 1 MB</td></tr>
  <tr><td>Visado normal de la India</td><td>2 × 2 pulg. (51 × 51 mm)</td><td>600 × 600</td><td>JPEG, de 10 KB a 300 KB</td></tr>
  <tr><td>Visado de Canadá</td><td>50 × 70 mm (1,97 × 2,76 pulg.)</td><td>591 × 827</td><td>Varía según el portal</td></tr>
  <tr><td>Visado del Reino Unido</td><td>35 × 45 mm (1,38 × 1,77 pulg.)</td><td>413 × 531</td><td>Varía según el portal</td></tr>
</table>"""),
("Cómo funciona la herramienta de foto de visado",
"""<ol>
<li>Elige el tipo de visado de tu país y haz clic en «Elige una foto» para seleccionar cualquier JPEG, PNG o WebP. El procesado empieza en cuanto carga la foto.</li>
<li>La herramienta recorta la foto desde el centro hasta la proporción del visado y luego la redimensiona al tamaño exacto en píxeles de ese país: 600×600 para EE. UU. y la India, 413×531 para Schengen y el Reino Unido, 390×567 para China, 591×827 para Canadá.</li>
<li>Después busca de mayor a menor calidad JPEG y se queda con la <em>mejor</em> calidad que siga cabiendo en el límite de tamaño que elegiste (50, 100, 200 o 240 KB — la ficha de 240 KB coincide con el máximo del DS-160 de EE. UU.). Las dimensiones exactas no se tocan nunca para alcanzar el tamaño: solo cambia la calidad.</li>
<li>Revisa el resultado — tamaño, dimensiones y vista previa lado a lado — y pulsa «Descargar foto de visado». Listo en segundos.</li>
</ol>
<p>La salida es JPEG porque la compresión PNG no tiene pérdida y no puede alcanzar un tamaño exacto de forma fiable. Tu foto se procesa por completo en tu navegador: no se sube, no se guarda y no la ve nadie.</p>"""),
("Un ejemplo resuelto",
"""<div class="example"><p>Necesitas una foto de visado de EE. UU. para el formulario DS-160. Tu foto del móvil: <strong>4032 × 3024 px y 4,2 MB</strong>.</p>
<p>Eliges «Visado EE. UU. · 2×2 pulg.» y el límite de 240 KB. La herramienta recorta el cuadrado central de tu foto — 3024 × 3024 px — y lo redimensiona a exactamente <strong>600 × 600 px</strong> (2 pulgadas a 300 PPP). Después busca la calidad JPEG: al 90 % el archivo queda en unos 36 KB, al 85 % en unos 28 KB, así que se queda con la calidad más alta por debajo de 240 KB y descargas una foto de visado de <strong>600 × 600 px y unos 36 KB</strong> — muy por debajo del tope del DS-160.</p>
<p>Para un visado de China, la misma foto se recortaría a la proporción más alta de 33:48 — unos 2080 × 3024 px desde el centro — y se redimensionaría a <strong>390 × 567 px</strong>. Tu cabeza debe medir 28–33 mm de alto en ese encuadre (331–390 px), con 3–5 mm (35–59 px) de espacio blanco por encima. La herramienta mantiene el archivo por debajo del objetivo que elegiste, dentro de la franja de 40–120 KB del formulario COVA — comprueba el tamaño que muestra la caja de estadísticas antes de subirlo. La misma foto, el mismo proceso de un clic, un tamaño exacto distinto. Tiempo total: unos segundos, sin instalar programas ni crear cuentas.</p></div>"""),
("Consejos para una foto de visado que acepten",
"""<ul>
<li><strong>Haz la foto contra una pared blanca lisa.</strong> La herramienta cambia el tamaño y comprime, pero no puede cambiar tu fondo. Una pared blanca con luz brillante y uniforme es el factor de aceptación más importante de todos, y China pide blanco puro de forma expresa.</li>
<li><strong>Mantén la cabeza centrada, con espacio por encima.</strong> La herramienta recorta desde el centro, así que una cabeza pegada al borde del encuadre se corta. Para un visado de EE. UU., tu cabeza (de la barbilla a la parte superior del pelo) debe medir de 1 a 1⅜ pulgadas: de 300 a 412 píxeles a 300 PPP. Para Schengen son 32–36 mm (378–425 px); para China, 28–33 mm (331–390 px).</li>
<li><strong>Usa una foto tomada en los últimos 6 meses.</strong> EE. UU. y China lo exigen. Una foto más antigua puede rechazarse aunque el tamaño sea perfecto: haz una foto nueva para el visado en lugar de reutilizar una foto de pasaporte vieja.</li>
<li><strong>Quítate las gafas para una e-visa de la India.</strong> El portal de la e-visa rechaza fotos con gafas, incluso con lentes graduadas transparentes. Otros países permiten las gafas solo si no hay reflejos en las lentes: más seguro quitárselas para cualquier foto de visado.</li>
<li><strong>Comprueba el límite de tu portal antes de elegir.</strong> El DS-160 de EE. UU. pone el tope en 240 KB; el formulario online de China quiere de 40 a 120 KB; la e-visa de la India permite de 10 KB a 1 MB, pero el portal normal de visados se detiene en 300 KB. Elige el límite que indique tu formulario: la ficha de 240 KB de arriba coincide con el máximo de EE. UU.</li>
<li><strong>Parte de la foto original, no de una copia reguardada.</strong> Cada vez que se guarda un JPEG se pierde detalle; comprimir un archivo ya comprimido se ve peor con el mismo tamaño. Sube siempre la copia más fresca que tengas.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Usar una foto de 35×45 mm para un visado de EE. UU.</strong> El tamaño Schengen no es el tamaño de EE. UU.: allí quieren un cuadrado de 2×2 pulgadas. Elige el tipo de visado de arriba y deja que la herramienta haga el tamaño exacto para ese país.</li>
<li><strong>Confundir China 33×48 mm con Schengen 35×45 mm.</strong> Se parecen, pero la de China es más alta y estrecha; una foto de 35×45 ya es demasiado ancha para el encuadre chino. Usa la ficha de China de arriba para un visado de China.</li>
<li><strong>Enviar una foto de más de 6 meses.</strong> EE. UU. y China comprueban la antigüedad. Una foto de la solicitud de pasaporte del año pasado no es una foto de visado, aunque tu cara no haya cambiado.</li>
<li><strong>Llevar gafas en una foto de e-visa de la India.</strong> El portal la rechaza sin más. Haz la foto sin gafas.</li>
<li><strong>Subir tu foto de visado a webs «gratis» al azar.</strong> Muchas herramientas de fotos envían tu archivo a su servidor y no tienes ni idea de qué pasa después. Esta herramienta funciona por completo en tu dispositivo: comprueba eso en cualquier herramienta antes de confiarle una foto de identidad.</li>
<li><strong>Estirar una foto para que encaje.</strong> Aplastar una foto apaisada hasta convertirla en un cuadrado deforma la cara y la rechazan. Esta herramienta recorta hasta la forma adecuada en vez de estirar: recorta siempre, nunca estires.</li>
<li><strong>Volver a pasar la foto de visado terminada por la herramienta.</strong> Recodificar un JPEG comprimido pierde más detalle cada vez. Comprime una sola vez, desde el original, y guarda la original.</li>
</ul>"""),
],
"faqs": [
("¿Cómo comprimo una foto para una solicitud de visado?", "Sube tu foto aquí arriba, elige el tipo de visado de tu país (EE. UU., Schengen, China, e-visa de la India o Canadá) y escoge el límite de tamaño de archivo de tu portal (50, 100, 200 o 240 KB). La herramienta recorta la foto a las dimensiones exactas del visado y la comprime por debajo del límite, con la mejor calidad que siga cabiendo."),
("¿Qué tamaño en píxeles debe tener una foto de visado?", "Depende del país. Con la resolución estándar de impresión de 300 PPP, una foto de visado de EE. UU. (2×2 pulgadas) son 600×600 píxeles, una de visado Schengen (35×45 mm) son 413×531 píxeles, una de visado de China (33×48 mm) son 390×567 píxeles y una de visado de Canadá (50×70 mm) son 591×827 píxeles. Esta herramienta produce esos tamaños exactos en píxeles."),
("¿Cuál es el límite de tamaño de archivo para una foto de visado de EE. UU.?", "La foto de visado online de EE. UU. (DS-160) debe ser un JPEG de entre 600×600 y 1200×1200 píxeles y de menos de 240 KB. Elige el objetivo de 240 KB de arriba y la herramienta comprime tu foto para que quepa, con la mejor calidad por debajo de ese límite."),
("¿Qué tamaño tiene una foto de visado de China?", "Una foto de visado de China es de 33×48 mm — 390×567 píxeles a 300 PPP — más alta y estrecha que la foto de 35×45 mm que usan la mayoría de los demás visados, así que una foto tamaño Schengen no encaja. La cabeza debe medir de 28 a 33 mm de alto (331–390 px), con 3–5 mm de espacio blanco por encima. El formulario online COVA acepta un JPEG de 354–420 × 472–560 px y de 40–120 KB."),
("¿Cuáles son los requisitos de la foto para la e-visa de la India?", "La foto de la e-visa de la India es un JPEG cuadrado, de 2×2 pulgadas (51×51 mm), de entre 10 KB y 1 MB; el portal normal de visados es más estricto, de 10 KB a 300 KB. El archivo digital debe ser cuadrado, de 350–1000 px por lado, con la cabeza de 25–35 mm de alto sobre un fondo blanco liso o claro. La foto de la e-visa debe tomarse sin gafas, incluso graduadas."),
("¿Puedo usar la misma foto para el pasaporte y el visado?", "Solo si coinciden el tamaño y las normas. Una foto de pasaporte de EE. UU. (2×2 pulg.) sirve para un visado de EE. UU., pero una foto de visado Schengen (35×45 mm) no sirve para un visado de EE. UU., y un visado de China necesita el tamaño distinto de 33×48 mm. Las fotos de visado también deben ser recientes — tomadas en los últimos 6 meses para EE. UU. y China — así que una foto de pasaporte más antigua puede rechazarse aunque el tamaño sea correcto. Ante la duda, haz una foto nueva para el visado con esta herramienta."),
("¿Mis fotos se suben a algún servidor?", "No. Todo ocurre dentro de tu navegador, usando el procesador de tu dispositivo. Tus fotos nunca salen de tu equipo, así que es seguro para fotos de visado y de identidad."),
],
"related": [("comprimir-imagen-para-foto-de-pasaporte", "Comprimir imagen para foto de pasaporte"), ("comprimir-imagen-a-100kb", "Comprimir imagen a 100 KB"), ("comprimir-imagen-a-200kb", "Comprimir imagen a 200 KB"), ("compresor-de-imagenes", "Compresor de imágenes")],
}

ES_TOOLS["contador-de-palabras-para-ensayos"] = {
"en_slug": "word-counter-for-essays",
"name": "Contador de palabras para ensayos", "h1": "Contador de palabras para ensayos",
"title": "Contador de palabras para ensayos gratis online | ToolNova",
"desc": "Contador de palabras para ensayos: fija tu límite (Common App 650, UC 350, beca 500) y observa en vivo las palabras, los caracteres, las oraciones y la zona del ±10 %. Gratis, sin registro y sin subir tu texto.",
"lead": "Pega tu ensayo, fija tu límite de palabras y observa el conteo en vivo: palabras, caracteres, oraciones, párrafos, tiempo de lectura y exactamente dónde estás frente a la zona del ±10 %. Pensado para Common App, UC, becas y ensayos de clase. Nada se sube: todo ocurre en tu navegador.",
"sections": [
("Por qué los ensayos necesitan su propio contador",
"""<p>Un contador genérico te dice cuántas palabras tienes. Un contador para ensayos te dice si estás <strong>dentro del límite</strong> — y ese es el número que importa. Los ensayos universitarios y de becas vienen con límites estrictos: el ensayo personal de Common App admite de <strong>250 a 650 palabras</strong>, cada pregunta de los Personal Insight de la UC se limita a <strong>350 palabras</strong> y la mayoría de los ensayos de beca piden unas <strong>500 palabras</strong>. Si te pasas, el portal puede cortarte el final; si te quedas muy corto, el ensayo puede leerse inacabado.</p>
<p>Los profesores añaden una segunda regla: la del <strong>±10 %</strong>. Muchos aceptan un ensayo dentro de un 10 % por encima o por debajo del límite, así que un ensayo de 650 palabras es seguro entre 585 y 715 palabras, y uno de 500 entre 450 y 550. Esta página incorpora esa zona en la propia herramienta: elige tu objetivo y la línea de estado te dice si estás por debajo, dentro o por encima de la zona, en vivo mientras escribes.</p>"""),
("Cómo usar el contador de palabras para ensayos",
"""<ol>
<li>Elige tu límite de palabras en las fichas — 250, 500, 650, 1.000, 1.500 o 3.000 — o escribe un límite personalizado. El preset de 650 corresponde a Common App; el de 350, a los ensayos de la UC.</li>
<li>Pega tu ensayo en el cuadro. El conteo se actualiza con cada tecla; no hay ningún botón de «contar» que pulsar.</li>
<li>Observa la línea de estado. Te dice cuántas palabras te faltan, si estás dentro de la zona del ±10 % o cuántas palabras debes recortar.</li>
<li>Recorta directamente en el cuadro. El conteo en vivo te mantiene honesto después de cada edición, así puedes parar en cuanto caes dentro de la zona.</li>
</ol>"""),
("Un ejemplo resuelto",
"""<div class="example"><p>Una estudiante escribe un primer borrador sobre cómo arregló la radio rota de su abuela. El borrador llega a <strong>812 palabras</strong> con un límite de <strong>650 palabras</strong>: es decir, <strong>162 palabras por encima, un 24,9 % de más</strong>. La línea de estado del contador lo dice claramente, y la zona del ±10 % para 650 palabras es 585–715, así que necesita recortar al menos 97 palabras solo para llegar a la parte superior de la zona.</p>
<p>Elimina un párrafo entero sobre el taller de reparaciones del barrio y otra oración que repite una idea. El borrador baja a 698 palabras: dentro de la zona. Una última revisión lo deja en 664. El ensayo terminado se lee en unos <strong>3,3 minutos</strong> (650 palabras a 200 palabras por minuto son 3,25 minutos) y tardaría unos <strong>5 minutos en leerse en voz alta</strong> a 130 palabras por minuto.</p>
<p>La misma medición funciona con un fragmento corto. Pega los dos primeros párrafos de ese borrador (escrito en inglés, como se exige en Common App) y el contador muestra <strong>144 palabras, 799 caracteres, 11 oraciones, 2 párrafos, 13,1 palabras por oración</strong>, un tiempo de lectura de menos de un minuto y una palabra más larga de <strong>«understanding» (13 letras)</strong>. Esas 13,1 palabras por oración son un ritmo sano para un ensayo: lo bastante largas para desarrollar una idea, lo bastante cortas para seguir siendo legibles.</p></div>"""),
("Límites habituales de palabras en ensayos",
"""<p>Estos son los límites con los que se encuentran los estudiantes con más frecuencia. Comprueba siempre primero tu propia tarea o portal: un máximo declarado vence a cualquier convención.</p>
<table class="legal"><tr><th>Tipo de ensayo</th><th>Límite habitual</th><th>Zona del ±10 %</th></tr>
<tr><td>Ensayo personal de Common App</td><td>250–650 palabras</td><td>585–715 con el máximo de 650</td></tr>
<tr><td>Pregunta Personal Insight de la UC (cada una)</td><td>350 palabras como máximo</td><td>315–385</td></tr>
<tr><td>Ensayo de Coalition Application</td><td>500–650 palabras</td><td>585–715 con el máximo de 650</td></tr>
<tr><td>Ensayo de beca</td><td>500 palabras (lo habitual)</td><td>450–550</td></tr>
<tr><td>Declaración de intenciones de posgrado</td><td>500–1.000 palabras</td><td>900–1.100 con 1.000</td></tr>
<tr><td>Ensayo de instituto / de clase</td><td>500–1.000 palabras</td><td>450–550 con 500</td></tr>
<tr><td>Respuesta corta / suplementaria</td><td>150–250 palabras</td><td>225–275 con 250</td></tr></table>
<p>Fíjate en el patrón: la zona es siempre un 10 % a cada lado del número indicado. Si tu profesor dice «500 palabras» sin mencionar ninguna tolerancia, trata 500 como el máximo y apunta a 480–500 en lugar de arriesgarte con 550.</p>"""),
("Consejos para alcanzar tu límite de palabras",
"""<ul>
<li><strong>Apunta al centro de la zona, no al borde.</strong> Quedarte en 640–660 con un límite de 650 deja margen por si un contador cuenta una o dos palabras distinto que el tuyo.</li>
<li><strong>Recorta por oraciones, no por palabras.</strong> Eliminar una oración débil quita 15–20 palabras sin dolor. Recortar palabras sueltas de cuarenta oraciones solo hace que el texto suene entrecortado.</li>
<li><strong>Lee el ensayo en voz alta.</strong> Cualquier cosa en la que tropieces suele ser una oración que se puede cortar o acortar, y el tiempo de lectura se muestra en vivo, así sabes cuánto dura.</li>
<li><strong>Vigila las palabras por oración.</strong> Un promedio de 12–18 palabras por oración se lee bien en un ensayo. Por encima de 25, divide las oraciones más largas: el ensayo se siente más ligero sin perder ni una sola idea.</li>
<li><strong>Cuenta el título.</strong> Si pegas el título en el mismo cuadro, cuenta. O déjalo fuera del conteo, o mantenlo dentro del límite.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Confiar en un solo conteo justo en el límite.</strong> Los contadores difieren en unas pocas palabras por los guiones, los números y los símbolos. Entregar justo con 650 palabras arriesga a que el contador del portal marque 652.</li>
<li><strong>Rellenar para llegar al límite.</strong> Los lectores huelen el relleno. Un ensayo ajustado de 560 palabras supera a uno inflado de 650 cada vez, y 560 está dentro de la zona del ±10 % de todas formas.</li>
<li><strong>Olvidar que los espacios cuentan como caracteres.</strong> Algunos portales limitan caracteres, no palabras. Este contador muestra ambas cifras, así que comprueba la que tu portal use de verdad.</li>
<li><strong>Pegar tu ensayo en una herramienta que lo sube a un servidor.</strong> Algunos contadores envían tu texto a un servidor. Este cuenta localmente en tu navegador, pero es un hábito que vale la pena revisar en cualquier sitio, sobre todo con un ensayo personal.</li>
</ul>"""),
],
"faqs": [
("¿Las universidades cuentan las palabras de mi ensayo de forma exacta?", "Sí, y la mayoría de los portales de solicitud cuentan por su cuenta. El cuadro de texto de Common App, por ejemplo, no te deja pegar más de 650 palabras en el ensayo personal. Distintos contadores pueden discrepar en unas pocas palabras — las palabras con guion, los números y los símbolos sueltos son los culpables habituales — así que procura quedarte un poco por debajo del límite en lugar de justo en él."),
("¿Qué pasa si mi ensayo supera el límite de palabras?", "Depende del portal. Common App simplemente corta todo lo que se pegue más allá de 650 palabras, así que tu final puede desaparecer sin aviso. Con un lector humano, un ensayo demasiado largo indica que ignoraste las instrucciones, y un lector cansado puede dejar de leer en el límite de todas formas. En cualquier caso, pasarte te cuesta más de lo que te aporta."),
("¿Qué es la regla del ±10 % en el conteo de palabras?", "Muchos profesores aceptan un ensayo dentro de un 10 % por encima o por debajo del límite indicado. Para un ensayo de 650 palabras eso significa de 585 a 715 palabras; para uno de 500 palabras, de 450 a 550. Es una convención habitual, no una regla universal: si tu tarea o tu portal indica un máximo estricto, manda el máximo estricto."),
("¿El título cuenta en el límite de palabras?", "Normalmente sí, si lo pegas en el mismo cuadro que el ensayo. El contador cuenta todo lo que hay en el cuadro, y el portal también. Si la solicitud tiene un campo separado para el título, el título no cuenta. Ante la duda, cuenta el título y mantente por debajo del límite de todas formas."),
("¿Cómo recorto palabras sin perder el sentido?", "Recorta oraciones enteras, no palabras sueltas. Elimina tu ejemplo más débil y luego cualquier oración que repita una idea ya dicha. Cambia las frases largas por otras cortas («debido al hecho de que» pasa a ser «porque»), quita los adverbios de relleno y usa la voz activa. Recortar un párrafo débil de 100 palabras supera a quitar dos palabras de cincuenta oraciones."),
("¿Mi ensayo se sube o se guarda en algún sitio?", "No. El conteo ocurre en tu navegador con JavaScript en el momento en que escribes, y la comprobación del objetivo se hace en la misma página. Cierra la pestaña y el texto desaparece: nada se transmite ni se guarda en ningún servidor."),
("¿Puedo usarlo para ensayos de solicitud universitaria?", "Sí: para eso está el preset de 650 palabras. Fija el objetivo en 650, pega tu borrador de Common App y la línea de estado te dice exactamente cuántas palabras te sobran o te faltan, y si estás dentro de la zona del ±10 % (585–715 palabras). El preset de 350 palabras corresponde a las preguntas Personal Insight de la UC."),
],
"related": [("contador-de-palabras", "Contador de palabras"), ("contador-caracteres-twitter", "Contador de caracteres de X (Twitter)"), ("contador-caracteres-instagram", "Contador de caracteres de Instagram"), ("conversor-mayusculas-minusculas", "Conversor de mayúsculas y minúsculas")],
}

ES_TOOLS["generador-de-contrasenas-de-16-caracteres"] = {
"en_slug": "16-character-password-generator",
"name": "Generador de contraseñas de 16 caracteres", "h1": "Generador de contraseñas de 16 caracteres",
"title": "Generador de contraseñas de 16 caracteres gratis | ToolNova",
"desc": "Genera una contraseña fuerte de 16 caracteres con mayúsculas, minúsculas, números y símbolos. Gratis, al instante y 100 % local, sin registro.",
"lead": "Una contraseña fuerte de 16 caracteres — mayúsculas, minúsculas, números y símbolos, con al menos uno de cada tipo — y una estimación honesta de su seguridad en lugar de una etiqueta vaga. Gratis, al instante, <strong>100 % local en tu navegador · sin registro</strong>. Pensada para las cuentas que importan: tu correo, tu banco y la contraseña maestra de tu gestor de contraseñas.",
"sections": [
("Por qué 16 caracteres es el punto ideal",
"""<p>Dieciséis caracteres está justo donde la comodidad y la seguridad dejan de pelearse. Ocho caracteres era el valor por defecto de antes, y ya no basta: una base de datos de contraseñas filtrada se puede atacar sin conexión a miles de millones de intentos por segundo, y una contraseña de 8 caracteres cae en unos siete días. Veinte o treinta caracteres son aún más fuertes, pero muchos sitios limitan la longitud, y teclear una cadena de 30 caracteres en un móvil cada mañana es lo que empuja a la gente a reutilizar una sola contraseña en todas partes. Dieciséis caracteres es lo bastante larga para que adivinarla quede fuera de la mesa — unos 120 billones de años contra el equipo más rápido — y a la vez cabe en el límite de longitud de casi todos los sitios importantes y se puede teclear.</p>
<p>También es la longitud en la que coinciden la mayoría de guías de seguridad. La guía de contraseñas del NIST (SP 800-63B) fija 8 caracteres como mínimo y anima a usar más; Microsoft y Google recomiendan 12 o más para las cuentas importantes, y 16 es la cifra que los creadores de gestores de contraseñas sugieren con más frecuencia como valor por defecto para las contraseñas generadas. La clave no es el número 16 en sí: es que la longitud vence a la astucia. Una cadena aleatoria de 16 caracteres es más fuerte que cualquier contraseña «ingeniosa» de 10 caracteres con sustituciones como @ por a, porque los atacantes prueban esas sustituciones primero.</p>"""),
("Cómo usar el generador de contraseñas de 16 caracteres",
"""<ol>
<li>Haz clic en «Generar nueva contraseña». Cada clic produce una contraseña nueva de 16 caracteres con al menos una mayúscula, una minúscula, un dígito y un símbolo.</li>
<li>Deja los símbolos activados, a menos que un sitio los rechace: añaden unos 9,6 bits de seguridad. Marca «Excluir caracteres ambiguos» si alguna vez tendrás que leer la contraseña en voz alta o teclearla desde una copia impresa, para que O, 0, l, 1 e I no aparezcan nunca.</li>
<li>Copia la contraseña directamente en tu gestor de contraseñas. No la memorices: ese es el trabajo del gestor. La única contraseña que sí debes memorizar es una frase de contraseña, no esta.</li>
<li>No la reutilices nunca. Genera una contraseña distinta de 16 caracteres para cada cuenta; así, una filtración en un sitio no puede convertirse jamás en un acceso no autorizado en otro.</li>
</ol>"""),
("Ejemplo práctico: las cuentas claras",
"""<div class="example"><p>Supón que la herramienta genera <strong>K7$mQ2!vX9#pL4&amp;z</strong> — 16 caracteres, cuatro mayúsculas, cuatro minúsculas, cuatro dígitos y cuatro símbolos (se muestra aquí solo como ejemplo del formato; nunca uses un ejemplo impreso como contraseña real). El conjunto de caracteres tiene 94 caracteres ASCII imprimibles, así que cada carácter vale log<sub>2</sub>(94) ≈ 6,55 bits, y 16 caracteres dan unos <strong>104,9 bits</strong> — 3,72 × 10<sup>31</sup> combinaciones posibles. La garantía de al menos un carácter de cada tipo cuesta bastante menos de 1 bit de ese total.</p>
<p>¿Qué significan 104,9 bits en la práctica? Contra un ataque sin conexión sobre una base de datos filtrada, donde un equipo de descifrado prueba unos 10.000 millones de intentos por segundo, probar todas las combinaciones llevaría unos <strong>120 billones de años</strong>. Contra un formulario de inicio de sesión que limita los intentos a 100 por segundo, llevaría unos <strong>1,2 × 10<sup>22</sup> años</strong>. Compáralo con las mismas cuentas en longitudes más cortas: 8 caracteres dan 52,4 bits y caen en unos <strong>7 días</strong> sin conexión; 12 caracteres dan 78,7 bits y duran unos <strong>1,5 millones de años</strong> sin conexión. El salto de 12 a 16 caracteres multiplica las combinaciones por unos 78 millones, y cuesta cuatro teclas.</p></div>"""),
("Cómo cambia el tiempo de descifrado según la longitud",
"""<table class="legal">
<tr><th>Longitud</th><th>Entropía (94 caracteres)</th><th>Combinaciones</th><th>Tiempo de descifrado sin conexión (10.000 millones de intentos/seg.)</th></tr>
<tr><td>8 caracteres</td><td>52,4 bits</td><td>6,1 × 10<sup>15</sup></td><td>~7 días</td></tr>
<tr><td>12 caracteres</td><td>78,7 bits</td><td>4,8 × 10<sup>23</sup></td><td>~1,5 millones de años</td></tr>
<tr><td><strong>16 caracteres</strong></td><td><strong>104,9 bits</strong></td><td><strong>3,7 × 10<sup>31</sup></strong></td><td><strong>~120 billones de años</strong></td></tr>
<tr><td>20 caracteres</td><td>131,1 bits</td><td>2,9 × 10<sup>39</sup></td><td>~9,2 × 10<sup>21</sup> años</td></tr>
</table>
<p>Cada fila supone una contraseña totalmente aleatoria de los 94 caracteres ASCII imprimibles. Una contraseña construida a partir de una palabra, un nombre o una fecha tiene mucha menos entropía de lo que su longitud sugiere, diga lo que diga la tabla.</p>"""),
("Consejos para contraseñas que de verdad te protejan",
"""<ul>
<li><strong>Deja que un gestor de contraseñas la recuerde.</strong> Una contraseña aleatoria de 16 caracteres no está pensada para memorizarse: para eso está el gestor. Memoriza exactamente una frase de contraseña fuerte, la maestra, y genera todo lo demás.</li>
<li><strong>Activa la autenticación en dos pasos (2FA)</strong> para el correo, la banca y las redes sociales. Una contraseña robada por sí sola ya no bastará para entrar.</li>
<li><strong>No reutilices nunca una contraseña.</strong> Cuando un sitio filtra datos, solo esa cuenta queda expuesta. Reutilizar es como una cuenta olvidada de un foro se convierte en una cuenta de correo hackeada.</li>
<li><strong>No «mejores» una contraseña generada.</strong> Cambiarla por tus iniciales, un año de nacimiento o una palabra que te guste reintroduce exactamente los patrones que los atacantes prueban primero. Úsala tal como se generó.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Usar un ejemplo impreso.</strong> El ejemplo de esta página y todos los ejemplos de libros o videos ya están en las listas de palabras de los atacantes. Genera una contraseña nueva en su lugar.</li>
<li><strong>Acortarla porque un sitio rechaza los símbolos.</strong> Si un sitio no acepta símbolos, mantén los 16 caracteres con letras y dígitos: eso sigue siendo unos 95,3 bits, mucho más fuerte que una contraseña corta con símbolos.</li>
<li><strong>Teclearla de memoria y equivocarse.</strong> Si tienes que teclear una contraseña a mano, usa primero la opción «Excluir caracteres ambiguos», para que O y 0, l y 1 no se puedan confundir nunca.</li>
<li><strong>Guardarla en una app de notas o en una foto.</strong> Las notas simples no están cifradas y se sincronizan en todas partes. Si aún no está en un gestor de contraseñas, escríbela en papel guardado en un lugar seguro, nunca en un mensaje de chat para ti mismo.</li>
</ul>"""),
],
"faqs": [
("¿Qué es una contraseña de 16 caracteres?", "Una contraseña de exactamente 16 caracteres de longitud. Esta herramienta la construye con las cuatro clases de caracteres — mayúsculas, minúsculas, dígitos y símbolos — y garantiza al menos un carácter de cada clase, así que cumple las reglas de complejidad que impone casi cualquier sitio."),
("¿Qué tan fuerte es una contraseña de 16 caracteres?", "Con los 94 caracteres ASCII imprimibles disponibles, una contraseña de 16 caracteres tiene unos 105 bits de entropía: 3,72 × 10^31 combinaciones posibles. Contra un equipo de descifrado sin conexión que prueba 10.000 millones de intentos por segundo, probar todas las combinaciones llevaría unos 120 billones de años. Contra un formulario de inicio de sesión que permite 100 intentos por segundo, llevaría unos 1,2 × 10^22 años. El límite honesto no es adivinarla: es la reutilización y el phishing."),
("¿Por qué 16 caracteres y no 8 o 12?", "Cada carácter extra multiplica las combinaciones por 94. Una contraseña de 8 caracteres con los mismos 94 caracteres tiene solo 52,4 bits — unas 6,1 × 10^15 combinaciones, que un equipo sin conexión a 10.000 millones de intentos por segundo agota en unos 7 días. Doce caracteres llegan a 78,7 bits, unos 1,5 millones de años sin conexión. Dieciséis caracteres llegan a 104,9 bits, unos 120 billones de años sin conexión. Pasar de 12 a 16 caracteres por sí solo multiplica las combinaciones por unos 78 millones, y cuesta cuatro teclas."),
("¿Una contraseña de 16 caracteres basta para el banco y el correo?", "Sí, si es única y aleatoria, y esta herramienta genera una nueva cada vez. Una contraseña aleatoria de 16 caracteres no se puede adivinar de forma realista, así que los riesgos reales para una cuenta bancaria o de correo son reutilizar la misma contraseña en otro sitio, las páginas de phishing y el malware. Combina la contraseña con la autenticación en dos pasos y no la reutilices en ningún otro sitio."),
("¿Puedo usar la contraseña de ejemplo de esta página?", "No. Cualquier contraseña impresa en una página web, en un libro o en un video ya está en las listas de palabras de los atacantes, incluido el ejemplo ilustrativo de esta página. El ejemplo existe solo para mostrar el formato. Haz siempre clic en Generar y usa una contraseña nueva que nunca haya aparecido en ningún sitio."),
("¿Debo incluir símbolos en mi contraseña?", "Sí, cuando el sitio los permite. Los símbolos amplían el conjunto de caracteres de 62 a 94, lo que añade unos 9,6 bits con 16 caracteres: de 95,3 bits a 104,9 bits. Si un sitio rechaza los símbolos, una contraseña de 16 caracteres con letras y dígitos sigue siendo fuerte, con unos 95 bits, así que no la acortes para compensar; mantén los 16 caracteres."),
("¿ToolNova ve o guarda mi contraseña?", "No. La generación ocurre por completo en tu dispositivo usando el generador aleatorio criptográficamente seguro de tu navegador. La contraseña nunca se transmite, se registra ni se guarda: cierra la pestaña y solo existirá donde tú la guardaste."),
],
"related": [("generador-de-contrasenas", "Generador de contraseñas"), ("generador-contrasenas-memorables", "Generador de contraseñas memorables"), ("contador-de-palabras", "Contador de palabras"), ("generador-codigo-qr", "Generador de código QR")],
}

UI_MAP["memorable-password-generator"] = [
    ("Your memorable password", "Tu contraseña memorable"),
    ("Capitalize each word (looks stronger, adds no real strength)", "Poner en mayúscula cada palabra (parece más fuerte, pero no añade seguridad real)"),
    ("Add a number at the end (+3.3 bits)", "Añadir un número al final (+3,3 bits)"),
    ("Add a symbol at the end (+3 bits)", "Añadir un símbolo al final (+3 bits)"),
    ("🔄 Generate New Passphrase", "🔄 Generar nueva frase de contraseña"),
    ("📋 Copy Passphrase", "📋 Copiar frase de contraseña"),
    ("Generate a passphrase first.", "Genera primero una frase de contraseña."),
    ("Copied to clipboard ✔", "Copiado al portapapeles ✔"),
    ("Hyphen (-)", "Guion (-)"),
    ("Underscore (_)", "Guion bajo (_)"),
    ("Dot (.)", "Punto (.)"),
    ("Strength: ", "Seguridad: "),
    ("Words: ", "Palabras: "),
    ("Separator", "Separador"),
    ("Options", "Opciones"),
    ("Space", "Espacio"),
    ("'Very strong'", "'Muy fuerte'"),
    ("'Strong'", "'Fuerte'"),
    ("'Fair'", "'Aceptable'"),
    ("'Weak'", "'Débil'"),
    (" bits of entropy (", " bits de entropía (lista de "),
    ("-word list, ", " palabras, "),
    (" words)", " palabras)"),
    ("about ", "unos "),
]

UI_MAP["compress-image-for-passport-photo"] = [
    ("Choose a photo (JPEG, PNG or WebP)", "Elige una foto (JPEG, PNG o WebP)"),
    ("Passport size", "Tamaño de pasaporte"),
    ("🇺🇸 US · 2×2 in", "🇺🇸 EE. UU. · 2×2 pulg."),
    ("🇬🇧 UK / EU · 35×45 mm", "🇬🇧 Reino Unido / UE · 35×45 mm"),
    ("🇮🇳 India · 2×2 in", "🇮🇳 India · 2×2 pulg."),
    ("🇨🇦 Canada · 50×70 mm", "🇨🇦 Canadá · 50×70 mm"),
    ("🇪🇺 Schengen Visa · 35×45 mm", "🇪🇺 Visado Schengen · 35×45 mm"),
    ('data-label="US 2×2 in"', 'data-label="EE. UU. 2×2 pulg."'),
    ('data-label="UK/EU 35×45 mm"', 'data-label="Reino Unido/UE 35×45 mm"'),
    ('data-label="India 2×2 in"', 'data-label="India 2×2 pulg."'),
    ('data-label="Canada 50×70 mm"', 'data-label="Canadá 50×70 mm"'),
    ('data-label="Schengen 35×45 mm"', 'data-label="Visado Schengen 35×45 mm"'),
    ("targetLabel='US 2×2 in'", "targetLabel='EE. UU. 2×2 pulg.'"),
    ("File-size limit", "Límite de tamaño de archivo"),
    ("🎯 100 KB target", "🎯 Objetivo: 100 KB"),
    ("Original size", "Tamaño original"),
    ("Saved", "Ahorrado"),
    ("Dimensions", "Dimensiones"),
    ("⬇️ Download Passport Photo", "⬇️ Descargar foto de pasaporte"),
    ("Choose a photo first.", "Elige primero una foto."),
    ("That file is not an image. Please choose a JPEG, PNG or WebP.", "Ese archivo no es una imagen. Elige un JPEG, PNG o WebP."),
    ("Making your ", "Preparando tu foto de pasaporte de "),
    (" passport photo (≤ ", " (≤ "),
    ("Smallest possible at the exact ", "El tamaño más pequeño posible con el tamaño exacto de "),
    (" size (", " ("),
    (" px) is ", " px) es de "),
    (" — above your ", " — por encima de tu límite de "),
    (" KB limit. Try a higher limit or crop the photo tighter before uploading.", " KB. Prueba con un límite mayor o recorta la foto más ajustada antes de subirla."),
    ("Passport photo ready: ", "Foto de pasaporte lista: "),
    (" (target ≤ ", " (objetivo ≤ "),
    (" KB) at quality ", " KB) con calidad "),
    ("Passport photo (", "Foto de pasaporte ("),
]

UI_MAP["compress-image-for-visa-photo"] = [
    ("Choose a photo (JPEG, PNG or WebP)", "Elige una foto (JPEG, PNG o WebP)"),
    ("Visa type", "Tipo de visado"),
    ('data-label="US Visa 2×2 in"', 'data-label="Visado EE. UU. 2×2 pulg."'),
    ('data-label="Schengen Visa 35×45 mm"', 'data-label="Visado Schengen 35×45 mm"'),
    ('data-label="China Visa 33×48 mm"', 'data-label="Visado China 33×48 mm"'),
    ('data-label="India e-Visa 2×2 in"', 'data-label="e-Visado India 2×2 pulg."'),
    ('data-label="Canada Visa 50×70 mm"', 'data-label="Visado Canadá 50×70 mm"'),
    ("🇺🇸 US Visa · 2×2 in", "🇺🇸 Visado EE. UU. · 2×2 pulg."),
    ("🇪🇺 Schengen Visa · 35×45 mm", "🇪🇺 Visado Schengen · 35×45 mm"),
    ("🇨🇳 China Visa · 33×48 mm", "🇨🇳 Visado China · 33×48 mm"),
    ("🇮🇳 India e-Visa · 2×2 in", "🇮🇳 e-Visado India · 2×2 pulg."),
    ("🇨🇦 Canada Visa · 50×70 mm", "🇨🇦 Visado Canadá · 50×70 mm"),
    ("File-size limit", "Límite de tamaño de archivo"),
    ("🎯 200 KB target", "🎯 Objetivo: 200 KB"),
    ("240 KB (US visa max)", "240 KB (máx. visado EE. UU.)"),
    ("Original size", "Tamaño original"),
    ("Visa size", "Tamaño del visado"),
    ("Saved", "Ahorrado"),
    ("Dimensions", "Dimensiones"),
    ('alt="Visa photo"', 'alt="Foto de visado"'),
    ("Visa photo (", "Foto de visado ("),
    ("⬇️ Download Visa Photo", "⬇️ Descargar foto de visado"),
    ("targetLabel='US Visa 2×2 in'", "targetLabel='Visado EE. UU. 2×2 pulg.'"),
    ("Choose a photo first.", "Elige primero una foto."),
    ("That file is not an image. Please choose a JPEG, PNG or WebP.", "Ese archivo no es una imagen. Elige un JPEG, PNG o WebP."),
    ("Making your ", "Preparando tu foto de visado de "),
    (" visa photo (≤ ", " (≤ "),
    ("Smallest possible at the exact ", "El tamaño más pequeño posible con el tamaño exacto de "),
    (" size (", " ("),
    (" px) is ", " px) es de "),
    (" — above your ", " — por encima de tu límite de "),
    (" KB limit. Try a higher limit or crop the photo tighter before uploading.", " KB. Prueba con un límite mayor o recorta la foto más ajustada antes de subirla."),
    ("Visa photo ready: ", "Foto de visado lista: "),
    (" (target ≤ ", " (objetivo ≤ "),
    (" KB) at quality ", " KB) con calidad "),
]

UI_MAP["word-counter-for-essays"] = [
    ('<label for="text">Your essay</label>', '<label for="text">Tu ensayo</label>'),
    ("Paste your essay here&hellip;", "Pega tu ensayo aquí&hellip;"),
    ("Word limit target", "Límite de palabras"),
    ("1,000", "1.000"),
    ("1,500", "1.500"),
    ("3,000", "3.000"),
    ('<label for="customTarget">Custom limit</label>', '<label for="customTarget">Límite personalizado</label>'),
    ("e.g. 750", "p. ej. 750"),
    ("<span>Words</span>", "<span>Palabras</span>"),
    ("<span>Characters</span>", "<span>Caracteres</span>"),
    ("<span>Sentences</span>", "<span>Oraciones</span>"),
    ("<span>Paragraphs</span>", "<span>Párrafos</span>"),
    ("<span>Words / sentence</span>", "<span>Palabras / oración</span>"),
    ("<span>Reading time</span>", "<span>Tiempo de lectura</span>"),
    ("<span>Longest word</span>", "<span>Palabra más larga</span>"),
    ("Copy essay", "Copiar ensayo"),
    ("Clear text", "Limpiar texto"),
    ("Set your limit above, then paste your essay.", "Elige un límite arriba y luego pega tu ensayo."),
    (" words to go to reach the \\u00b110% zone (", " palabras faltan para llegar a la zona del \\u00b110 % ("),
    (" words).", " palabras)."),
    ("\\u2713 Inside the \\u00b110% zone (", "\\u2713 Dentro de la zona del \\u00b110 % ("),
    (" words) for a ", " palabras) con un límite de "),
    ("-word limit.", " palabras."),
    (" words over the ", " palabras por encima del límite de "),
    ("-word limit \\u2014 cut ", " palabras \\u2014 recorta "),
    (" to reach the zone.", " para llegar a la zona."),
]

UI_MAP["16-character-password-generator"] = [
    ("Your 16-character password", "Tu contraseña de 16 caracteres"),
    ("Strength: ", "Seguridad: "),
    ("Options", "Opciones"),
    ("Include symbols (!@#$%…)", "Incluir símbolos (!@#$%…)"),
    ("Exclude ambiguous characters (O, 0, l, 1, I)", "Excluir caracteres ambiguos (O, 0, l, 1, I)"),
    ("🔄 Generate New Password", "🔄 Generar nueva contraseña"),
    ("📋 Copy Password", "📋 Copiar contraseña"),
    ("Generate a password first.", "Genera una contraseña primero."),
    ("Copied to clipboard ✔", "Copiado al portapapeles ✔"),
    ("'Very strong'", "'Muy fuerte'"),
    ("'Strong'", "'Fuerte'"),
    ("'Fair'", "'Aceptable'"),
    ("'Weak'", "'Débil'"),
    ("'about '+b+' bits of entropy ('", "'unos '+b+' bits de entropía ('"),
    (" possible characters, 16 characters)", " caracteres posibles, 16 caracteres)"),
]


ES_TOOLS["ordenar-lineas-alfabeticamente"] = {
"en_slug": "sort-lines-alphabetically",
"name": "Ordenar líneas alfabéticamente", "h1": "Ordenar líneas alfabéticamente",
"title": "Ordenar líneas alfabéticamente gratis online | ToolNova",
"desc": "Ordena líneas alfabéticamente gratis online: pega una lista y ordénala de la A a la Z o de la Z a la A, por longitud o al azar. Sin registro ni subidas.",
"lead": "Pega cualquier lista (nombres, productos, palabras clave, nombres de archivo) y ponla en orden con un clic: de la A a la Z, de la Z a la A, de la más corta a la más larga, al revés o mezclada al azar. El orden natural de los números viene activado, así que «Artículo 2» queda antes que «Artículo 10», como espera cualquier persona. Gratis, al instante, <strong>100 % local en tu navegador · sin registro</strong>.",
"sections": [
("Por qué una lista desordenada te hace perder tiempo",
"""<p>Una lista desordenada esconde cosas. Un nombre que jurarías que está en la lista de invitados no aparece, así que se añade otra vez. Un producto que ya está en el catálogo se crea por segunda vez con una ortografía ligeramente distinta. Una lista de palabras clave reunida de tres herramientas tiene el mismo término en cuatro sitios, y nadie se da cuenta hasta que el informe sale raro. Ordenar es la auditoría más barata que existe: en cuanto las líneas iguales o casi iguales quedan una junto a otra, los duplicados, las erratas y los huecos se ven de un vistazo.</p>
<p>Las hojas de cálculo pueden ordenar, pero solo después de pegar la lista, encontrar el menú correcto y convencer al cuadro de ordenación de que tu primera fila no es un encabezado. Esta página se salta todo eso: pegar, hacer clic, copiar. Y como el trabajo se hace en tu navegador, una lista de clientes o una lista de precios sin publicar nunca sale de tu dispositivo. Además, la ordenación sigue las reglas del español: la «ñ» va después de la «n» y las tildes no descolocan una palabra, así que «árbol» queda con las aes y «ñandú» justo después de «naranja».</p>"""),
("Cómo ordenar una lista alfabéticamente",
"""<ol>
<li>Pega tu lista en el cuadro, un elemento por línea. Una columna copiada de Excel o de Google Sheets se pega exactamente en ese formato.</li>
<li>Elige un orden. De la A a la Z es el predeterminado; de la Z a la A, de la más corta a la más larga, de la más larga a la más corta, invertir y mezclar están en el mismo menú.</li>
<li>Deja activado el orden natural de los números si tus líneas contienen números (Artículo 2, Artículo 10, Sala 9, Sala 12). Marca «Eliminar duplicados» si las repeticiones deben quedar en una sola copia.</li>
<li>Pulsa «Ordenar líneas», revisa los contadores de primera y última línea, y copia el resultado de vuelta a su sitio.</li>
</ol>"""),
("Un ejemplo resuelto",
"""<div class="example"><p>Una lista de almacén llega con 9 líneas: <strong>zapato, manzana, Artículo 10, Artículo 2, Plátano, manzana, naranja, una línea vacía y cereza</strong>. Con «Quitar espacios», «Eliminar líneas vacías» y «Eliminar duplicados» marcados, y el orden natural de los números activado, el resultado ordenado tiene 7 líneas: <strong>Artículo 2, Artículo 10, cereza, manzana, naranja, Plátano, zapato</strong>. Puedes reproducirlo con el botón «Probar una lista de ejemplo».</p>
<p>Tres detalles de ese resultado merecen atención. El duplicado «manzana» y la línea vacía han desaparecido, así que 9 líneas de entrada se convierten en 7 de salida. Las mayúsculas no han distorsionado el orden: «cereza» en minúscula va antes que «Plátano» con mayúscula, porque la comparación ignora las mayúsculas. Y «Artículo 2» está antes que «Artículo 10»: sin el orden natural, una ordenación carácter a carácter pondría Artículo 10 primero, porque lee el dígito 1 antes que el dígito 2. Ese único ajuste es la diferencia entre una lista ordenada como la lee un ordenador y una ordenada como la lee una persona.</p></div>"""),
("Qué orden deberías elegir",
"""<ul>
<li><strong>De la A a la Z:</strong> el predeterminado para listas de nombres, índices, menús, glosarios y todo lo que un lector vaya a buscar por la primera letra.</li>
<li><strong>De la Z a la A:</strong> para revisar el final de una lista o presentar los elementos deliberadamente al revés.</li>
<li><strong>De la más corta a la más larga (o al revés):</strong> investigación de palabras clave (los términos cortos se separan de las frases largas), detectar entradas truncadas o encontrar la única línea sospechosamente larga de un archivo importado. Los empates se resuelven de la A a la Z.</li>
<li><strong>Invertir el orden actual:</strong> dar la vuelta a una lista cronológica para que lo más reciente quede arriba, sin cambiar nada más.</li>
<li><strong>Mezclar al azar:</strong> sortear nombres, aleatorizar el orden de un cuestionario o romper una lista agrupada según quién la escribió. Cada clic vuelve a mezclar.</li>
</ul>"""),
("Errores comunes al ordenar que debes evitar",
"""<ul>
<li><strong>Espacios al principio.</strong> Una línea que empieza con un espacio se ordena antes que cualquier letra en la mayoría de herramientas. «Quitar espacios» viene activado aquí justo por eso: déjalo activado con datos pegados.</li>
<li><strong>Esperar orden por apellido con nombres completos.</strong> «Ada Lovelace» se ordena por la A, no por la L. Si necesitas orden por apellido, pon primero los apellidos («Lovelace, Ada») antes de ordenar.</li>
<li><strong>Ordenar números como texto.</strong> 100, 20 y 3 se ordenan como 100, 20, 3 alfabéticamente. El orden natural arregla los números dentro de las líneas, y una lista de números puros también queda bien con él activado (3, 20, 100).</li>
<li><strong>Olvidar el artículo.</strong> «El Quijote» se ordena por la E. Las bibliotecas lo archivan por la Q: si eso importa, mueve el artículo al final («Quijote, El») primero.</li>
<li><strong>Sobrescribir tu única copia.</strong> Ordena en el cuadro de salida, comprueba el número de líneas y luego sustituye el original. Los contadores hacen que esa comprobación sea un vistazo.</li>
</ul>"""),
],
"faqs": [
("¿Cómo ordeno una lista alfabéticamente online?", "Pega un elemento por línea, deja el orden de la A a la Z y pulsa «Ordenar líneas». La lista ordenada aparece en el cuadro de salida, lista para copiarla de vuelta a una hoja de cálculo, un documento o una app. No se sube nada: la ordenación ocurre en tu navegador."),
("¿Cuál es la diferencia entre ordenar de la A a la Z y de la Z a la A?", "De la A a la Z pone la A primero y la Z al final, que es lo que usan normalmente los índices, los menús y las listas de nombres. De la Z a la A es justo lo contrario, útil para listas tipo cuenta atrás, para revisar el final de una lista ordenada o para detectar entradas que empiezan por letras tardías."),
("¿Por qué «Artículo 10» va antes que «Artículo 2» en algunas herramientas?", "La ordenación alfabética simple compara carácter a carácter, así que lee el 1 de Artículo 10 antes que el 2 de Artículo 2 y pone Artículo 10 primero. Activa aquí el orden natural de los números y los números dentro de las líneas se comparan como números, así que Artículo 2 queda correctamente antes que Artículo 10."),
("¿Las mayúsculas y las tildes afectan al orden?", "No. La ordenación aquí no distingue mayúsculas de minúsculas, así que manzana, Plátano y cereza se ordenan por sus letras, y las tildes tampoco descolocan: «árbol» queda con las aes. La «ñ» sí es una letra propia y va después de la «n», como en el diccionario. Tus mayúsculas originales se conservan en el resultado: solo el orden se decide ignorándolas."),
("¿Puede eliminar líneas duplicadas mientras ordena?", "Sí. Marca «Eliminar duplicados» y las líneas repetidas se descartan antes de ordenar, quedándose una copia de cada una. Si necesitas más control sobre los duplicados (por ejemplo, ignorar mayúsculas al decidir qué cuenta como repetición), usa la herramienta específica de eliminar líneas duplicadas."),
("¿Puedo ordenar una columna copiada de Excel o Google Sheets?", "Sí. Copiar una columna de una hoja de cálculo te da un valor por línea, que es exactamente el formato que espera esta herramienta. Ordena aquí, copia el resultado y pégalo de vuelta en la columna. Las celdas vacías se convierten en líneas vacías, que la opción «Eliminar líneas vacías» descarta."),
("¿Mi lista se sube o se guarda en algún sitio?", "No. La lista se procesa localmente en tu navegador y desaparece al cerrar la pestaña, así que es seguro usarla con nombres de clientes, listas de correos y otros datos privados."),
],
"related": [("eliminar-lineas-duplicadas", "Eliminar líneas duplicadas"), ("conversor-mayusculas-minusculas", "Conversor de mayúsculas y minúsculas"), ("contador-de-palabras", "Contador de palabras"), ("generador-lorem-ipsum", "Generador de Lorem Ipsum"), ("formateador-json", "Formateador JSON"), ("eliminar-saltos-de-linea", "Eliminar saltos de línea")],
}

UI_MAP["sort-lines-alphabetically"] = [
    ("Paste your list (one item per line)", "Pega tu lista (un elemento por línea)"),
    ("Zebra&#10;apple&#10;Item 10&#10;Item 2&#10;Banana", "zapato&#10;manzana&#10;Artículo 10&#10;Artículo 2&#10;Plátano"),
    ('<label for="mode" style="margin-top:14px">Order</label>', '<label for="mode" style="margin-top:14px">Orden</label>'),
    ("A → Z (alphabetical)", "A → Z (alfabético)"),
    ("Z → A (reverse alphabetical)", "Z → A (alfabético inverso)"),
    ("Shortest line first", "Primero la línea más corta"),
    ("Longest line first", "Primero la línea más larga"),
    ("Reverse the current order", "Invertir el orden actual"),
    ("Shuffle (random order)", "Mezclar (orden aleatorio)"),
    ("Natural number order (2 before 10)", "Orden natural de los números (2 antes que 10)"),
    ("Remove duplicates", "Eliminar duplicados"),
    ("Trim spaces", "Quitar espacios"),
    ("Remove blank lines", "Eliminar líneas vacías"),
    ("↕️ Sort Lines", "↕️ Ordenar líneas"),
    ("📋 Copy Result", "📋 Copiar resultado"),
    ("Try a Sample List", "Probar una lista de ejemplo"),
    ('<button class="btn alt" id="clearBtn">Clear</button>', '<button class="btn alt" id="clearBtn">Limpiar</button>'),
    ("Lines in", "Líneas de entrada"),
    ("Lines out", "Líneas de salida"),
    ("First line", "Primera línea"),
    ("Last line", "Última línea"),
    ('<label for="output" style="margin-top:16px">Sorted list</label>', '<label for="output" style="margin-top:16px">Lista ordenada</label>'),
    ("Your sorted list will appear here…", "Tu lista ordenada aparecerá aquí…"),
    ("a.localeCompare(b,undefined,", "a.localeCompare(b,'es',"),
    ("Done ✔ ", "Hecho ✔ "),
    (" lines sorted.", " líneas ordenadas."),
    ("Nothing to copy yet — sort a list first.", "Nada que copiar todavía: primero ordena una lista."),
    ("Sorted list copied ✔", "Lista ordenada copiada ✔"),
    (r"inp.value='Zebra\napple\nItem 10\nItem 2\nBanana\napple\nMango\n\nCherry';",
     r"inp.value='zapato\nmanzana\nArtículo 10\nArtículo 2\nPlátano\nmanzana\nnaranja\n\ncereza';"),
]


ES_TOOLS["codificador-decodificador-url"] = {
"en_slug": "url-encoder-decoder",
"name": "Codificador y decodificador de URL", "h1": "Codificador y decodificador de URL",
"title": "Codificador y decodificador de URL gratis | ToolNova",
"desc": "Codifica y decodifica URL online gratis: convierte espacios, tildes y símbolos en códigos %20 y viceversa, para enlaces y parámetros. Sin registro.",
"lead": "Pega un texto, un valor de búsqueda o una dirección completa y conviértelo al instante: los espacios se vuelven <strong>%20</strong>, la «ñ» se vuelve <strong>%C3%B1</strong> y cualquier código de porcentaje vuelve a ser texto legible al decodificar. Cuatro modos —un valor, la URL completa, datos de formulario y decodificar— para que elijas justo el que necesita tu enlace. Gratis, al instante, <strong>100 % local en tu navegador · sin registro</strong>.",
"sections": [
("Por qué una URL no puede llevar espacios ni tildes tal cual",
"""<p>Una dirección web es una instrucción, no una frase. Caracteres como <strong>/ ? &amp; = #</strong> tienen un trabajo dentro de ella: separan la ruta de los parámetros, un parámetro de otro, el nombre del valor. Si tu texto contiene esos mismos caracteres como datos —una búsqueda como «camiseta roja &amp; azul», por ejemplo— el navegador no puede saber si ese <strong>&amp;</strong> separa dos parámetros o forma parte de lo que buscas. La codificación de URL (también llamada <em>percent-encoding</em>) resuelve el conflicto sustituyendo cada carácter problemático por un código <strong>%</strong> seguido de dos dígitos hexadecimales: el espacio se convierte en <strong>%20</strong>, el <strong>&amp;</strong> en <strong>%26</strong> y el <strong>?</strong> en <strong>%3F</strong>.</p>
<p>Con el español el problema es doble. La «ñ», las vocales con tilde y la «ü» no existen en el alfabeto básico de una URL, así que viajan como sus bytes UTF-8, cada uno con su propio código: «niño» se convierte en <strong>ni%C3%B1o</strong> porque la «ñ» ocupa dos bytes. Por eso un enlace copiado de un navegador a veces llega lleno de códigos raros donde antes decía «menú del día»: no está roto, está codificado. Esta herramienta hace el camino de ida y el de vuelta, sin enviar tu texto a ningún servidor.</p>"""),
("Qué modo deberías elegir",
"""<ul>
<li><strong>Codificar un valor:</strong> para un solo dato que irá dentro de una URL —el texto de una búsqueda, un nombre, un asunto de correo en un enlace <em>mailto:</em>—. Todo lo que no sea letra, número o unos pocos signos seguros se codifica, incluidos <strong>: / ? &amp; =</strong>. Es el modo correcto el 90 % de las veces.</li>
<li><strong>Codificar la URL completa:</strong> cuando ya tienes la dirección montada y solo quieres arreglar los espacios y las tildes. Los caracteres estructurales (<strong>: / ? &amp; = #</strong>) se quedan como están para que el enlace siga funcionando.</li>
<li><strong>Codificar datos de formulario:</strong> el formato que usan los formularios web al enviarse: los espacios se convierten en <strong>+</strong> en lugar de %20, y signos como <strong>! ' ( ) *</strong> también se codifican. Úsalo si estás construyendo a mano el cuerpo de un envío o depurando uno.</li>
<li><strong>Decodificar:</strong> el camino inverso. Pega una cadena con códigos % y recupera el texto original. Si la cadena viene de un formulario, marca la casilla para que el <strong>+</strong> se lea como espacio.</li>
</ul>"""),
("Un ejemplo resuelto",
"""<div class="example"><p>Imagina que tu tienda recibe la búsqueda <strong>camiseta roja &amp; azul</strong> y quieres ponerla en un enlace. Codificada como un valor queda <strong>camiseta%20roja%20%26%20azul</strong>: cada espacio es %20 y el &amp; es %26, así que el servidor recibe un solo parámetro intacto. Si en cambio pegas la dirección completa <strong>https://ejemplo.com/buscar?q=camiseta roja</strong> y usas el modo de URL completa, obtienes <strong>https://ejemplo.com/buscar?q=camiseta%20roja</strong> —solo se codifica el espacio y la estructura del enlace sobrevive—. Puedes reproducir ambos con el botón «Probar un ejemplo» y cambiando el modo.</p>
<p>Con tildes pasa lo mismo, solo que cada letra acentuada genera dos códigos: <strong>menú del día — 50% dto.</strong> se convierte en <strong>men%C3%BA%20del%20d%C3%ADa%20%E2%80%94%2050%25%20dto.</strong> Fíjate en tres cosas: la «ú» es %C3%BA y la «í» es %C3%AD (dos bytes UTF-8 cada una), el guión largo «—» ocupa tres códigos, y el signo % literal también se codifica como %25, porque si no, al decodificar se confundiría con el inicio de un código. Al decodificar esa cadena recuperas el texto exacto, tilde a tilde.</p></div>"""),
("Cómo codificar o decodificar paso a paso",
"""<ol>
<li>Pega tu texto o tu dirección en el cuadro de arriba. La conversión es en vivo: no hay que pulsar ningún botón para ver el resultado.</li>
<li>Elige el modo según lo que tengas entre manos: un valor suelto, una URL completa, datos de formulario o una cadena ya codificada que quieres leer.</li>
<li>Si vas a decodificar datos que vienen de un formulario (donde los espacios viajan como +), marca la casilla correspondiente antes de copiar el resultado.</li>
<li>Revisa los contadores —caracteres de entrada, de salida y número de códigos de porcentaje— y pulsa «Copiar resultado». El botón «Usar el resultado como entrada» te permite encadenar la operación contraria para comprobar que ida y vuelta coinciden.</li>
</ol>"""),
("Errores comunes al codificar URL que debes evitar",
"""<ul>
<li><strong>Codificar la URL completa como si fuera un valor.</strong> Si codificas <strong>https://ejemplo.com/buscar?q=camiseta roja</strong> en modo valor, obtienes <strong>https%3A%2F%2Fejemplo.com%2Fbuscar%3Fq%3Dcamiseta%20roja</strong>, que ya no es un enlace que se pueda abrir: es un dato para meter dentro de otro enlace. Para una dirección que debe seguir funcionando, usa el modo de URL completa.</li>
<li><strong>Codificar dos veces.</strong> Si una cadena ya codificada vuelve a pasar por el codificador, cada % se convierte en %25 y <strong>camiseta%20roja</strong> se transforma en <strong>camiseta%2520roja</strong>, que al decodificar una vez sigue mostrando %20. Si ves %25 por todas partes, casi seguro que algo se codificó dos veces.</li>
<li><strong>Confundir + con espacio fuera de los formularios.</strong> En la ruta de una URL, el + es un signo más literal; solo significa espacio en los datos de formulario y en la parte de parámetros. Por eso la decodificación de + es una casilla opcional y no el comportamiento por defecto.</li>
<li><strong>Creer que codificar es cifrar.</strong> Cualquiera puede decodificar una URL en un segundo —esta misma página lo hace—. Nunca metas contraseñas ni datos sensibles en un enlace pensando que los códigos % los ocultan.</li>
<li><strong>Recortar la cadena al copiar.</strong> Un código incompleto al final, como un %2 suelto o un % sin sus dos dígitos, hace que la decodificación falle. Si la herramienta te avisa de un código incompleto, revisa el principio y el final de lo que pegaste.</li>
</ul>"""),
],
"faqs": [
("¿Qué significa %20 en una URL?", "Es un espacio codificado. Las URL no pueden contener espacios literales, así que cada espacio se sustituye por %20, que es el código hexadecimal del carácter espacio. Al decodificar, %20 vuelve a ser un espacio normal."),
("¿Cuál es la diferencia entre codificar un valor y codificar la URL completa?", "Codificar un valor trata todo el texto como un dato y codifica también los signos estructurales como : / ? &amp; =, para que pueda ir dentro de un parámetro sin romper el enlace. Codificar la URL completa respeta esos signos y solo arregla espacios, tildes y demás caracteres no permitidos, para que la dirección siga funcionando como enlace."),
("¿Por qué la «ñ» se convierte en %C3%B1 y no en un solo código?", "Porque la codificación de URL trabaja byte a byte sobre el texto en UTF-8, y la «ñ» ocupa dos bytes en UTF-8. Cada byte se escribe como su propio código: %C3 y %B1. Lo mismo ocurre con las vocales con tilde: la «á» es %C3%A1 y la «ú» es %C3%BA."),
("¿Cuándo se usa + en lugar de %20 para los espacios?", "En los datos que envía un formulario web (el formato application/x-www-form-urlencoded) y, por costumbre, en la parte de parámetros de muchas URL. En la ruta de la dirección, en cambio, el espacio debe ser %20 y el + significa un signo más literal. El modo «datos de formulario» de esta herramienta produce la variante con +; el modo valor produce %20."),
("¿Cómo decodifico una URL llena de códigos %?", "Elige el modo «Decodificar», pega la cadena y el texto original aparece al instante. Si la cadena viene de un formulario y los espacios están como +, marca la casilla «tratar + como espacio» para que también se conviertan."),
("¿Por qué me dice que el texto no se pudo decodificar?", "Casi siempre porque la cadena está recortada o contiene un código incompleto: un % sin sus dos dígitos hexadecimales, como %2 al final, o un % literal que no se codificó como %25. Revisa que hayas copiado la cadena completa y vuelve a intentarlo."),
("¿Codificar una URL la hace segura o privada?", "No. La codificación de URL solo adapta el texto al formato que acepta una dirección web; cualquiera puede revertirla al instante. No pongas contraseñas, tokens ni datos personales en un enlace esperando que los códigos % los protejan."),
],
"related": [("codificador-decodificador-base64", "Codificador y decodificador Base64"), ("formateador-json", "Formateador JSON"), ("conversor-mayusculas-minusculas", "Conversor de mayúsculas y minúsculas"), ("eliminar-lineas-duplicadas", "Eliminar líneas duplicadas"), ("ordenar-lineas-alfabeticamente", "Ordenar líneas alfabéticamente")],
}

UI_MAP["url-encoder-decoder"] = [
    ("Paste text or a URL", "Pega un texto o una URL"),
    ("https://example.com/search?q=red shoes &amp; socks", "https://ejemplo.com/buscar?q=camiseta roja &amp; azul"),
    ('<label for="mode" style="margin-top:14px">Mode</label>', '<label for="mode" style="margin-top:14px">Modo</label>'),
    ("Encode component — one value (spaces → %20)", "Codificar un valor — un solo dato (espacios → %20)"),
    ("Encode full URL — keep : / ? &amp; = # working", "Codificar la URL completa — mantener : / ? &amp; = #"),
    ("Encode form data — spaces → +", "Codificar datos de formulario — espacios → +"),
    ("Decode — percent codes back to text", "Decodificar — de códigos % a texto"),
    ("When decoding, treat + as a space (form data)", "Al decodificar, tratar + como espacio (datos de formulario)"),
    ("🔗 Convert", "🔗 Convertir"),
    ("📋 Copy Result", "📋 Copiar resultado"),
    ("⇅ Use Result as Input", "⇅ Usar el resultado como entrada"),
    ("Try a Sample", "Probar un ejemplo"),
    ('<button class="btn alt" id="clearBtn">Clear</button>', '<button class="btn alt" id="clearBtn">Limpiar</button>'),
    ("<span>Characters in</span>", "<span>Caracteres de entrada</span>"),
    ("<span>Characters out</span>", "<span>Caracteres de salida</span>"),
    ("<span>Percent codes</span>", "<span>Códigos de porcentaje</span>"),
    ('<label for="output" style="margin-top:16px">Result</label>', '<label for="output" style="margin-top:16px">Resultado</label>'),
    ("Your encoded or decoded text will appear here…", "Tu texto codificado o decodificado aparecerá aquí…"),
    ("That text could not be decoded — check for incomplete percent codes like %2 or a lone %.", "Ese texto no se pudo decodificar: revisa si hay códigos incompletos como %2 o un % suelto."),
    ("Done ✔", "Hecho ✔"),
    ("inp.value='https://example.com/search?q=red shoes & socks';", "inp.value='https://ejemplo.com/buscar?q=camiseta roja & azul';"),
    ("Nothing to copy yet — convert something first.", "Nada que copiar todavía: primero convierte algo."),
    ("Result copied ✔", "Resultado copiado ✔"),
]




ES_TOOLS["eliminar-saltos-de-linea"] = {
"en_slug": "remove-line-breaks",
"name": "Eliminar saltos de línea", "h1": "Eliminar saltos de línea",
"title": "Eliminar saltos de línea gratis online | ToolNova",
"desc": "Elimina los saltos de línea de un texto gratis online: une las líneas cortadas de un PDF o correo en párrafos limpios, o crea una lista con comas. Sin registro.",
"lead": "Pega un texto copiado de un PDF, un correo o una hoja de cálculo y vuelve a unir las líneas cortadas en párrafos limpios, al instante y en tu navegador. Conserva las líneas en blanco entre párrafos, aplana todo a una sola línea o convierte una lista en una línea separada por comas. Gratis, al instante, <strong>100 % local en tu navegador · sin registro</strong>.",
"sections": [
("Por qué el texto copiado llega cortado",
"""<p>Copias un párrafo de un PDF, lo pegas en un correo y llega troceado en líneas cortas que terminan a mitad de frase. No es un error tuyo al copiar. Un PDF no guarda párrafos: guarda líneas de texto colocadas en posiciones exactas de la página, porque su trabajo es verse igual en todas partes, no ser editable. Al copiar, te llevas esas líneas guardadas, salto incluido. Lo mismo pasa con correos antiguos ajustados a 72 caracteres, con la salida de una terminal y con columnas copiadas de hojas de cálculo.</p>
<p>Arreglarlo a mano significa hacer clic al final de cada línea, pulsar Suprimir y luego corregir los espacios dobles que quedan. En una página de texto son decenas de ediciones. Esta herramienta hace todo el trabajo de una pasada, y lo importante es que distingue entre un salto que solo termina una línea impresa y una línea en blanco que termina un párrafo: tus párrafos sobreviven mientras las líneas cortadas dentro de ellos se unen.</p>"""),
("Cómo eliminar los saltos de línea",
"""<ol>
<li>Pega tu texto en el cuadro superior. La versión limpia aparece abajo al instante, mientras escribes o pegas.</li>
<li>Elige un modo. <strong>Conservar los saltos de párrafo</strong> es el adecuado para documentos y texto de PDF; <strong>reemplazar cada salto por un espacio</strong> aplana todo a un solo párrafo; el modo <strong>coma</strong> convierte una lista de un elemento por línea en una sola línea separada por comas.</li>
<li>Deja marcadas «Quitar espacios de cada línea» y «Reducir espacios extra» con texto pegado: eliminan los espacios que los documentos esconden al final de las líneas.</li>
<li>Revisa los contadores (líneas de entrada, saltos eliminados) y copia el resultado de vuelta a su sitio.</li>
</ol>"""),
("Un ejemplo resuelto",
"""<div class="example"><p>Una nota de dos párrafos copiada de un PDF llega como <strong>6 líneas y 5 saltos de línea</strong> (107 caracteres): «ToolNova crea herramientas / gratuitas que funcionan / en tu navegador.», después una línea en blanco, y «No necesitas registrarte / para usarlas.».</p>
<p>En el modo <strong>Conservar los saltos de párrafo</strong> el resultado tiene <strong>107 caracteres</strong>: «ToolNova crea herramientas gratuitas que funcionan en tu navegador.», una línea en blanco y «No necesitas registrarte para usarlas.» — se eliminaron 3 de los 5 saltos y se conservó la separación entre párrafos. Cambia a <strong>Reemplazar cada salto por un espacio</strong> y desaparecen los 5 saltos, quedando un solo párrafo de 106 caracteres. Pulsa «Probar un ejemplo» arriba para ver ambos: el ejemplo es exactamente este texto.</p></div>"""),
("Qué modo deberías elegir",
"""<ul>
<li><strong>Conservar los saltos de párrafo:</strong> texto de PDF, artículos, ensayos y todo lo que tenga párrafos de verdad. Los saltos simples se vuelven espacios; las líneas en blanco se quedan.</li>
<li><strong>Reemplazar por un espacio:</strong> un solo bloque de texto para un campo de formulario, una descripción de redes sociales, una meta descripción o una celda que debe contener un solo párrafo.</li>
<li><strong>Eliminar sin añadir espacio:</strong> datos partidos a mitad de palabra o de número — URL largas, códigos o identificadores ajustados sin guion, donde añadir un espacio corrompería el valor. Revisa las uniones después.</li>
<li><strong>Reemplazar por una coma:</strong> una columna de nombres, palabras clave o direcciones que debe convertirse en una sola línea separada por comas.</li>
<li><strong>Eliminar solo las líneas en blanco extra:</strong> texto ya bien dividido en párrafos pero con dos o tres líneas en blanco entre secciones, algo común tras varias rondas de copiar y pegar.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Aplanar párrafos que necesitabas.</strong> Reemplazar cada salto por un espacio fusiona párrafos, elementos de lista y direcciones en un solo bloque. Si las líneas en blanco tienen significado, usa «Conservar los saltos de párrafo».</li>
<li><strong>Unir mal las palabras con guion.</strong> Los PDF a menudo parten una palabra como «infor-» al final de una línea y «mación» en la siguiente. Unir con un espacio da «infor- mación». Busca «- » en el resultado y corrige esas pocas uniones a mano.</li>
<li><strong>Eliminar los saltos de una lista.</strong> Un elemento por línea es estructura, no un daño. Si las líneas son elementos de una lista, ordénalas o elimina sus duplicados — mira las herramientas relacionadas — o usa el modo coma deliberadamente.</li>
<li><strong>Confiar a ciegas en el modo sin espacio.</strong> Es correcto para códigos partidos y erróneo para frases: «gratis» + «online» se convierte en «gratisonline». Los contadores de caracteres te ayudan a comprobar el resultado.</li>
<li><strong>Sobrescribir tu única copia.</strong> Limpia en el cuadro de salida, echa un vistazo al número de saltos eliminados y luego sustituye el original.</li>
</ul>"""),
],
"faqs": [
("¿Cómo elimino los saltos de línea de un texto online?", "Pega el texto en el cuadro de arriba y la versión limpia aparece al instante, sin pulsar ningún botón. Deja el modo en «Reemplazar cada salto por un espacio» para obtener un solo párrafo fluido y pulsa «Copiar resultado». Todo funciona en tu navegador, así que no se sube nada."),
("¿Cómo elimino los saltos de línea copiados de un PDF?", "Copia el texto del PDF y pégalo aquí. Los PDF guardan cada línea impresa por separado, y por eso el texto pegado llega cortado a mitad de frase. El modo «Conservar los saltos de párrafo» está hecho para esto: los saltos simples dentro de un párrafo se vuelven espacios, mientras que la línea en blanco entre párrafos se conserva."),
("¿Cuál es la diferencia entre un salto de línea y un salto de párrafo?", "Un salto de línea termina una línea pero continúa el mismo párrafo: la línea siguiente sigue formando parte de la misma idea. Un salto de párrafo suele mostrarse como una línea en blanco y empieza un párrafo nuevo. Esa distinción es la que permite a esta herramienta eliminar los primeros y conservar los segundos."),
("¿Puedo conservar los párrafos mientras elimino los saltos de línea?", "Sí. Elige «Conservar los saltos de párrafo (las líneas en blanco se quedan)». Cada salto simple se convierte en un espacio y cada línea en blanco se mantiene como separación de párrafo, así que un documento de varios párrafos conserva su estructura mientras las líneas cortadas dentro de cada párrafo se unen."),
("¿Puedo convertir una lista en una sola línea separada por comas?", "Sí. Elige «Reemplazar los saltos por una coma». Cada línea se convierte en un elemento de una sola línea separada por comas, muy práctico para convertir una columna de nombres, palabras clave o correos en una lista que puedas pegar en un formulario o en una celda. En este modo las líneas en blanco se omiten."),
("¿Por qué aparecen espacios extra después de eliminar los saltos de línea?", "Las líneas copiadas de documentos a menudo llevan espacios al final, y al unirlas se añaden más. Deja marcada «Reducir espacios extra» y las series de espacios se reducen a uno. «Quitar espacios de cada línea» también elimina los espacios iniciales y finales de cada línea antes de unirlas."),
("¿Mi texto se sube o se guarda en algún sitio?", "No. El texto se procesa localmente en tu navegador y desaparece al cerrar la pestaña, así que es seguro usarlo con borradores, mensajes de clientes y otros escritos privados."),
],
"related": [("eliminar-lineas-duplicadas", "Eliminar líneas duplicadas"), ("ordenar-lineas-alfabeticamente", "Ordenar líneas alfabéticamente"), ("contador-de-palabras", "Contador de palabras"), ("conversor-mayusculas-minusculas", "Conversor de mayúsculas y minúsculas"), ("generador-lorem-ipsum", "Generador de Lorem Ipsum"), ("extraer-correos-de-texto", "Extraer correos de un texto")],
}

UI_MAP["remove-line-breaks"] = [
    ("Paste text with&#10;broken lines here…", "Pega aquí un texto con&#10;líneas cortadas…"),
    ("Paste your text", "Pega tu texto"),
    ("What should happen to the line breaks?", "¿Qué debe pasar con los saltos de línea?"),
    ("Keep paragraph breaks (blank lines stay)", "Conservar los saltos de párrafo (las líneas en blanco se quedan)"),
    ("Replace every break with a space (one paragraph)", "Reemplazar cada salto por un espacio (un solo párrafo)"),
    ("Remove every break (no space added)", "Eliminar cada salto (sin añadir espacio)"),
    ("Replace breaks with a comma (list → one line)", "Reemplazar los saltos por una coma (lista → una línea)"),
    ("Remove extra blank lines only", "Eliminar solo las líneas en blanco extra"),
    ("Trim each line", "Quitar espacios de cada línea"),
    ("Collapse extra spaces", "Reducir espacios extra"),
    ("📋 Copy Result", "📋 Copiar resultado"),
    ("Try a Sample", "Probar un ejemplo"),
    ('<button class="btn alt" id="clearBtn">Clear</button>', '<button class="btn alt" id="clearBtn">Limpiar</button>'),
    ("<span>Lines in</span>", "<span>Líneas de entrada</span>"),
    ("<span>Breaks removed</span>", "<span>Saltos eliminados</span>"),
    ("<span>Characters in</span>", "<span>Caracteres de entrada</span>"),
    ("<span>Characters out</span>", "<span>Caracteres de salida</span>"),
    ('<label for="output" style="margin-top:16px">Cleaned text</label>', '<label for="output" style="margin-top:16px">Texto limpio</label>'),
    ("Your cleaned text will appear here…", "Tu texto limpio aparecerá aquí…"),
    (" line breaks removed.", " saltos de línea eliminados."),
    ("Done ✔ ", "Hecho ✔ "),
    (r"inp.value='ToolNova makes free\nonline tools that run\nin your browser.\n\nNo sign-up is\nneeded to use them.';",
     r"inp.value='ToolNova crea herramientas\ngratuitas que funcionan\nen tu navegador.\n\nNo necesitas registrarte\npara usarlas.';"),
    ("Nothing to copy yet — paste some text first.", "Nada que copiar todavía: primero pega un texto."),
    ("Cleaned text copied ✔", "Texto limpio copiado ✔"),
]


ES_TOOLS["extraer-correos-de-texto"] = {
"en_slug": "extract-emails-from-text",
"name": "Extraer correos de un texto", "h1": "Extraer correos de un texto",
"title": "Extraer correos electrónicos de un texto gratis | ToolNova",
"desc": "Extrae direcciones de correo electrónico de cualquier texto gratis: pega un hilo, un documento o una página y obtén una lista limpia sin duplicados. Sin registro.",
"lead": "Pega un hilo de correo, un documento, un chat o el texto copiado de una página web y saca todas las direcciones de correo al instante, sin duplicados y sin subir nada: todo ocurre en tu navegador. Gratis, al instante, <strong>100 % local en tu navegador · sin registro</strong>.",
"sections": [
("Por qué las direcciones se esconden en el texto",
"""<p>Las direcciones que necesitas rara vez están en una lista ordenada. Están enterradas en un hilo largo donde las mismas tres personas responden doce veces, en una página web copiada, en confirmaciones de pedidos, en un chat exportado o en una celda de hoja de cálculo llena de notas. Sacarlas a ojo significa revisar línea por línea, y la dirección que se te escapa suele ser justo la que necesitabas.</p>
<p>Esta herramienta escanea todo el texto pegado de una vez y reconoce la forma de una dirección —una parte de nombre, una @ y un dominio que termina en punto más letras— esté donde esté: entre ángulos, tras dos puntos o en mitad de una frase. Como funciona por completo en tu navegador, los mensajes de clientes y los hilos privados nunca salen de tu dispositivo, algo importante cuando el texto es correspondencia de otra persona.</p>"""),
("Cómo extraer las direcciones de correo",
"""<ol>
<li>Copia el texto que contiene las direcciones —un hilo, un documento, una página— y pégalo en el cuadro superior. La lista aparece abajo al instante.</li>
<li>Deja marcadas «Eliminar duplicados» y «Convertir a minúsculas» para una lista de contactos limpia; los duplicados se comparan sin distinguir mayúsculas.</li>
<li>Elige un separador: una por línea para una columna de hoja de cálculo, coma para el campo Para/Cc, punto y coma para Outlook.</li>
<li>Revisa los contadores (encontradas, en tu lista, duplicados eliminados), echa un vistazo a la lista y cópiala a su destino.</li>
</ol>"""),
("Un ejemplo resuelto",
"""<div class="example"><p>La cabecera de un hilo copiado dice: «De: Sarah Chen &lt;sarah.chen@brightstudio.com&gt; / Cc: mike@brightstudio.com, Sarah.Chen@BrightStudio.com / Soporte: help+orders@shop-example.co.uk / Direcciones incorrectas: not-an-email@, @missing-name.com / Responder a: alex.rivera99@gmail.com o mike@brightstudio.com».</p>
<p>La herramienta encuentra <strong>6 coincidencias con forma de dirección</strong>. Dos son repeticiones —la de Sarah otra vez con mayúsculas distintas y la de Mike por segunda vez—, así que con los duplicados eliminados y las minúsculas activadas, tu lista contiene <strong>4 direcciones de 3 dominios</strong>: sarah.chen@brightstudio.com, mike@brightstudio.com, help+orders@shop-example.co.uk y alex.rivera99@gmail.com. Los dos fragmentos rotos (<em>not-an-email@</em> sin dominio y <em>@missing-name.com</em> sin nombre) se ignoran correctamente. Pulsa «Probar un ejemplo» arriba para verlo: el ejemplo es exactamente este texto.</p></div>"""),
("Qué cuenta como dirección de correo aquí",
"""<ul>
<li><strong>Antes de la @:</strong> letras, números y los caracteres . _ % + - — así coinciden nombre.apellido, usuario_nombre, help+orders y alex.rivera99.</li>
<li><strong>Después de la @:</strong> un dominio de letras, números, puntos y guiones que termina en un punto y al menos dos letras — coinciden brightstudio.com, shop-example.co.uk y gmail.com.</li>
<li><strong>Las mayúsculas no importan:</strong> Sarah.Chen@BrightStudio.com es el mismo buzón que su forma en minúsculas, y por eso la eliminación de duplicados ignora el caso.</li>
<li><strong>Deliberadamente no se adivina:</strong> las grafías anti-robots como nombre (arroba) ejemplo (punto) com se dejan en paz. Si alguien escondió su dirección así, no quería que se la recolectaran.</li>
</ul>"""),
("Errores comunes que debes evitar",
"""<ul>
<li><strong>Tratar una dirección encontrada como un permiso.</strong> Extraer direcciones de tus propios hilos para organizar contactos es trabajo normal. Añadir a desconocidos a una lista de marketing sin su consentimiento es spam y puede bloquear tu cuenta de envío.</li>
<li><strong>No revisar la lista.</strong> Todo lo que tiene forma de dirección coincide, incluidos raros parecidos como el nombre de una imagen retina (logo@2x.png). Una revisión de cinco segundos los detecta.</li>
<li><strong>Olvidar el separador que espera el destino.</strong> La coma sirve para la mayoría de aplicaciones de correo, Outlook tradicionalmente quiere punto y coma, y una hoja de cálculo quiere una por línea para que cada dirección caiga en su propia celda.</li>
<li><strong>Pegar la lista sobre tu única copia.</strong> Extrae en el cuadro de salida, comprueba los contadores y luego sustituye o archiva el original.</li>
<li><strong>Esperar que verifique buzones.</strong> Esta herramienta encuentra direcciones en un texto; no puede decirte si un buzón existe o acepta correo. Solo enviar (o un servicio de verificación) puede hacerlo.</li>
</ul>"""),
],
"faqs": [
("¿Cómo extraigo direcciones de correo de un texto online?", "Pega el texto en el cuadro de arriba y todas las direcciones que contenga aparecerán en la salida al instante, sin pulsar ningún botón. Elige una por línea o separadas por comas y pulsa «Copiar correos». Todo funciona en tu navegador, así que el texto nunca se sube."),
("¿Puedo extraer correos de un hilo copiado o de una página web?", "Sí. Copia el hilo, la página o el documento completo y pégalo aquí. La herramienta escanea todo el texto y extrae cualquier cosa con forma de dirección de correo, ignorando las palabras, nombres y signos de alrededor, incluidas las direcciones entre ángulos como &lt;nombre@ejemplo.com&gt;."),
("¿Elimina las direcciones de correo duplicadas?", "Sí, cuando «Eliminar duplicados» está marcado (lo está por defecto). Los duplicados se comparan sin distinguir mayúsculas, así que Sarah.Chen@BrightStudio.com y sarah.chen@brightstudio.com cuentan como la misma dirección y aparecen una sola vez. Desmárcalo si quieres todas las apariciones, en el orden encontrado."),
("¿Puedo obtener los correos como lista separada por comas?", "Sí. Pon el separador en Coma para una lista que puedas pegar en el campo Para o Cc de la mayoría de aplicaciones de correo, o Punto y coma para listas estilo Outlook. Una por línea es lo mejor para hojas de cálculo: pégala en una columna y cada dirección ocupará su propia celda."),
("¿Por qué se escapó una dirección, o se recogió una incorrecta?", "La herramienta busca la forma estándar: letras, números y . _ % + - antes de la @, y después un dominio que termina en un punto y al menos dos letras. Las direcciones escritas para esquivar robots, como nombre (arroba) ejemplo (punto) com, deliberadamente no se adivinan. Un nombre de archivo como informe@2x.png puede parecer una dirección, así que revisa la lista antes de usarla."),
("¿Extraer un correo significa que puedo escribirle?", "No. Encontrar una dirección en un texto que ya tienes está bien para organizar tus contactos, respuestas y registros. No da permiso para añadir a nadie a una lista de marketing: eso necesita su consentimiento, y el correo masivo no solicitado puede marcar tu cuenta como spam."),
("¿Mi texto se sube o se guarda en algún sitio?", "No. El texto se procesa localmente en tu navegador y desaparece al cerrar la pestaña, así que es seguro usarlo con mensajes de clientes, correos de pedidos y otros escritos privados."),
],
"related": [("eliminar-lineas-duplicadas", "Eliminar líneas duplicadas"), ("ordenar-lineas-alfabeticamente", "Ordenar líneas alfabéticamente"), ("eliminar-saltos-de-linea", "Eliminar saltos de línea"), ("contador-de-palabras", "Contador de palabras"), ("conversor-mayusculas-minusculas", "Conversor de mayúsculas y minúsculas")],
}

UI_MAP["extract-emails-from-text"] = [
    ("Paste text containing email addresses here…", "Pega aquí un texto con direcciones de correo…"),
    ("Email addresses found in your text will appear here…", "Las direcciones encontradas en tu texto aparecerán aquí…"),
    ("One per line (best for spreadsheets)", "Una por línea (ideal para hojas de cálculo)"),
    ("Comma (paste into To / Cc)", "Coma (pegar en Para / Cc)"),
    ("Semicolon (Outlook style)", "Punto y coma (estilo Outlook)"),
    ("Separate the addresses with", "Separar las direcciones con"),
    ("Convert to lowercase", "Convertir a minúsculas"),
    ("Remove duplicates", "Eliminar duplicados"),
    ("📋 Copy Emails", "📋 Copiar correos"),
    ("Try a Sample", "Probar un ejemplo"),
    ('<button class="btn alt" id="clearBtn">Clear</button>', '<button class="btn alt" id="clearBtn">Limpiar</button>'),
    ("Sort A–Z", "Ordenar de la A a la Z"),
    ("Paste your text", "Pega tu texto"),
    ("<span>Addresses found</span>", "<span>Direcciones encontradas</span>"),
    ("<span>In your list</span>", "<span>En tu lista</span>"),
    ("<span>Duplicates removed</span>", "<span>Duplicados eliminados</span>"),
    ("<span>Domains</span>", "<span>Dominios</span>"),
    ('<label for="output" style="margin-top:16px">Extracted email addresses</label>', '<label for="output" style="margin-top:16px">Direcciones de correo extraídas</label>'),
    ("'Done ✔ '+r.list.length+' email address'+(r.list.length===1?'':'es')+' in your list.'",
     "'Hecho ✔ '+r.list.length+' dirección'+(r.list.length===1?'':'es')+' de correo en tu lista.'"),
    ("No email addresses found in that text.", "No se encontraron direcciones de correo en ese texto."),
    (r"inp.value='From: Sarah Chen <sarah.chen@brightstudio.com>\nCc: mike@brightstudio.com, Sarah.Chen@BrightStudio.com\nSupport: help+orders@shop-example.co.uk\nBad addresses: not-an-email@, @missing-name.com, plain text\nReply to: alex.rivera99@gmail.com or mike@brightstudio.com';",
     r"inp.value='De: Sarah Chen <sarah.chen@brightstudio.com>\nCc: mike@brightstudio.com, Sarah.Chen@BrightStudio.com\nSoporte: help+orders@shop-example.co.uk\nDirecciones incorrectas: not-an-email@, @missing-name.com, texto plano\nResponder a: alex.rivera99@gmail.com o mike@brightstudio.com';"),
    ("Nothing to copy yet — paste some text first.", "Nada que copiar todavía: primero pega un texto."),
    ("Email addresses copied ✔", "Direcciones de correo copiadas ✔"),
]


# ---------------------------------------------------------------- es hub
def build_es_index():
    cards = "".join(
        f'<a class="card" href="./{s}/"><h3>{d["name"]}</h3><p>{d["desc"]}</p></a>'
        for s, d in ES_TOOLS.items())
    wa = {"@context": "https://schema.org", "@type": "WebApplication",
          "name": "ToolNova en español", "url": BASEURL + "es/",
          "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any",
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList",
          "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Inicio",
               "item": BASEURL + "es/"}]}
    page = f"""<!DOCTYPE html>
<html lang="es">
<head>
{GA_HEAD}
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Herramientas gratuitas en español | ToolNova</title>
<meta name="description" content="Herramientas online gratuitas en español: contadores de palabras y caracteres, generadores de contraseñas y códigos QR, conversor de colores HEX a RGB y más. Sin registro y sin subir tus datos.">
<link rel="canonical" href="{BASEURL}es/">
<link rel="alternate" hreflang="es" href="{BASEURL}es/">
<link rel="alternate" hreflang="en" href="{BASEURL}">
<link rel="alternate" hreflang="x-default" href="{BASEURL}">
<link rel="stylesheet" href="../style.css">
<script type="application/ld+json">
{json.dumps(wa, indent=0, ensure_ascii=False)}
</script>
<script type="application/ld+json">
{json.dumps(bc, indent=0, ensure_ascii=False)}
</script>
<meta name="google-adsense-account" content="ca-pub-6536173144627720">
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-6536173144627720" crossorigin="anonymous"></script>
</head>
<body>
<header class="site"><div class="wrap">
  <a class="logo" href="../">⚡ Tool<span>Nova</span></a>
  <nav class="main"><a href="./">Inicio</a><a href="../guides/">Guías</a><a href="./acerca-de/">Acerca de</a><a href="./contacto/">Contacto</a><a href="./privacidad/">Privacidad</a><a href="../">🌐 English</a></nav>
</div></header>

<div class="wrap">
  <p class="crumb"><a href="../">ToolNova</a> › Español</p>
  <div class="pagehead">
    <h1>Herramientas gratuitas en español</h1>
    <p class="lead">Las herramientas de ToolNova, en español. Rápidas, privadas y sin registro: todo funciona en tu navegador y tus datos nunca salen de tu dispositivo.</p>
  </div>
  <section class="block">
    <div class="grid">{cards}</div>
  </section>
</div>

</body>
</html>
"""
    out = os.path.join(BASE, "es", "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    # Hub lives at /es/, so its footer links are one level shallower than
    # tool pages: ../tool -> ./tool, ../../site -> ../site.
    hub_footer = (FOOTER_ES.replace("../../", "@@ROOT@@")
                            .replace("../", "./")
                            .replace("@@ROOT@@", "../"))
    page = page.replace("</body>", hub_footer + "\n</body>", 1)
    open(out, "w", encoding="utf-8").write(page)
    print("es/: hub page written")

# ---------------------------------------------------------------- es info pages
ES_INFO = {
"acerca-de": {
"en_slug": "about", "name": "Acerca de",
"title": "Acerca de ToolNova en español | ToolNova",
"desc": "ToolNova en español: herramientas online gratuitas, rápidas y privadas para tareas de todos los días. Sin registro y sin subir tus datos.",
"lead": "ToolNova en español reúne las herramientas de ToolNova traducidas y adaptadas para quienes prefieren trabajar en su idioma: contadores, generadores de contraseñas y códigos QR, conversores y más. Todas gratuitas, sin registro y sin subir tus datos a ningún servidor.",
"sections": [
("Qué es ToolNova",
"""<p>ToolNova es una colección de herramientas online pequeñas y concretas: contar palabras, generar una contraseña segura, crear un código QR, convertir un color de HEX a RGB. Cada herramienta hace una sola cosa y la hace bien, sin pedirte una cuenta, sin periodos de prueba y sin funciones bloqueadas tras un pago. Si una herramienta dice que es gratis, es gratis de verdad.</p>"""),
("Cómo funciona este sitio",
"""<p>Todas las herramientas se ejecutan en tu navegador con JavaScript. Eso tiene dos consecuencias prácticas. Primera: son rápidas, porque no hay que esperar a un servidor. Segunda: son privadas por diseño, porque tu texto, tus contraseñas y tus datos nunca salen de tu dispositivo. Cierra la pestaña y tu trabajo desaparece con ella.</p>
<p>Las páginas en español usan la misma lógica que las originales en inglés, con la interfaz, los ejemplos y las explicaciones adaptados al español. Las herramientas disponibles en español crecen poco a poco: puedes ver la lista completa en la <a href="../">página principal en español</a>.</p>"""),
("Qué puedes esperar de cada herramienta",
"""<ul>
<li><strong>La herramienta primero.</strong> Cada página abre con la herramienta funcionando, no con un muro de texto: escribe y obtén el resultado.</li>
<li><strong>Explicaciones con ejemplos reales.</strong> Debajo de cada herramienta hay ejemplos trabajados y errores comunes, para que entiendas no solo el resultado sino por qué es correcto.</li>
<li><strong>Sin sorpresas.</strong> Sin marcas de agua, sin límites diarios y sin pedir tu correo para «desbloquear» nada.</li>
</ul>"""),
("Preguntas y sugerencias",
"""<p>Si una herramienta falla, si un ejemplo te parece confuso o si echas en falta alguna herramienta en español, escríbenos desde la página de <a href="../contacto/">contacto</a>. Leemos todos los mensajes y solemos responder en 2 o 3 días laborables.</p>"""),
]},
"contacto": {
"en_slug": "contact", "name": "Contacto",
"title": "Contacto | ToolNova en español",
"desc": "Contacta con ToolNova en español: avisa de un error, sugiere una herramienta o pregunta sobre el sitio. Respondemos normalmente en 2 o 3 días laborables.",
"lead": "¿Una herramienta no funciona como esperabas? ¿Echas en falta una herramienta en español? ¿Encontraste un error en una página? Escríbenos: leemos todos los mensajes y solemos responder en 2 o 3 días laborables.",
"sections": [
("Escríbenos",
"""<p>Correo electrónico: <a href="mailto:maliklaladeel@gmail.com">maliklaladeel@gmail.com</a></p>
<p>Es la única vía de contacto del sitio. No tenemos teléfono de atención ni redes sociales oficiales para soporte: el correo es donde realmente leemos y respondemos.</p>"""),
("Si avisas de un error, incluye esto",
"""<ul>
<li><strong>Qué herramienta</strong> estabas usando (por ejemplo, el conversor de HEX a RGB).</li>
<li><strong>Qué escribiste</strong> y qué resultado esperabas.</li>
<li><strong>Qué salió en su lugar</strong>, y en qué dispositivo y navegador (por ejemplo, Android con Chrome, o iPhone con Safari).</li>
</ul>
<p>Con esos cuatro datos, casi siempre podemos reproducir el problema y corregirlo sin tener que pedirte más información.</p>"""),
("Qué no podemos hacer",
"""<ul>
<li><strong>Recuperar datos de una pestaña cerrada.</strong> Como las herramientas trabajan solo en tu navegador, no guardamos nada: si cerraste la página, tu texto ya no existe en ningún sitio.</li>
<li><strong>Dar consejos médicos, financieros o legales.</strong> Las herramientas informativas (como la calculadora de IMC) son orientativas, no sustituyen a un profesional.</li>
<li><strong>Responder al instante.</strong> Somos un equipo pequeño; si tu mensaje es urgente, lo sentimos, pero el plazo habitual es de 2 o 3 días laborables.</li>
</ul>"""),
]},
"privacidad": {
"en_slug": "privacy-policy", "name": "Política de privacidad",
"title": "Política de privacidad | ToolNova en español",
"desc": "Política de privacidad de ToolNova en español: las herramientas se ejecutan en tu navegador y no transmiten ni guardan tus datos.",
"lead": "Resumen corto: las herramientas de ToolNova se ejecutan en tu navegador y no envían tus datos a ningún servidor. Esta página explica con detalle qué se recoge y qué no, y qué hacen los servicios externos que usa el sitio.",
"sections": [
("Qué datos recogen las herramientas",
"""<p>Ninguno. Cuando usas un contador, un generador o un conversor, tu texto y tus datos se procesan localmente con JavaScript en tu propio dispositivo. No se transmiten a un servidor de ToolNova, no se guardan en ninguna base de datos y no se asocian a ninguna cuenta, porque el sitio no tiene cuentas ni registros de usuario.</p>
<p>Si cierras la pestaña, tu trabajo desaparece. No hay forma de recuperarlo después, ni por nuestra parte ni por la tuya: esa es la contrapartida de no guardar nada.</p>"""),
("Cookies y servicios externos",
"""<p>ToolNova como tal no establece cookies propias. El sitio usa dos servicios externos que pueden establecer las suyas:</p>
<ul>
<li><strong>GitHub Pages</strong>, donde está alojado el sitio, puede registrar registros estándar del servidor (como dirección IP, fecha y página solicitada) con fines operativos y de seguridad.</li>
<li><strong>Google Analytics</strong>, que usamos para saber qué herramientas se usan y cuáles necesitan mejorar, puede establecer cookies de analítica. Puedes bloquearlas con la configuración de tu navegador o con un bloqueador de rastreo sin que las herramientas dejen de funcionar.</li>
</ul>
<p>Si en el futuro se muestra publicidad de terceros, los anunciantes podrían usar sus propias cookies; en ese caso, esta página se actualizará para describirlo.</p>"""),
("Enlaces a otros sitios",
"""<p>Algunas páginas enlazan a herramientas o guías externas. Esos sitios tienen sus propias políticas de privacidad y no nos hacemos responsables de ellas. Si un enlace te lleva fuera de trytoolnova.com, estás bajo las reglas de ese sitio.</p>"""),
("Cambios en esta política",
"""<p>Si esta política cambia de forma relevante, actualizaremos la fecha que aparece abajo. El uso continuado del sitio después de un cambio implica la aceptación de la política actualizada.</p>
<p>Última actualización: 31 de octubre de 2026. Para preguntas sobre privacidad, escríbenos a <a href="mailto:maliklaladeel@gmail.com">maliklaladeel@gmail.com</a>.</p>"""),
]},
"terminos": {
"en_slug": "terms", "name": "Términos de uso",
"title": "Términos de uso | ToolNova en español",
"desc": "Términos de uso de ToolNova en español: herramientas gratuitas para uso personal y comercial, con uso lícito y resultados «tal cual».",
"lead": "Estos términos describen las reglas básicas para usar ToolNova en español. Son breves a propósito: el sitio es gratuito, no pide registro y no guarda tus datos, así que no hay mucho que regular.",
"sections": [
("El servicio",
"""<p>ToolNova ofrece herramientas online gratuitas para uso personal y comercial. Puedes usarlas sin crear una cuenta, sin suscribirte y sin pagar. Nos reservamos el derecho de modificar, suspender o retirar cualquier herramienta en cualquier momento, aunque la intención es mantenerlas disponibles y gratuitas.</p>"""),
("Uso aceptable",
"""<ul>
<li>Usa las herramientas solo para fines lícitos. No las uses para generar contenido engañoso, suplantar a otras personas o eludir medidas de seguridad de terceros.</li>
<li>No intentes dañar el sitio, sobrecargarlo deliberadamente ni acceder a sistemas a los que no tienes permiso.</li>
<li>Los resultados son tuyos: puedes usarlos libremente, pero eres responsable de cómo los usas.</li>
</ul>"""),
("Exactitud y responsabilidad",
"""<p>Las herramientas se ofrecen «tal cual», sin garantías de ningún tipo. Las fórmulas y reglas que aplican son estándar (conversión HEX a RGB, límites de caracteres de las redes sociales, generación de códigos QR), pero si un resultado es importante —un cálculo, un código impreso en lote, una contraseña para una cuenta crítica—, verifícalo de forma independiente antes de depender de él.</p>
<p>En ningún caso ToolNova será responsable de daños derivados del uso de las herramientas, incluidos los causados por resultados incorrectos o por la pérdida de datos al cerrar una pestaña.</p>"""),
("Cambios en estos términos",
"""<p>Podemos actualizar estos términos ocasionalmente; la fecha de abajo indica la última revisión. El uso continuado del sitio después de un cambio implica la aceptación de los términos actualizados.</p>
<p>Última actualización: 31 de octubre de 2026. Para preguntas, escríbenos a <a href="mailto:maliklaladeel@gmail.com">maliklaladeel@gmail.com</a>.</p>"""),
]},
}

def build_es_info_page(es_slug, data):
    secs = "".join(
        f'<section class="block"><h2>{t}</h2>{c}</section>'
        for t, c in data["sections"])
    en_slug = data["en_slug"]
    wp = {"@context": "https://schema.org", "@type": "WebPage",
          "name": data["name"], "url": BASEURL + "es/" + es_slug + "/",
          "inLanguage": "es"}
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList",
          "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Inicio",
               "item": BASEURL},
              {"@type": "ListItem", "position": 2, "name": "Español",
               "item": BASEURL + "es/"},
              {"@type": "ListItem", "position": 3, "name": data["name"],
               "item": BASEURL + "es/" + es_slug + "/"}]}
    page = f"""<!DOCTYPE html>
<html lang="es">
<head>
{GA_HEAD}
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{data["title"]}</title>
<meta name="description" content="{data["desc"]}">
<link rel="canonical" href="{BASEURL}es/{es_slug}/">
<link rel="alternate" hreflang="es" href="{BASEURL}es/{es_slug}/">
<link rel="alternate" hreflang="en" href="{BASEURL}{en_slug}/">
<link rel="alternate" hreflang="x-default" href="{BASEURL}{en_slug}/">
<link rel="stylesheet" href="../../style.css">
<script type="application/ld+json">
{json.dumps(wp, indent=0, ensure_ascii=False)}
</script>
<script type="application/ld+json">
{json.dumps(bc, indent=0, ensure_ascii=False)}
</script>
<meta name="google-adsense-account" content="ca-pub-6536173144627720">
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-6536173144627720" crossorigin="anonymous"></script>
</head>
<body>
{header_es(en_slug)}
<div class="wrap">
  <p class="crumb"><a href="../../">ToolNova</a> › <a href="../">Español</a> › {data["name"]}</p>
  <div class="pagehead">
    <h1>{data["name"]}</h1>
    <p class="lead">{data["lead"]}</p>
  </div>
{secs}
</div>
{FOOTER_ES}
</body>
</html>
"""
    out = os.path.join(BASE, "es", es_slug, "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(page)
    print(f"es/{es_slug}/: info page written")

if __name__ == "__main__":
    for es_slug, data in ES_TOOLS.items():
        build_es_page(es_slug, data)
    build_es_index()
    for es_slug, data in ES_INFO.items():
        build_es_info_page(es_slug, data)
    print("DONE: 10 es tool pages + es hub + 4 es info pages")

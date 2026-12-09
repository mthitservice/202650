"""Kleine Hilfsbibliothek für die Grafiken der Lernunterlage.

Alle Symbole sind eigene, vereinfachte Zeichnungen (keine Original-Logos).
"""
from xml.sax.saxutils import escape

FONT = "'Segoe UI', 'Segoe UI Variable', 'Helvetica Neue', Arial, sans-serif"

# Farbwelt
C = {
    "ink": "#14213d",
    "muted": "#5b6577",
    "line": "#c9d3e3",
    "blue": "#1f6fe5",
    "blue_l": "#e8f1ff",
    "teal": "#0f9d8a",
    "teal_l": "#e3f7f3",
    "purple": "#6b3fd4",
    "purple_l": "#f1ebff",
    "amber": "#f2a900",
    "orange": "#ea6a1f",
    "orange_l": "#fff1e6",
    "sap": "#0a3d91",
    "sap_l": "#e7eefb",
    "red": "#d13438",
    "red_l": "#fde7e8",
    "green": "#2e9b46",
    "green_l": "#e6f6ea",
    "gray_l": "#f5f7fb",
}

DEFS = """
<defs>
  <linearGradient id="g-blue" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5aa2ff"/><stop offset="1" stop-color="#1a5fd0"/></linearGradient>
  <linearGradient id="g-blue2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7fb8ff"/><stop offset="1" stop-color="#2f7af0"/></linearGradient>
  <linearGradient id="g-teal" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4fe0b5"/><stop offset="1" stop-color="#0b8f7c"/></linearGradient>
  <linearGradient id="g-green" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7be3a0"/><stop offset="1" stop-color="#119a6b"/></linearGradient>
  <linearGradient id="g-purple" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#b08cff"/><stop offset="1" stop-color="#5a2fc2"/></linearGradient>
  <linearGradient id="g-amber" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd54a"/><stop offset="1" stop-color="#f29b00"/></linearGradient>
  <linearGradient id="g-orange" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffa25c"/><stop offset="1" stop-color="#e0531a"/></linearGradient>
  <linearGradient id="g-sap" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2f8cff"/><stop offset="1" stop-color="#0a3d91"/></linearGradient>
  <linearGradient id="g-gray" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f4f7fb"/><stop offset="1" stop-color="#cfd8e6"/></linearGradient>
  <linearGradient id="g-fabric" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#0c7d6b"/><stop offset=".55" stop-color="#2ccf9a"/><stop offset="1" stop-color="#a6f0c6"/></linearGradient>
  <linearGradient id="g-bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f7faff"/><stop offset="1" stop-color="#f3efff"/></linearGradient>
  <filter id="shadow" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="3" stdDeviation="5" flood-color="#1b2a4a" flood-opacity=".12"/></filter>
  <filter id="shadow-s" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="1.5" stdDeviation="2" flood-color="#1b2a4a" flood-opacity=".14"/></filter>
  <marker id="arr" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker>
  <marker id="arr-blue" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#1f6fe5"/></marker>
  <marker id="arr-teal" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#0f9d8a"/></marker>
  <marker id="arr-purple" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#6b3fd4"/></marker>
  <marker id="arr-orange" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#ea6a1f"/></marker>
  <marker id="arr-gray" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#8a96aa"/></marker>
  <marker id="arr-sap" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#0a3d91"/></marker>

  <!-- Eigene Symbole, viewBox 0 0 48 48 -->
  <symbol id="ic-fabric" viewBox="0 0 48 48">
    <path d="M10 40 C10 26 16 18 30 16 L40 15 C40 22 35 26 28 27 L22 28 C18 29 16 33 16 40 Z" fill="url(#g-fabric)"/>
    <path d="M18 14 C22 8 28 6 40 6 C40 12 36 15 30 16 L22 17 C20 17 18 16 18 14 Z" fill="#7fe3b6"/>
    <path d="M16 40 C16 34 18 30 23 29 L30 28 C30 33 26 36 20 37 Z" fill="#0b6e5f" opacity=".55"/>
  </symbol>
  <symbol id="ic-onelake" viewBox="0 0 48 48">
    <circle cx="24" cy="24" r="19" fill="url(#g-blue)"/>
    <path d="M7 27 C14 21 20 32 27 26 C33 21 38 27 41 25 C40 34 33 43 24 43 C15 43 8 36 7 27 Z" fill="#9ccaff" opacity=".9"/>
    <path d="M9 32 C16 27 21 36 28 31 C33 28 37 31 39.5 30 C37 38 31 43 24 43 C17 43 11 38 9 32 Z" fill="#dff0ff"/>
    <ellipse cx="18" cy="15" rx="6" ry="3.4" fill="#fff" opacity=".35"/>
  </symbol>
  <symbol id="ic-capacity" viewBox="0 0 48 48">
    <path d="M24 28 L42 34 L24 41 L6 34 Z" fill="#4b24a8"/>
    <path d="M24 19 L42 25 L24 32 L6 25 Z" fill="#6b3fd4"/>
    <path d="M24 10 L42 16 L24 23 L6 16 Z" fill="url(#g-purple)"/>
    <circle cx="33" cy="16.5" r="1.6" fill="#e4d8ff"/><circle cx="33" cy="25.5" r="1.6" fill="#e4d8ff"/><circle cx="33" cy="34.5" r="1.6" fill="#e4d8ff"/>
  </symbol>
  <symbol id="ic-lakehouse" viewBox="0 0 48 48">
    <path d="M5 21 L24 7 L43 21 L39 21 L24 11 L9 21 Z" fill="#1a5fd0"/>
    <path d="M10 22 L24 12.5 L38 22 L38 40 L10 40 Z" fill="url(#g-blue2)"/>
    <path d="M13 26 q5.5 -3 11 0 t11 0" stroke="#fff" stroke-width="2.4" fill="none"/>
    <path d="M13 31 q5.5 -3 11 0 t11 0" stroke="#dff0ff" stroke-width="2.4" fill="none"/>
    <path d="M13 36 q5.5 -3 11 0 t11 0" stroke="#bfe0ff" stroke-width="2.4" fill="none"/>
  </symbol>
  <symbol id="ic-warehouse" viewBox="0 0 48 48">
    <path d="M9 12 v24 c0 3 6.7 5.5 15 5.5 s15 -2.5 15 -5.5 v-24" fill="url(#g-blue)"/>
    <ellipse cx="24" cy="12" rx="15" ry="5.5" fill="#8fc2ff"/>
    <path d="M9 20 c0 3 6.7 5.5 15 5.5 s15 -2.5 15 -5.5" stroke="#cfe5ff" stroke-width="1.8" fill="none"/>
    <path d="M9 28 c0 3 6.7 5.5 15 5.5 s15 -2.5 15 -5.5" stroke="#cfe5ff" stroke-width="1.8" fill="none"/>
  </symbol>
  <symbol id="ic-pipeline" viewBox="0 0 48 48">
    <path d="M6 34 h12 c6 0 8 -4 8 -9 v-4 c0 -5 3 -8 8 -8 h3" stroke="url(#g-teal)" stroke-width="8" fill="none" stroke-linecap="round"/>
    <path d="M36 6 L46 13 L36 20 Z" fill="#0b8f7c"/>
    <rect x="3" y="29" width="7" height="10" rx="2" fill="#f2a900"/>
  </symbol>
  <symbol id="ic-notebook" viewBox="0 0 48 48">
    <rect x="10" y="6" width="30" height="36" rx="3.5" fill="url(#g-blue)"/>
    <g fill="#0f2f6b"><rect x="7" y="11" width="6" height="2.6" rx="1.3"/><rect x="7" y="18" width="6" height="2.6" rx="1.3"/><rect x="7" y="25" width="6" height="2.6" rx="1.3"/><rect x="7" y="32" width="6" height="2.6" rx="1.3"/></g>
    <path d="M21 18 l-5 6 l5 6 M29 18 l5 6 l-5 6 M27 16 l-4 16" stroke="#fff" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
  </symbol>
  <symbol id="ic-model" viewBox="0 0 48 48">
    <path d="M14 14 L24 26 L36 13 M24 26 L22 39" stroke="#7a52e0" stroke-width="3" fill="none"/>
    <circle cx="13" cy="13" r="6.5" fill="url(#g-purple)"/><circle cx="36" cy="12" r="6.5" fill="url(#g-purple)"/>
    <circle cx="24" cy="26" r="7.5" fill="#4b24a8"/><circle cx="22" cy="40" r="5.5" fill="url(#g-purple)"/>
  </symbol>
  <symbol id="ic-report" viewBox="0 0 48 48">
    <rect x="8" y="26" width="9" height="16" rx="2" fill="#f7c948"/>
    <rect x="20" y="17" width="9" height="25" rx="2" fill="url(#g-amber)"/>
    <rect x="32" y="7" width="9" height="35" rx="2" fill="#e08a00"/>
  </symbol>
  <symbol id="ic-dataflow" viewBox="0 0 48 48">
    <rect x="18" y="7" width="24" height="12" rx="3" fill="url(#g-purple)"/>
    <rect x="18" y="27" width="24" height="12" rx="3" fill="#9a7cf0"/>
    <rect x="5" y="9" width="7" height="7" rx="1.5" fill="#1f6fe5"/><rect x="5" y="30" width="7" height="7" rx="1.5" fill="#1f6fe5"/>
    <path d="M8.5 16 v14 M12 12.5 h6 M12 33.5 h6" stroke="#1f6fe5" stroke-width="2.4"/>
    <path d="M22 13 h16 M22 33 h12" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/>
  </symbol>
  <symbol id="ic-mirror" viewBox="0 0 48 48">
    <circle cx="24" cy="24" r="19" fill="url(#g-teal)"/>
    <path d="M14 19 h16 l-4 -4 M34 29 h-16 l4 4" stroke="#fff" stroke-width="3.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
  </symbol>
  <symbol id="ic-shortcut" viewBox="0 0 48 48">
    <rect x="4" y="4" width="40" height="40" rx="10" fill="#e3f7f3"/>
    <path d="M21 27 a7 7 0 0 1 0 -10 l5 -5 a7 7 0 0 1 10 10 l-3 3" stroke="#0f9d8a" stroke-width="4" fill="none" stroke-linecap="round"/>
    <path d="M27 21 a7 7 0 0 1 0 10 l-5 5 a7 7 0 0 1 -10 -10 l3 -3" stroke="#1f6fe5" stroke-width="4" fill="none" stroke-linecap="round"/>
  </symbol>
  <symbol id="ic-sap" viewBox="0 0 48 48">
    <path d="M8 11 v26 c0 3.3 7.2 6 16 6 s16 -2.7 16 -6 v-26" fill="url(#g-sap)"/>
    <ellipse cx="24" cy="11" rx="16" ry="6" fill="#6fb0ff"/>
    <path d="M8 20 c0 3.3 7.2 6 16 6 s16 -2.7 16 -6 M8 29 c0 3.3 7.2 6 16 6 s16 -2.7 16 -6" stroke="#9cc8ff" stroke-width="1.6" fill="none"/>
  </symbol>
  <symbol id="ic-datasphere" viewBox="0 0 48 48">
    <circle cx="24" cy="24" r="19" fill="url(#g-sap)"/>
    <ellipse cx="24" cy="24" rx="19" ry="7" stroke="#9cc8ff" stroke-width="1.8" fill="none"/>
    <ellipse cx="24" cy="24" rx="7" ry="19" stroke="#9cc8ff" stroke-width="1.8" fill="none"/>
    <circle cx="24" cy="24" r="4" fill="#fff"/>
  </symbol>
  <symbol id="ic-bdc" viewBox="0 0 48 48">
    <path d="M14 36 a9 9 0 0 1 -1 -18 a12 12 0 0 1 23 -2 a8 8 0 0 1 0 20 Z" fill="url(#g-sap)"/>
    <path d="M18 28 h12 M24 22 v12" stroke="#fff" stroke-width="3" stroke-linecap="round"/>
  </symbol>
  <symbol id="ic-adls" viewBox="0 0 48 48">
    <rect x="6" y="10" width="36" height="28" rx="4" fill="url(#g-blue)"/>
    <g fill="#cfe5ff"><rect x="10" y="15" width="8" height="8" rx="1"/><rect x="20" y="15" width="8" height="8" rx="1"/><rect x="30" y="15" width="8" height="8" rx="1"/><rect x="10" y="25" width="8" height="8" rx="1"/><rect x="20" y="25" width="8" height="8" rx="1"/></g>
    <rect x="30" y="25" width="8" height="8" rx="1" fill="#4fe0b5"/>
  </symbol>
  <symbol id="ic-gateway" viewBox="0 0 48 48">
    <path d="M24 5 L40 11 V23 C40 33 33 40 24 43 C15 40 8 33 8 23 V11 Z" fill="url(#g-blue)"/>
    <path d="M15 24 h18 M27 18 l6 6 l-6 6" stroke="#fff" stroke-width="3.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
  </symbol>
  <symbol id="ic-devops" viewBox="0 0 48 48">
    <path d="M24 24 C19 16 9 16 9 24 C9 32 19 32 24 24 C29 16 39 16 39 24 C39 32 29 32 24 24 Z" stroke="url(#g-blue)" stroke-width="5" fill="none"/>
  </symbol>
  <symbol id="ic-git" viewBox="0 0 48 48">
    <path d="M14 10 V38 M14 30 C14 22 34 24 34 16" stroke="#ea6a1f" stroke-width="3.4" fill="none"/>
    <circle cx="14" cy="10" r="5" fill="url(#g-orange)"/><circle cx="14" cy="38" r="5" fill="url(#g-orange)"/><circle cx="34" cy="14" r="5" fill="url(#g-orange)"/>
  </symbol>
  <symbol id="ic-copilot" viewBox="0 0 48 48">
    <path d="M24 4 C26 16 32 22 44 24 C32 26 26 32 24 44 C22 32 16 26 4 24 C16 22 22 16 24 4 Z" fill="url(#g-purple)"/>
    <path d="M37 5 C37.8 9 39 10.2 43 11 C39 11.8 37.8 13 37 17 C36.2 13 35 11.8 31 11 C35 10.2 36.2 9 37 5 Z" fill="#2ccf9a"/>
    <path d="M11 33 C11.6 36 12.5 36.9 15.5 37.5 C12.5 38.1 11.6 39 11 42 C10.4 39 9.5 38.1 6.5 37.5 C9.5 36.9 10.4 36 11 33 Z" fill="#f2a900"/>
  </symbol>
  <symbol id="ic-users" viewBox="0 0 48 48">
    <circle cx="15" cy="17" r="5.5" fill="#7fb8ff"/><circle cx="33" cy="17" r="5.5" fill="#7fb8ff"/>
    <path d="M5 34 c0 -6 4.5 -10 10 -10 s10 4 10 10 Z M23 34 c0 -6 4.5 -10 10 -10 s10 4 10 10 Z" fill="#7fb8ff"/>
    <circle cx="24" cy="15" r="7" fill="url(#g-blue)"/>
    <path d="M11 40 c0 -8 6 -13 13 -13 s13 5 13 13 Z" fill="url(#g-blue)"/>
  </symbol>
  <symbol id="ic-domain" viewBox="0 0 48 48">
    <rect x="22" y="6" width="18" height="36" rx="2" fill="url(#g-purple)"/>
    <rect x="8" y="18" width="16" height="24" rx="2" fill="#9a7cf0"/>
    <g fill="#efe7ff"><rect x="26" y="11" width="4" height="4"/><rect x="32" y="11" width="4" height="4"/><rect x="26" y="19" width="4" height="4"/><rect x="32" y="19" width="4" height="4"/><rect x="26" y="27" width="4" height="4"/><rect x="32" y="27" width="4" height="4"/><rect x="12" y="23" width="3.5" height="3.5"/><rect x="17" y="23" width="3.5" height="3.5"/><rect x="12" y="30" width="3.5" height="3.5"/><rect x="17" y="30" width="3.5" height="3.5"/></g>
  </symbol>
  <symbol id="ic-euro" viewBox="0 0 48 48">
    <circle cx="24" cy="24" r="21" fill="url(#g-orange)" stroke="#fff" stroke-width="3"/>
    <path d="M31 15.5 a10 10 0 1 0 0 17 M12 21.5 h14 M12 27 h12" stroke="#fff" stroke-width="3.4" fill="none" stroke-linecap="round"/>
  </symbol>
  <symbol id="ic-warn" viewBox="0 0 48 48">
    <path d="M24 5 L45 41 H3 Z" fill="#d13438" stroke="#fff" stroke-width="2" stroke-linejoin="round"/>
    <path d="M24 17 v12" stroke="#fff" stroke-width="4" stroke-linecap="round"/><circle cx="24" cy="35" r="2.4" fill="#fff"/>
  </symbol>
  <symbol id="ic-azure" viewBox="0 0 48 48">
    <path d="M13 38 a9 9 0 0 1 -1 -18 a13 13 0 0 1 25 -2 a9 9 0 0 1 0 20 Z" fill="url(#g-blue)"/>
  </symbol>
  <symbol id="ic-purview" viewBox="0 0 48 48">
    <path d="M24 5 L40 11 V23 C40 33 33 40 24 43 C15 40 8 33 8 23 V11 Z" fill="url(#g-teal)"/>
    <path d="M14 24 C18 18 30 18 34 24 C30 30 18 30 14 24 Z" fill="#fff"/><circle cx="24" cy="24" r="3.6" fill="#0b8f7c"/>
  </symbol>
  <symbol id="ic-excel" viewBox="0 0 48 48">
    <rect x="14" y="7" width="28" height="34" rx="3" fill="#cfeedd"/>
    <path d="M28 7 v34 M14 18 h28 M14 29 h28" stroke="#21a366" stroke-width="1.6"/>
    <rect x="6" y="14" width="20" height="20" rx="3" fill="#107c41"/>
    <path d="M11 19 l10 10 M21 19 l-10 10" stroke="#fff" stroke-width="3" stroke-linecap="round"/>
  </symbol>
  <symbol id="ic-pause" viewBox="0 0 48 48">
    <circle cx="24" cy="24" r="19" fill="#eef2f8" stroke="#8a96aa" stroke-width="2"/>
    <rect x="17" y="15" width="5" height="18" rx="1.5" fill="#5b6577"/><rect x="26" y="15" width="5" height="18" rx="1.5" fill="#5b6577"/>
  </symbol>
</defs>
"""


def esc(s):
    return escape(str(s))


def svg_open(w, h, title, desc=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" font-family="{FONT}">'
            f'<title>{esc(title)}</title><desc>{esc(desc)}</desc>{DEFS}')


def svg_close():
    return "</svg>"


def rect(x, y, w, h, fill="#fff", stroke=None, rx=14, sw=1.5, shadow=None, dash=None, opacity=None):
    a = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"'
    if stroke:
        a += f' stroke="{stroke}" stroke-width="{sw}"'
    if dash:
        a += f' stroke-dasharray="{dash}"'
    if shadow:
        a += f' filter="url(#{shadow})"'
    if opacity is not None:
        a += f' opacity="{opacity}"'
    return a + "/>"


def text(x, y, s, size=16, weight=400, color=None, anchor="start", italic=False, ls=None):
    color = color or C["ink"]
    a = f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}"'
    if italic:
        a += ' font-style="italic"'
    if ls:
        a += f' letter-spacing="{ls}"'
    return a + f">{esc(s)}</text>"


def lines(x, y, items, size=14, lh=None, color=None, weight=400, anchor="start"):
    lh = lh or size * 1.35
    return "".join(text(x, y + i * lh, s, size, weight, color, anchor) for i, s in enumerate(items))


def icon(name, x, y, size=40):
    return f'<use href="#ic-{name}" xlink:href="#ic-{name}" x="{x}" y="{y}" width="{size}" height="{size}"/>'


def arrow(points, color="#1f6fe5", marker="arr-blue", sw=2.5, dash=None, both=False):
    d = "M" + " L".join(f"{x},{y}" for x, y in points)
    a = f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linejoin="round" marker-end="url(#{marker})"'
    if both:
        a += f' marker-start="url(#{marker})"'
    if dash:
        a += f' stroke-dasharray="{dash}"'
    return a + "/>"


def pill(x, y, w, h, label, fill, color="#fff", size=13, weight=600):
    return rect(x, y, w, h, fill, rx=h / 2) + text(x + w / 2, y + h / 2 + size * 0.36, label, size, weight, color, "middle")


def euro(x, y, n, size=30):
    """Kostenmarker mit Nummer."""
    return (icon("euro", x, y, size) +
            f'<circle cx="{x + size - 3}" cy="{y + 3}" r="9" fill="#14213d" stroke="#fff" stroke-width="2"/>' +
            text(x + size - 3, y + 7.5, n, 11.5, 700, "#fff", "middle"))


def item_tile(x, y, name, label, w=96, h=86, isize=38):
    return (rect(x, y, w, h, "#fff", C["line"], 12, 1, "shadow-s") +
            icon(name, x + (w - isize) / 2, y + 9, isize) +
            text(x + w / 2, y + h - 13, label, 12.5, 600, C["ink"], "middle"))

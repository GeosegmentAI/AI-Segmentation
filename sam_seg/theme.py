#izgledi, paleta, stilovi (QSS), SVG ikonice i pomoćni widgeti.
#
# Dizajn: tople neutralne podloge, tamno mastilo za tekst i primarne akcije, jedan akcent (tirkiz iz loga).
# Struktura se drži tipografije i 1px linija, bez kartica sa senkama i bez gradijenata.
import os

from qgis.PyQt.QtCore import QByteArray, Qt
from qgis.PyQt.QtGui import QFont, QIcon, QPainter, QPixmap
from qgis.PyQt.QtSvg import QSvgRenderer
from qgis.PyQt.QtWidgets import (QFrame, QGroupBox, QHBoxLayout, QLabel, QPushButton, QScrollArea, QVBoxLayout,
                                 QWidget)

APP_NAME = "GeoSegment AI"
TOTAL_STEPS = 6

#paleta
BG = "#FAF9F6"            # podloga panela
SURFACE = "#FFFFFF"       # polja za unos
INK = "#141412"           # tekst i primarno dugme
INK_HOVER = "#2E2E2A"
TEXT = "#1C1C1A"
MUTED = "#6F6E69"
FAINT = "#A3A29B"
BORDER = "#E5E5E0"
BORDER_STRONG = "#CFCEC6"
HOVER_BG = "#F1F0EB"

ACCENT = "#1F7A6E"        # jedini akcent, iz loga
ACCENT_HOVER = "#17635A"
ACCENT_SOFT = "#E6EFEC"
ACCENT_TINT = "#BBD8D1"

DANGER = "#B3382C"
DANGER_HOVER = "#8F2C22"
DANGER_SOFT = "#F7EBE9"
WARNING = "#A8741A"

SUCCESS = ACCENT          # potvrde koriste akcent (nema posebnog zelenog)
PRIMARY = INK

_ICON_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "icons").replace("\\", "/")

# logo (puna boja, ne menja se sa temom)
LOGO_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">'
    '<g fill="#1F7A6E"><polygon points="8,14 35,5 43,23 25,38 5,31"/><polygon points="40,5 73,9 94,25 69,33 48,21"/>'
    '<polygon points="5,36 22,43 18,61 5,75"/><polygon points="77,36 95,30 91,65 76,58"/>'
    '<polygon points="5,81 23,66 40,81 35,96 14,91"/><polygon points="45,83 62,72 75,66 91,71 80,91 40,96"/></g>'
    '<polygon points="29,39 48,26 61,39 72,38 69,55 61,58 64,67 43,78 34,64 24,61 28,50 38,45" fill="#B8E986"/>'
    '<g fill="#132A24" stroke="#B8E986" stroke-width="1.5"><circle cx="29" cy="39" r="2.3"/>'
    '<circle cx="48" cy="26" r="2.3"/><circle cx="72" cy="38" r="2.3"/><circle cx="64" cy="67" r="2.3"/>'
    '<circle cx="43" cy="78" r="2.3"/><circle cx="24" cy="61" r="2.3"/></g></svg>'
)

# ikonice (24×24, linijske)
ICONS = {
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 3.6-6 8-6s8 2 8 6"/>',
    "browser": '<rect x="3" y="4" width="18" height="16" rx="2.5"/><path d="M3 9h18"/>'
               '<path d="M6.5 6.5h.01M9 6.5h.01"/><path d="m10 13 2 2 3.5-3.5"/>',
    "layers": '<path d="M12 3 2.5 8 12 13l9.5-5z"/><path d="m2.5 12.5 9.5 5 9.5-5"/><path d="m2.5 17 9.5 5 9.5-5"/>',
    "draw": '<path d="M5 18 3.5 7.5 11 3l8.5 5.5-2.5 11z"/><circle cx="3.5" cy="7.5" r="1.3" fill="currentColor"/>'
            '<circle cx="11" cy="3" r="1.3" fill="currentColor"/><circle cx="19.5" cy="8.5" r="1.3" fill="currentColor"/>',
    "sparkle": '<path d="M12 3c.6 3.9 2.1 5.4 6 6-3.9.6-5.4 2.1-6 6-.6-3.9-2.1-5.4-6-6 3.9-.6 5.4-2.1 6-6z"/>'
               '<path d="M19 15c.3 1.7.9 2.4 2.5 2.7-1.6.3-2.2 1-2.5 2.7-.3-1.7-.9-2.4-2.5-2.7 1.6-.3 2.2-1 2.5-2.7z"/>',
    "sliders": '<path d="M4 6h9M17 6h3M4 12h3M11 12h9M4 18h11M19 18h1"/>'
               '<circle cx="15" cy="6" r="2"/><circle cx="9" cy="12" r="2"/><circle cx="17" cy="18" r="2"/>',
    "wand": '<path d="m4 20 10-10"/><path d="m14.5 3 1.2 2.8L18.5 7l-2.8 1.2L14.5 11l-1.2-2.8L10.5 7l2.8-1.2z"/>'
            '<path d="M19 13v3M17.5 14.5h3"/>',
    "shapes": '<rect x="5" y="5" width="14" height="14" rx="1.5"/><path d="M3 8V3h5M16 3h5v5M21 16v5h-5M8 21H3v-5"/>',
    "eye": '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
}


def _render(svg, size):
    renderer = QSvgRenderer(QByteArray(svg.encode()))
    dpr = 2  # oštro i na ekranima visoke rezolucije
    pm = QPixmap(size * dpr, size * dpr)
    pm.fill(Qt.transparent)
    p = QPainter(pm)
    renderer.render(p)
    p.end()
    pm.setDevicePixelRatio(dpr)
    return pm


def svg_pixmap(name, color=INK, size=22):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="{color}" '
           f'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" color="{color}">'
           f'{ICONS[name].replace("currentColor", color)}</svg>')
    return _render(svg, size)


def logo_pixmap(size=24):
    return _render(LOGO_SVG, size)


def app_icon():
    return QIcon(logo_pixmap(64))


# stilovi
QSS = f"""
#GeoSegRoot {{ background: {BG}; }}
/* osnovni tekst (tip-selektori imaju najmanju prednost -> #Naslovi ispod ih nadjačavaju) */
QLabel {{ color: {TEXT}; font-size: 12px; font-weight: 400; }}
QCheckBox, QLineEdit, QSpinBox, QComboBox {{ font-size: 12px; font-weight: 400; }}
#GeoSegRoot QScrollArea, #GeoSegRoot QScrollArea > QWidget > QWidget {{ background: transparent; border: none; }}
QToolTip {{ background: {INK}; color: {BG}; border: 1px solid {INK}; padding: 4px 6px; font-size: 11px; }}

/* zaglavlje: bez kartice, samo linija ispod */
#Header {{ background: transparent; border: none; border-bottom: 1px solid {BORDER}; }}
#Brand {{ font-size: 13px; font-weight: 600; color: {INK}; }}
#User {{ font-size: 11px; color: {MUTED}; font-weight: 400; }}
#Quota {{ font-size: 10px; color: {MUTED}; }}

/* naslov koraka */
#StepIcon {{ background: transparent; border: 1px solid {BORDER_STRONG}; border-radius: 6px; }}
#StepKicker {{ color: {ACCENT}; font-size: 10px; font-weight: 600; }}
#StepTitle {{ font-size: 16px; font-weight: 600; color: {INK}; }}
#StepSub {{ color: {MUTED}; font-size: 11px; }}
#StepBar {{ background: {BORDER}; border: none; border-radius: 1px; }}
#StepBar[done="true"] {{ background: {ACCENT}; }}
#HeroTitle {{ font-size: 22px; font-weight: 600; color: {INK}; }}
#HeroSub {{ color: {MUTED}; font-size: 12px; }}

/* tekst */
#Muted {{ color: {MUTED}; font-size: 11px; }}
#Error {{ color: {DANGER}; }}
#Count {{ font-size: 38px; font-weight: 300; color: {INK}; }}
#Status {{ color: {TEXT}; font-size: 11px; }}
#CardTitle {{ font-size: 14px; font-weight: 600; color: {INK}; }}

/* sekcije: naslov na tankoj liniji, bez kutije */
QGroupBox {{
    background: transparent; border: none; border-top: 1px solid {BORDER}; border-radius: 0;
    margin-top: 8px; padding: 16px 0 4px 0; font-weight: 600; font-size: 11px; color: {MUTED};
}}
QGroupBox::title {{ subcontrol-origin: margin; subcontrol-position: top left; left: 0; padding: 0 8px 0 0;
    background: {BG}; color: {MUTED}; }}

/* izbor moda: jedino mesto gde postoji okvir */
#ModeCard {{ background: {SURFACE}; border: 1px solid {BORDER}; border-radius: 6px; }}
#ModeCard:hover {{ border-color: {INK}; }}

/* dugmad */
QPushButton {{
    min-height: 28px; border-radius: 5px; padding: 3px 12px; font-weight: 500; font-size: 12px;
    border: 1px solid {BORDER_STRONG}; background: {SURFACE}; color: {INK};
}}
QPushButton:hover {{ background: {HOVER_BG}; border-color: {FAINT}; }}
QPushButton:pressed {{ background: {BORDER}; }}
QPushButton:disabled {{ color: {FAINT}; background: transparent; border-color: {BORDER}; }}
QPushButton[variant="primary"] {{
    min-height: 34px; border: 1px solid {INK}; color: {BG}; font-size: 12px; font-weight: 600; background: {INK};
}}
QPushButton[variant="primary"]:hover {{ background: {INK_HOVER}; border-color: {INK_HOVER}; }}
QPushButton[variant="primary"]:disabled {{ background: {BORDER}; border-color: {BORDER}; color: {FAINT}; }}
QPushButton[variant="success"] {{ border: 1px solid {ACCENT}; color: white; background: {ACCENT}; }}
QPushButton[variant="success"]:hover {{ background: {ACCENT_HOVER}; border-color: {ACCENT_HOVER}; }}
QPushButton[variant="upgrade"] {{
    min-height: 34px; border: 1px solid {ACCENT}; color: white; font-size: 12px; font-weight: 600; background: {ACCENT};
}}
QPushButton[variant="upgrade"]:hover {{ background: {ACCENT_HOVER}; border-color: {ACCENT_HOVER}; }}
QPushButton[variant="ghost"] {{
    min-height: 22px; border: none; background: transparent; color: {MUTED}; padding: 2px 6px;
}}
QPushButton[variant="ghost"]:hover {{ color: {INK}; background: transparent; }}
QPushButton[variant="link"] {{
    min-height: 22px; border: none; background: transparent; color: {ACCENT}; font-weight: 600; padding: 2px 6px;
}}
QPushButton[variant="link"]:hover {{ color: {ACCENT_HOVER}; background: transparent; }}
QPushButton[variant="danger"] {{ border: 1px solid {DANGER}; color: {DANGER}; background: {SURFACE}; }}
QPushButton[variant="danger"]:hover {{ background: {DANGER_SOFT}; border-color: {DANGER}; }}
QPushButton[variant="active"] {{ background: {ACCENT}; border: 1px solid {ACCENT}; color: white; }}
QPushButton[variant="active"]:hover {{ background: {ACCENT_HOVER}; border-color: {ACCENT_HOVER}; }}
QPushButton[variant="toggle"]:checked {{ background: {ACCENT}; border: 1px solid {ACCENT}; color: white; }}
QPushButton[variant="toggle-danger"]:checked {{ background: {DANGER}; border: 1px solid {DANGER}; color: white; }}
QPushButton[variant="toggle-primary"]:checked {{ background: {INK}; border: 1px solid {INK}; color: {BG}; }}

/* polja */
QLineEdit, QSpinBox, QComboBox {{
    border: 1px solid {BORDER_STRONG}; border-radius: 5px; padding: 4px 8px; background: {SURFACE};
    color: {TEXT}; min-height: 22px; selection-background-color: {ACCENT}; selection-color: white;
}}
QLineEdit:hover, QSpinBox:hover, QComboBox:hover {{ border-color: {FAINT}; }}
QLineEdit:focus, QSpinBox:focus, QComboBox:focus {{ border: 1px solid {ACCENT}; }}
QLineEdit::placeholder {{ color: {FAINT}; }}
QSpinBox::up-button {{ subcontrol-origin: border; subcontrol-position: top right; width: 18px; border: none; background: transparent; }}
QSpinBox::down-button {{ subcontrol-origin: border; subcontrol-position: bottom right; width: 18px; border: none; background: transparent; }}
QSpinBox::up-arrow {{ image: url("{_ICON_DIR}/chevron-up.svg"); width: 10px; height: 10px; }}
QSpinBox::down-arrow {{ image: url("{_ICON_DIR}/chevron.svg"); width: 10px; height: 10px; }}
QComboBox::drop-down {{ border: none; width: 24px; }}
QComboBox::down-arrow {{ image: url("{_ICON_DIR}/chevron.svg"); width: 12px; height: 12px; }}
QComboBox QAbstractItemView {{
    border: 1px solid {BORDER_STRONG}; background: {SURFACE}; color: {TEXT};
    selection-background-color: {ACCENT_SOFT}; selection-color: {INK}; outline: 0;
}}

/* kvačice */
QCheckBox {{ color: {TEXT}; spacing: 8px; }}
QCheckBox::indicator {{
    width: 14px; height: 14px; border: 1px solid {BORDER_STRONG}; border-radius: 3px; background: {SURFACE};
}}
QCheckBox::indicator:hover {{ border-color: {FAINT}; }}
QCheckBox::indicator:checked {{ background: {ACCENT}; border-color: {ACCENT}; image: url("{_ICON_DIR}/check.svg"); }}
QCheckBox::indicator:disabled {{ background: {BORDER}; border-color: {BORDER}; }}

/* klizači */
QSlider::groove:horizontal {{ height: 2px; background: {BORDER_STRONG}; border-radius: 1px; }}
QSlider::sub-page:horizontal {{ background: {ACCENT}; border-radius: 1px; }}
QSlider::handle:horizontal {{
    background: {INK}; border: 2px solid {BG}; width: 10px; height: 10px; margin: -6px 0; border-radius: 7px;
}}
QSlider::handle:horizontal:hover {{ background: {ACCENT}; }}

/* progress */
QProgressBar {{
    border: 1px solid {BORDER}; background: {SURFACE}; border-radius: 3px; text-align: center;
    color: {INK}; font-size: 10px; font-weight: 600; min-height: 14px; max-height: 14px;
}}
QProgressBar::chunk {{ background: {ACCENT_TINT}; border-radius: 2px; }}
#QuotaBar {{ border: none; background: {BORDER}; border-radius: 1px; min-height: 3px; max-height: 3px; }}
#QuotaBar::chunk {{ background: {ACCENT}; border-radius: 1px; }}
#QuotaBar[level="warn"]::chunk {{ background: {WARNING}; }}
#QuotaBar[level="full"]::chunk {{ background: {DANGER}; }}

/* tabovi: podvučeni, bez ispuna */
QTabWidget::pane {{ border: none; border-top: 1px solid {BORDER}; }}
QTabBar::tab {{
    background: transparent; color: {MUTED}; padding: 6px 8px; margin-right: 6px; min-width: 44px;
    border-bottom: 2px solid transparent; font-weight: 500; font-size: 12px;
}}
QTabBar::tab:hover {{ color: {INK}; }}
QTabBar::tab:selected {{ color: {INK}; border-bottom: 2px solid {ACCENT}; }}

/* skrol: tanak, bez strelica */
QScrollBar:vertical {{ width: 8px; background: transparent; margin: 0; }}
QScrollBar::handle:vertical {{ background: {BORDER_STRONG}; border-radius: 4px; min-height: 28px; }}
QScrollBar::handle:vertical:hover {{ background: {FAINT}; }}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{ height: 0; }}
QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {{ background: transparent; }}
"""


# pomoćni widgeti

def flatten_boxes(root):
    """Sekcije (QGroupBox) su bez kutije: sadržaj ide do leve ivice, poravnat sa naslovom."""
    for box in root.findChildren(QGroupBox):
        if box.layout() is not None:
            box.layout().setContentsMargins(0, 0, 0, 0)


def repolish(w):
    w.style().unpolish(w)
    w.style().polish(w)


def button(text, variant=None, slot=None, checkable=False):
    b = QPushButton(text)
    if variant:
        b.setProperty("variant", variant)
    b.setCheckable(checkable)
    b.setCursor(Qt.PointingHandCursor)
    if slot:
        (b.toggled if checkable else b.clicked).connect(slot)
    return b


def label(text="", role=None, center=False):
    lbl = QLabel(text)
    lbl.setWordWrap(True)
    if role:
        lbl.setObjectName(role)
    if center:
        lbl.setAlignment(Qt.AlignCenter)
    return lbl


# Ikonica u okviru od 1px + '01 / 06' + naslov + podnaslov + traka sa napretkom (6 segmenata).
def step_header(icon, step, title, subtitle=""):
    w = QWidget()
    outer = QVBoxLayout(w)
    outer.setContentsMargins(0, 2, 0, 8)
    outer.setSpacing(10)
    h = QHBoxLayout()
    h.setSpacing(12)
    badge = QLabel()
    badge.setObjectName("StepIcon")
    badge.setFixedSize(38, 38)
    badge.setAlignment(Qt.AlignCenter)
    badge.setPixmap(svg_pixmap(icon, INK, 20))
    h.addWidget(badge, 0, Qt.AlignTop)
    col = QVBoxLayout()
    col.setSpacing(1)
    if step:
        kicker = label(f"{step:02d} / {TOTAL_STEPS:02d}", "StepKicker")
        kicker.setWordWrap(False)
        f = QFont(kicker.font())
        f.setLetterSpacing(QFont.AbsoluteSpacing, 1.0)
        kicker.setFont(f)
        col.addWidget(kicker)
    col.addWidget(label(title, "StepTitle"))
    if subtitle:
        col.addWidget(label(subtitle, "StepSub"))
    h.addLayout(col, 1)
    outer.addLayout(h)
    if step:
        bars = QHBoxLayout()
        bars.setSpacing(3)
        for i in range(1, TOTAL_STEPS + 1):
            seg = QFrame()
            seg.setObjectName("StepBar")
            seg.setFixedHeight(2)
            seg.setProperty("done", "true" if i <= step else "false")
            bars.addWidget(seg, 1)
        outer.addLayout(bars)
    return w


#  Logo sa nazivom (prijava), levo poravnat.

def hero(title, subtitle):
    w = QWidget()
    v = QVBoxLayout(w)
    v.setContentsMargins(0, 0, 0, 6)
    v.setSpacing(8)
    logo = QLabel()
    logo.setPixmap(logo_pixmap(56))
    logo.setAlignment(Qt.AlignLeft)
    v.addWidget(logo)
    v.addSpacing(6)
    v.addWidget(label(title, "HeroTitle"))
    v.addWidget(label(subtitle, "HeroSub"))
    return w

# Panel: naslov koraka, sadržaj koji se skroluje i dugmad fiksirana dole.

def screen(header, body, footer=()):
    w = QWidget()
    lay = QVBoxLayout(w)
    lay.setContentsMargins(0, 0, 0, 0)
    lay.setSpacing(8)
    if header is not None:
        lay.addWidget(header)
    inner = QWidget()
    iv = QVBoxLayout(inner)
    iv.setContentsMargins(0, 0, 6, 0)
    iv.setSpacing(8)
    for x in body:
        iv.addWidget(x) if isinstance(x, QWidget) else iv.addLayout(x)
    iv.addStretch()
    scroll = QScrollArea()
    scroll.setWidgetResizable(True)
    scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)  # sadržaj prati širinu panela
    scroll.setFrameShape(QFrame.NoFrame)
    scroll.setWidget(inner)
    lay.addWidget(scroll, 1)
    for x in footer:
        lay.addWidget(x) if isinstance(x, QWidget) else lay.addLayout(x)
    return w


#Kratki paneli (prijava, čekanje): sadržaj vertikalno centriran.
def centered(*widgets):
    w = QWidget()
    lay = QVBoxLayout(w)
    lay.setSpacing(10)
    lay.addStretch()
    for x in widgets:
        lay.addWidget(x)
    lay.addStretch()
    return w

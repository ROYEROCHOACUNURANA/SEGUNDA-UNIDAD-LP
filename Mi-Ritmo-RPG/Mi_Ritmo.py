"""Mi Ritmo RPG · Agenda estudiantil gamificada privada (Archivo único Python 3)."""

# === config.py ===
"""Configuración global, constantes, temas, presets de avatar y datos iniciales de Mi Ritmo RPG."""

GASTOS = ("Comida", "Transporte", "Estudios", "Salud", "Ocio", "Otros")
INGRESOS = ("Mesada", "Trabajo", "Beca", "Regalo", "Otros")

ANIMOS = {
    "Con energía": "¿Qué te dio energía hoy? Anótalo para volver a ello cuando lo necesites.",
    "Tranquilo": "¿Qué momento te gustaría repetir mañana?",
    "Más o menos": "Un día puede tener de todo. ¿Qué parte te gustaría contar?",
    "Cansado": "Has llegado hasta aquí. ¿Qué podrías dejar para mañana y darte un descanso?",
    "Día difícil": "Puedes escribir a tu ritmo. Si te sirve compañía, piensa en alguien de confianza con quien conversar.",
}

AREAS = ("Salud", "Académico", "Bienestar", "Personal", "Trabajo")
AREA_COLORS = {
    "Salud": "#4ADE80",
    "Académico": "#38BDF8",
    "Bienestar": "#A78BFA",
    "Personal": "#FBBF24",
    "Trabajo": "#FB7185",
    "Estudios": "#38BDF8",
}

FRECUENCIAS = ("Diaria", "Una vez", "Semanal", "Personalizada")
DIFICULTADES = ("Fácil", "Media", "Alta")
DIAS = ("Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom")

TEMAS = {
    "Bosque Oscuro": {
        "id": "bosque",
        "desc": "Principal · Verde esmeralda profundo y neón menta",
        "preview": ["#0D1F17", "#183327", "#4ADE80"],
    },
    "Claro Minimalista": {
        "id": "claro",
        "desc": "Crema suave con tarjetas blancas limpias",
        "preview": ["#F7F7F2", "#FFFFFF", "#16A34A"],
    },
    "Azul Nocturno": {
        "id": "nocturno",
        "desc": "Azul marino profundo con acentos cian",
        "preview": ["#09111E", "#16243B", "#38BDF8"],
    },
    "Lavanda Claro": {
        "id": "lavanda",
        "desc": "Lavanda luminoso con acentos violeta",
        "preview": ["#F3F0FA", "#FFFFFF", "#7C3AED"],
    },
}

TEMA_ALIAS = {
    "Aurora": "Bosque Oscuro",
    "Ultravioleta": "Lavanda Claro",
    "Solar": "Azul Nocturno",
}

PIXEL_ICONS = (
    ("espada", "Espada", "⚔️"),
    ("libro", "Libro", "📚"),
    ("estrella", "Estrella", "⭐"),
    ("paleta", "Creatividad", "🎨"),
    ("escudo", "Escudo", "🛡️"),
    ("corazon", "Salud", "❤️"),
    ("rayo", "Energía", "⚡"),
    ("pesa", "Gimnasio", "🏋️"),
    ("fuego", "Racha", "🔥"),
    ("corona", "Corona", "👑"),
    ("pocion", "Poción", "🧪"),
    ("cofre", "Cofre", "🧰"),
    ("musica", "Música", "🎵"),
    ("planta", "Naturaleza", "🌱"),
    ("cerebro", "Mente", "🧠"),
    ("reloj", "Tiempo", "⏳"),
)

ICONOS_LEGACY = ("📚", "🎯", "🎨", "🎵", "🌱", "🧠", "🏃", "🛠️")

RUTAS = {
    "/": "Hoy",
    "/misiones": "Hoy",
    "/habilidades": "Habilidades",
    "/progreso": "Habilidades",
    "/tienda": "Tienda",
    "/planificador": "Planificador",
    "/agenda": "Planificador",
    "/perfil": "Perfil",
    "/avatar": "Editor de Avatar",
    "/menu": "Módulos",
    "/operaciones": "Operaciones",
    "/registros": "Registros",
    "/diario": "Diario",
    "/copias": "Copias",
    "/tutor": "Tutor IA",
    "/ahorro": "Ahorro",
    "/descanso": "Sueño",
    "/cuidados": "Rutinas",
    "/horario": "Horario",
    "/mes": "Mi mes",
}

AVATAR_OPTIONS = {
    "genero": ["Mujer", "Hombre", "Neutro"],
    "piel": ["Canela", "Clara", "Dorada", "Morena", "Oliva"],
    "pelo": [
        "Coleta alta",
        "Melena larga",
        "Moño doble",
        "Bob elegante",
        "Trenzas",
        "Corto",
        "Ondulado",
        "Despeinado",
        "Rapado",
    ],
    "vello_facial": [
        "Sin vello",
        "Rubor suave",
        "Labial coral",
        "Delineado + Rubor",
        "Barba corta",
        "Bigote retro",
        "Candado",
        "Barba completa",
    ],
    "ropa": [
        "Vestido Aventurera",
        "Falda Escolar RPG",
        "Armadura Valquiria",
        "Kimono Místico",
        "Túnica Aventurero",
        "Sudadera Gamer",
        "Armadura Ligera",
        "Chaqueta Urbana",
        "Capa Mística",
    ],
    "piercings": ["Ninguno", "Aretes estrella", "Aro dorado", "Doble aro", "Piercing ceja", "Nostril"],
    "extras": ["Ninguno", "Lazo pixel", "Gafas neón", "Gafas redondas", "Auriculares", "Cicatriz épica", "Bufanda RPG"],
    "sombreros": [
        "Sin sombrero",
        "Tiara estelar",
        "Diadema orejas",
        "Boina artista",
        "Gorra pixel",
        "Sombrero mago",
        "Corona dorada",
        "Capucha bosque",
    ],
}

AVATAR_PALETTES = {
    "piel": ["#FFE0C8", "#FFD5AD", "#E8B48A", "#C68652", "#9B5F3B", "#6F3E28"],
    "pelo": ["#1F1B2E", "#5A352A", "#A34832", "#E2B256", "#EC4899", "#6D4AFF", "#38BDF8", "#E5E7EB"],
    "vello_facial": ["#F472B6", "#E11D48", "#1F1B2E", "#5A352A", "#A34832", "#9CA3AF", "#E2B256"],
    "ropa": ["#4ADE80", "#EC4899", "#38BDF8", "#A78BFA", "#F59E0B", "#EF4444", "#334155"],
    "piercings": ["#FBBF24", "#F472B6", "#E5E7EB", "#38BDF8", "#4ADE80"],
    "extras": ["#F472B6", "#38BDF8", "#FBBF24", "#A78BFA", "#EF4444", "#4ADE80", "#1E293B"],
    "sombreros": ["#22C55E", "#EC4899", "#7C3AED", "#F59E0B", "#EF4444", "#3B82F6", "#1F2937"],
}

AVATAR_BASE = {
    "nombre": "Aventurero",
    "rango": "Guardabosques NV.10",
    "tema": "Bosque Oscuro",
    "genero": "Mujer",
    "piel": "Canela",
    "piel_color": "#E8B48A",
    "pelo": "Coleta alta",
    "pelo_color": "#5A352A",
    "vello_facial": "Rubor suave",
    "vello_color": "#F472B6",
    "ropa": "Vestido Aventurera",
    "ropa_color": "#4ADE80",
    "piercings": "Aretes estrella",
    "piercing_color": "#FBBF24",
    "extras": "Ninguno",
    "extras_color": "#38BDF8",
    "sombreros": "Boina artista",
    "sombrero_color": "#22C55E",
}

# Galería de estilos predefinidos (Mujer, Hombre y Neutro) aplicables en 1 clic
AVATAR_PRESETS = [
    {
        "id": "exploradora",
        "etiqueta": "Exploradora del Bosque",
        "genero": "Mujer",
        "piel": "Dorada",
        "piel_color": "#E8B48A",
        "pelo": "Coleta alta",
        "pelo_color": "#5A352A",
        "vello_facial": "Rubor suave",
        "vello_color": "#F472B6",
        "ropa": "Vestido Aventurera",
        "ropa_color": "#4ADE80",
        "piercings": "Aretes estrella",
        "piercing_color": "#FBBF24",
        "extras": "Ninguno",
        "extras_color": "#F472B6",
        "sombreros": "Capucha bosque",
        "sombrero_color": "#22C55E",
    },
    {
        "id": "valquiria",
        "etiqueta": "Guerrera Valquiria",
        "genero": "Mujer",
        "piel": "Clara",
        "piel_color": "#FFD5AD",
        "pelo": "Trenzas",
        "pelo_color": "#E2B256",
        "vello_facial": "Delineado + Rubor",
        "vello_color": "#E11D48",
        "ropa": "Armadura Valquiria",
        "ropa_color": "#38BDF8",
        "piercings": "Doble aro",
        "piercing_color": "#FBBF24",
        "extras": "Cicatriz épica",
        "extras_color": "#EF4444",
        "sombreros": "Corona dorada",
        "sombrero_color": "#F59E0B",
    },
    {
        "id": "maga",
        "etiqueta": "Maga Estelar",
        "genero": "Mujer",
        "piel": "Clara",
        "piel_color": "#FFE0C8",
        "pelo": "Melena larga",
        "pelo_color": "#6D4AFF",
        "vello_facial": "Labial coral",
        "vello_color": "#E11D48",
        "ropa": "Kimono Místico",
        "ropa_color": "#A78BFA",
        "piercings": "Aretes estrella",
        "piercing_color": "#38BDF8",
        "extras": "Lazo pixel",
        "extras_color": "#F472B6",
        "sombreros": "Sombrero mago",
        "sombrero_color": "#7C3AED",
    },
    {
        "id": "cyber_girl",
        "etiqueta": "Chica Cyberpunk",
        "genero": "Mujer",
        "piel": "Canela",
        "piel_color": "#C68652",
        "pelo": "Bob elegante",
        "pelo_color": "#EC4899",
        "vello_facial": "Delineado + Rubor",
        "vello_color": "#F472B6",
        "ropa": "Chaqueta Urbana",
        "ropa_color": "#38BDF8",
        "piercings": "Nostril",
        "piercing_color": "#4ADE80",
        "extras": "Gafas neón",
        "extras_color": "#38BDF8",
        "sombreros": "Auriculares" if False else "Diadema orejas",
        "sombrero_color": "#EC4899",
    },
    {
        "id": "estudiante_f",
        "etiqueta": "Estudiante Aesthetic",
        "genero": "Mujer",
        "piel": "Morena",
        "piel_color": "#9B5F3B",
        "pelo": "Moño doble",
        "pelo_color": "#1F1B2E",
        "vello_facial": "Rubor suave",
        "vello_color": "#F472B6",
        "ropa": "Falda Escolar RPG",
        "ropa_color": "#A78BFA",
        "piercings": "Aro dorado",
        "piercing_color": "#FBBF24",
        "extras": "Gafas redondas",
        "extras_color": "#38BDF8",
        "sombreros": "Boina artista",
        "sombrero_color": "#EC4899",
    },
    {
        "id": "guardabosques_m",
        "etiqueta": "Guardabosques",
        "genero": "Hombre",
        "piel": "Canela",
        "piel_color": "#C68652",
        "pelo": "Corto",
        "pelo_color": "#1F1B2E",
        "vello_facial": "Barba corta",
        "vello_color": "#1F1B2E",
        "ropa": "Túnica Aventurero",
        "ropa_color": "#4ADE80",
        "piercings": "Ninguno",
        "piercing_color": "#FBBF24",
        "extras": "Bufanda RPG",
        "extras_color": "#4ADE80",
        "sombreros": "Capucha bosque",
        "sombrero_color": "#22C55E",
    },
    {
        "id": "caballero_m",
        "etiqueta": "Caballero Arcano",
        "genero": "Hombre",
        "piel": "Dorada",
        "piel_color": "#E8B48A",
        "pelo": "Ondulado",
        "pelo_color": "#5A352A",
        "vello_facial": "Barba completa",
        "vello_color": "#5A352A",
        "ropa": "Armadura Ligera",
        "ropa_color": "#38BDF8",
        "piercings": "Ninguno",
        "piercing_color": "#FBBF24",
        "extras": "Cicatriz épica",
        "extras_color": "#EF4444",
        "sombreros": "Corona dorada",
        "sombrero_color": "#F59E0B",
    },
    {
        "id": "gamer_m",
        "etiqueta": "Gamer Retro",
        "genero": "Hombre",
        "piel": "Clara",
        "piel_color": "#FFD5AD",
        "pelo": "Despeinado",
        "pelo_color": "#38BDF8",
        "vello_facial": "Sin vello",
        "vello_color": "#1F1B2E",
        "ropa": "Sudadera Gamer",
        "ropa_color": "#A78BFA",
        "piercings": "Piercing ceja",
        "piercing_color": "#E5E7EB",
        "extras": "Auriculares",
        "extras_color": "#4ADE80",
        "sombreros": "Gorra pixel",
        "sombrero_color": "#3B82F6",
    },
    {
        "id": "alquimista_m",
        "etiqueta": "Alquimista Urbano",
        "genero": "Hombre",
        "piel": "Morena",
        "piel_color": "#6F3E28",
        "pelo": "Rapado",
        "pelo_color": "#1F1B2E",
        "vello_facial": "Candado",
        "vello_color": "#1F1B2E",
        "ropa": "Capa Mística",
        "ropa_color": "#F59E0B",
        "piercings": "Aro dorado",
        "piercing_color": "#FBBF24",
        "extras": "Gafas redondas",
        "extras_color": "#FBBF24",
        "sombreros": "Sin sombrero",
        "sombrero_color": "#1F2937",
    },
    {
        "id": "ninja_n",
        "etiqueta": "Ninja Estelar",
        "genero": "Neutro",
        "piel": "Dorada",
        "piel_color": "#E8B48A",
        "pelo": "Despeinado",
        "pelo_color": "#6D4AFF",
        "vello_facial": "Sin vello",
        "vello_color": "#1F1B2E",
        "ropa": "Kimono Místico",
        "ropa_color": "#334155",
        "piercings": "Doble aro",
        "piercing_color": "#38BDF8",
        "extras": "Bufanda RPG",
        "extras_color": "#EF4444",
        "sombreros": "Tiara estelar",
        "sombrero_color": "#F59E0B",
    },
]

XP_PER_LEVEL = 500
SKILL_XP_PER_LEVEL = 100

# === db.py ===
"""Capa de persistencia SQLite, migraciones, datos iniciales y copias de seguridad."""

from contextlib import closing
from datetime import date, timedelta
from pathlib import Path
import base64
import re
import sqlite3
from uuid import UUID, uuid4


BASE_PATH = Path(__file__).resolve().with_name("mi_ritmo.sqlite3")

CORE_SQL = """
CREATE TABLE IF NOT EXISTS movimientos (
  id TEXT PRIMARY KEY,
  fecha TEXT NOT NULL,
  tipo TEXT NOT NULL,
  categoria TEXT NOT NULL,
  centimos INTEGER NOT NULL CHECK(centimos>0),
  nota TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS movimientos_fecha ON movimientos(fecha);

CREATE TABLE IF NOT EXISTS diario (
  fecha TEXT PRIMARY KEY,
  animo TEXT NOT NULL,
  texto TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS limites (
  fecha TEXT PRIMARY KEY,
  centimos INTEGER NOT NULL CHECK(centimos>0)
);
"""

JUEGO_SQL = """
CREATE TABLE IF NOT EXISTS habilidades(
  nombre TEXT PRIMARY KEY,
  icono TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS misiones(
  id TEXT PRIMARY KEY,
  nombre TEXT NOT NULL,
  area TEXT NOT NULL,
  habilidad TEXT NOT NULL REFERENCES habilidades(nombre),
  inicio TEXT NOT NULL,
  fin TEXT NOT NULL,
  frecuencia TEXT NOT NULL,
  dias TEXT NOT NULL,
  hora TEXT NOT NULL,
  plazo TEXT NOT NULL,
  minutos INTEGER NOT NULL,
  dificultad TEXT NOT NULL,
  xp INTEGER NOT NULL,
  monedas INTEGER NOT NULL,
  energia INTEGER NOT NULL,
  vida INTEGER NOT NULL,
  varias INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS acciones(
  id TEXT PRIMARY KEY,
  mision TEXT NOT NULL REFERENCES misiones(id),
  fecha TEXT NOT NULL,
  estado TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS acciones_fecha ON acciones(fecha,mision);

CREATE TABLE IF NOT EXISTS premios(
  id TEXT PRIMARY KEY,
  nombre TEXT NOT NULL,
  coste INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS canjes(
  id TEXT PRIMARY KEY,
  premio TEXT NOT NULL REFERENCES premios(id),
  fecha TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS perfil(
  id INTEGER PRIMARY KEY CHECK(id=1),
  nombre TEXT NOT NULL,
  tema TEXT NOT NULL,
  piel TEXT NOT NULL,
  pelo TEXT NOT NULL,
  sombrero TEXT NOT NULL,
  gafas TEXT NOT NULL,
  ropa TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS enfoque(
  id INTEGER PRIMARY KEY CHECK(id=1),
  nombre TEXT NOT NULL,
  termina INTEGER NOT NULL
);
"""

PLUS_SQL = """
CREATE TABLE IF NOT EXISTS plan_dia(
  mision TEXT REFERENCES misiones(id),
  fecha TEXT,
  hora TEXT NOT NULL,
  PRIMARY KEY(mision,fecha)
);
CREATE TABLE IF NOT EXISTS lugares(
  nombre TEXT PRIMARY KEY,
  lat REAL CHECK(lat BETWEEN -90 AND 90),
  lon REAL CHECK(lon BETWEEN -180 AND 180)
);
CREATE TABLE IF NOT EXISTS metas(
  id TEXT PRIMARY KEY,
  nombre TEXT NOT NULL,
  objetivo INTEGER CHECK(objetivo>0),
  fin TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS metas_diarias(
  meta TEXT PRIMARY KEY REFERENCES metas(id),
  valor INTEGER NOT NULL CHECK(valor>0)
);
CREATE TABLE IF NOT EXISTS aportes(
  id TEXT PRIMARY KEY,
  meta TEXT REFERENCES metas(id),
  fecha TEXT NOT NULL,
  valor INTEGER CHECK(valor>0)
);
CREATE TABLE IF NOT EXISTS noches(
  fecha TEXT PRIMARY KEY,
  dormir TEXT NOT NULL,
  despertar TEXT NOT NULL,
  minutos INTEGER CHECK(minutos BETWEEN 1 AND 1440)
);
CREATE TABLE IF NOT EXISTS rutinas(
  id TEXT PRIMARY KEY,
  nombre TEXT NOT NULL,
  inicio TEXT NOT NULL,
  fin TEXT NOT NULL DEFAULT ''
);
CREATE TABLE IF NOT EXISTS pruebas(
  rutina TEXT REFERENCES rutinas(id),
  fecha TEXT NOT NULL,
  estado TEXT NOT NULL CHECK(estado IN ('Por revisar','Cumplida','Incumplida')),
  foto TEXT NOT NULL,
  nota TEXT NOT NULL,
  PRIMARY KEY(rutina,fecha)
);
CREATE TABLE IF NOT EXISTS bitacora(
  id TEXT PRIMARY KEY,
  rutina TEXT REFERENCES rutinas(id),
  fecha TEXT NOT NULL,
  instante TEXT NOT NULL,
  detalle TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS archivos(
  id TEXT PRIMARY KEY,
  nombre TEXT NOT NULL,
  datos TEXT NOT NULL,
  borrador TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS bloques(
  id TEXT PRIMARY KEY,
  dia INTEGER CHECK(dia BETWEEN 0 AND 6),
  inicio TEXT NOT NULL,
  fin TEXT NOT NULL,
  nombre TEXT NOT NULL,
  lugar TEXT NOT NULL,
  aviso INTEGER CHECK(aviso BETWEEN 0 AND 120),
  UNIQUE(dia,inicio,fin,nombre,lugar)
);
CREATE TABLE IF NOT EXISTS estilo(
  id INTEGER PRIMARY KEY CHECK(id=1),
  retrato TEXT NOT NULL,
  marco TEXT NOT NULL,
  joya TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS marcas(
  mes TEXT PRIMARY KEY,
  grupo TEXT NOT NULL,
  porcentaje INTEGER CHECK(porcentaje BETWEEN 0 AND 100)
);
CREATE TABLE IF NOT EXISTS consultas(
  id TEXT PRIMARY KEY,
  fecha TEXT NOT NULL,
  pregunta TEXT NOT NULL,
  respuesta TEXT NOT NULL
);
"""

RPG_SQL = """
CREATE TABLE IF NOT EXISTS habilidades_rpg(
  nombre TEXT PRIMARY KEY REFERENCES habilidades(nombre) ON DELETE CASCADE,
  pixel_icon TEXT NOT NULL DEFAULT 'estrella',
  xp_offset INTEGER NOT NULL DEFAULT 0,
  racha_base INTEGER NOT NULL DEFAULT 0,
  color TEXT NOT NULL DEFAULT '#4ADE80'
);

CREATE TABLE IF NOT EXISTS misiones_rpg(
  mision_id TEXT PRIMARY KEY REFERENCES misiones(id) ON DELETE CASCADE,
  animo_impacto TEXT NOT NULL DEFAULT 'Motivado',
  pixel_icon TEXT NOT NULL DEFAULT 'estrella',
  es_destino INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS acciones_rpg(
  accion_id TEXT PRIMARY KEY REFERENCES acciones(id) ON DELETE CASCADE,
  critico INTEGER NOT NULL DEFAULT 0,
  bono_xp INTEGER NOT NULL DEFAULT 0,
  bono_monedas INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS jugador_estado(
  id INTEGER PRIMARY KEY CHECK(id=1),
  xp_bonus INTEGER NOT NULL DEFAULT 0,
  monedas_bonus INTEGER NOT NULL DEFAULT 0,
  vida INTEGER NOT NULL DEFAULT 100,
  energia INTEGER NOT NULL DEFAULT 32,
  corazones_supervivencia INTEGER NOT NULL DEFAULT 3,
  ultimo_checkin TEXT NOT NULL DEFAULT '',
  racha_supervivencia INTEGER NOT NULL DEFAULT 4,
  escudo_hasta TEXT NOT NULL DEFAULT '',
  critico_hasta TEXT NOT NULL DEFAULT '',
  xp_boost_hasta TEXT NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS avatar_rpg(
  id INTEGER PRIMARY KEY CHECK(id=1),
  nombre TEXT NOT NULL,
  rango TEXT NOT NULL,
  tema TEXT NOT NULL,
  genero TEXT NOT NULL DEFAULT 'Mujer',
  piel TEXT NOT NULL,
  piel_color TEXT NOT NULL,
  pelo TEXT NOT NULL,
  pelo_color TEXT NOT NULL,
  vello_facial TEXT NOT NULL,
  vello_color TEXT NOT NULL,
  ropa TEXT NOT NULL,
  ropa_color TEXT NOT NULL,
  piercings TEXT NOT NULL,
  piercing_color TEXT NOT NULL,
  extras TEXT NOT NULL,
  extras_color TEXT NOT NULL,
  sombreros TEXT NOT NULL,
  sombrero_color TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS premios_rpg(
  premio_id TEXT PRIMARY KEY REFERENCES premios(id) ON DELETE CASCADE,
  tipo TEXT NOT NULL DEFAULT 'Recompensas',
  pixel_icon TEXT NOT NULL DEFAULT 'cofre',
  descripcion TEXT NOT NULL DEFAULT '',
  efecto_tipo TEXT NOT NULL DEFAULT 'recompensa',
  efecto_valor INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS inventario(
  id TEXT PRIMARY KEY,
  premio_id TEXT NOT NULL,
  nombre TEXT NOT NULL,
  tipo TEXT NOT NULL,
  pixel_icon TEXT NOT NULL,
  efecto_tipo TEXT NOT NULL,
  efecto_valor INTEGER NOT NULL DEFAULT 0,
  cantidad INTEGER NOT NULL DEFAULT 1,
  adquirido_fecha TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS destino_tareas(
  id TEXT PRIMARY KEY,
  titulo TEXT NOT NULL,
  habilidad TEXT NOT NULL,
  duracion INTEGER NOT NULL DEFAULT 10,
  pixel_icon TEXT NOT NULL DEFAULT 'estrella',
  xp INTEGER NOT NULL DEFAULT 15,
  monedas INTEGER NOT NULL DEFAULT 20
);

CREATE TABLE IF NOT EXISTS tarea_sesion(
  mision_id TEXT NOT NULL REFERENCES misiones(id) ON DELETE CASCADE,
  fecha TEXT NOT NULL,
  duracion_seg INTEGER NOT NULL,
  restante_seg INTEGER NOT NULL,
  estado TEXT NOT NULL DEFAULT 'pausado',
  inicio_ts INTEGER NOT NULL DEFAULT 0,
  checkpoints_json TEXT NOT NULL DEFAULT '[]',
  finalizada INTEGER NOT NULL DEFAULT 0,
  PRIMARY KEY(mision_id, fecha)
);

CREATE TABLE IF NOT EXISTS tarea_bitacora(
  mision_id TEXT NOT NULL REFERENCES misiones(id) ON DELETE CASCADE,
  fecha TEXT NOT NULL,
  experiencia TEXT NOT NULL DEFAULT '',
  mejorar TEXT NOT NULL DEFAULT '',
  recursos_tags TEXT NOT NULL DEFAULT '[]',
  recursos_texto TEXT NOT NULL DEFAULT '',
  updated_at TEXT NOT NULL DEFAULT '',
  PRIMARY KEY(mision_id, fecha)
);

CREATE TABLE IF NOT EXISTS tarea_wishlist(
  id TEXT PRIMARY KEY,
  mision_id TEXT NOT NULL REFERENCES misiones(id) ON DELETE CASCADE,
  titulo TEXT NOT NULL,
  prioridad TEXT NOT NULL DEFAULT 'Media',
  coste_monedas INTEGER NOT NULL DEFAULT 100,
  adquirido INTEGER NOT NULL DEFAULT 0,
  origen TEXT NOT NULL DEFAULT 'Sistema'
);

CREATE TABLE IF NOT EXISTS tarea_evidencia(
  mision_id TEXT NOT NULL REFERENCES misiones(id) ON DELETE CASCADE,
  fecha TEXT NOT NULL,
  texto_evidencia TEXT NOT NULL DEFAULT '',
  enlace TEXT NOT NULL DEFAULT '',
  imagen_b64 TEXT NOT NULL DEFAULT '',
  ai_estado TEXT NOT NULL DEFAULT '',
  ai_evaluacion TEXT NOT NULL DEFAULT '',
  ai_mejoras_json TEXT NOT NULL DEFAULT '[]',
  bono_otorgado INTEGER NOT NULL DEFAULT 0,
  PRIMARY KEY(mision_id, fecha)
);
"""

TABLAS_JUEGO = ("habilidades", "misiones", "acciones", "premios", "canjes", "perfil")
PLUS_TABLAS = (
    "metas",
    "aportes",
    "noches",
    "rutinas",
    "pruebas",
    "bitacora",
    "archivos",
    "bloques",
    "estilo",
    "marcas",
    "consultas",
    "lugares",
    "plan_dia",
)
RPG_TABLAS = (
    "habilidades_rpg",
    "misiones_rpg",
    "acciones_rpg",
    "jugador_estado",
    "avatar_rpg",
    "premios_rpg",
    "inventario",
    "destino_tareas",
    "tarea_sesion",
    "tarea_bitacora",
    "tarea_wishlist",
    "tarea_evidencia",
)


def conectar(db_path=None):
    db = sqlite3.connect(db_path or BASE_PATH)
    db.execute("PRAGMA foreign_keys=ON")
    db.row_factory = sqlite3.Row
    return db


def fecha_valida(valor):
    if not isinstance(valor, str) or not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", valor):
        raise ValueError("Elige una fecha válida.")
    date.fromisoformat(valor)
    return valor


def dinero_a_centimos(valor):
    m = re.fullmatch(r"([0-9]{1,7})(?:[.,]([0-9]{1,2}))?", str(valor).strip())
    if not m:
        raise ValueError("Ingresa un importe válido, por ejemplo 2,50.")
    return validar_centimos(int(m[1]) * 100 + int((m[2] or "").ljust(2, "0")))


def validar_centimos(n):
    if type(n) is not int or not 1 <= n <= 999999999:
        raise ValueError("El importe debe estar entre S/ 0.01 y S/ 9 999 999.99.")
    return n


def soles(n):
    signo = "−" if n < 0 else ""
    n = abs(n)
    return f"{signo}S/ {n // 100:,}.{n % 100:02}"


def texto_limpio(valor, maximo):
    if not isinstance(valor, str) or len(valor) > maximo:
        raise ValueError("El texto supera la longitud permitida.")
    return valor.strip()


def elegir(v, opciones):
    if v not in opciones:
        raise ValueError("Revisa las opciones seleccionadas.")
    return v


def numero(v, minimo, maximo):
    if not re.fullmatch(r"-?[0-9]{1,9}", str(v)) or not minimo <= int(v) <= maximo:
        raise ValueError(f"Ingresa un número entre {minimo} y {maximo}.")
    return int(v)


def nombre_corto(v):
    n = texto_limpio(v, 64)
    if not n:
        raise ValueError("Escribe un nombre.")
    return n


def hora_valida(v):
    if v and not re.fullmatch(r"(?:[01][0-9]|2[0-3]):[0-5][0-9]", v):
        raise ValueError("La hora debe tener el formato HH:MM.")
    return v


def hmin(s):
    if not hora_valida(s):
        raise ValueError("Falta una hora.")
    return int(s[:2]) * 60 + int(s[3:])


def mensual_valido(valor):
    fecha_valida(valor + "-01")
    return valor


def validar_mov(m):
    clave = str(UUID(m["id"]))
    categorias = {"Gasto": GASTOS, "Ingreso": INGRESOS}
    if m["tipo"] not in categorias or m["categoria"] not in categorias[m["tipo"]]:
        raise ValueError("Elige una categoría del tipo de operación.")
    return (
        clave,
        fecha_valida(m["fecha"]),
        m["tipo"],
        m["categoria"],
        validar_centimos(m["centimos"]),
        texto_limpio(m["nota"], 200),
    )


def validar_diario(m):
    if m["animo"] not in ANIMOS:
        raise ValueError("Elige cómo te sientes.")
    return fecha_valida(m["fecha"]), m["animo"], texto_limpio(m["texto"], 4000)


def corresponde(t, d):
    if d < t["inicio"] or (t["fin"] and d > t["fin"]):
        return False
    dia = date.fromisoformat(d).weekday()
    return {
        "Una vez": d == t["inicio"],
        "Diaria": True,
        "Semanal": dia == date.fromisoformat(t["inicio"]).weekday(),
        "Personalizada": str(dia) in t["dias"],
    }[t["frecuencia"]]


def seed_initial_data(db):
    """Puebla datos realistas en español si la base está recién creada."""
    hoy = date.today().isoformat()
    ayer = (date.today() - timedelta(days=1)).isoformat()

    # Evitar duplicar si el usuario ya tiene misiones o estado RPG configurado
    has_rpg_state = db.execute("SELECT 1 FROM jugador_estado WHERE id=1").fetchone()
    has_missions = db.execute("SELECT 1 FROM misiones LIMIT 1").fetchone()

    if not has_rpg_state:
        # Nivel 10 (177/500 XP -> 4677 XP), 1763 monedas, 100/100 HP, 32/100 Energía
        db.execute(
            """INSERT INTO jugador_estado
            (id, xp_bonus, monedas_bonus, vida, energia, corazones_supervivencia, ultimo_checkin, racha_supervivencia)
            VALUES (1, 4677, 1763, 100, 32, 3, ?, 12)""",
            (ayer,),
        )

    if not db.execute("SELECT 1 FROM avatar_rpg WHERE id=1").fetchone():
        legacy_p = db.execute("SELECT * FROM perfil WHERE id=1").fetchone()
        tema = AVATAR_BASE["tema"]
        nombre = AVATAR_BASE["nombre"]
        if legacy_p:
            nombre = legacy_p["nombre"]
            tema = TEMA_ALIAS.get(legacy_p["tema"], legacy_p["tema"])
            if tema not in TEMAS:
                tema = "Bosque Oscuro"
        db.execute(
            """INSERT INTO avatar_rpg VALUES (1,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            (
                nombre,
                AVATAR_BASE["rango"],
                tema,
                AVATAR_BASE["genero"],
                AVATAR_BASE["piel"],
                AVATAR_BASE["piel_color"],
                AVATAR_BASE["pelo"],
                AVATAR_BASE["pelo_color"],
                AVATAR_BASE["vello_facial"],
                AVATAR_BASE["vello_color"],
                AVATAR_BASE["ropa"],
                AVATAR_BASE["ropa_color"],
                AVATAR_BASE["piercings"],
                AVATAR_BASE["piercing_color"],
                AVATAR_BASE["extras"],
                AVATAR_BASE["extras_color"],
                AVATAR_BASE["sombreros"],
                AVATAR_BASE["sombrero_color"],
            ),
        )

    # Habilidades iniciales
    skills_seed = [
        ("Disciplina", "🎯", "espada", 565, 25, "#4ADE80"),     # Nivel 6, 🔥 25 días
        ("Conocimiento", "📚", "libro", 440, 18, "#38BDF8"),    # Nivel 5, 🔥 18 días
        ("Creatividad", "🎨", "paleta", 370, 12, "#A78BFA"),    # Nivel 4, 🔥 12 días
        ("Fe", "⭐", "estrella", 315, 9, "#FBBF24"),            # Nivel 4, 🔥 9 días
        ("Confianza", "🛡️", "escudo", 245, 7, "#FB7185"),      # Nivel 3, 🔥 7 días
    ]
    for nombre, icono, picon, xp_off, racha_base, color in skills_seed:
        db.execute("INSERT OR IGNORE INTO habilidades VALUES (?,?)", (nombre, icono))
        db.execute(
            "INSERT OR IGNORE INTO habilidades_rpg VALUES (?,?,?,?,?)",
            (nombre, picon, xp_off, racha_base, color),
        )

    # Asegurar que habilidades existentes sin habilidades_rpg tengan fila
    for row in db.execute("SELECT nombre FROM habilidades").fetchall():
        db.execute(
            "INSERT OR IGNORE INTO habilidades_rpg (nombre, pixel_icon, xp_offset, racha_base, color) VALUES (?,?,?,?,?)",
            (row["nombre"], "estrella", 0, 0, "#4ADE80"),
        )

    if not has_missions:
        misiones_seed = [
            ("11111111-1111-4111-8111-111111111101", "Gimnasio — Fuerza y Core", "Salud", "Disciplina", hoy, "", "Diaria", "", "09:35", "12:00", 75, "Alta", 25, 18, -15, 10, 0, "+Energía vital", "pesa"),
            ("11111111-1111-4111-8111-111111111102", "Hidratación y Estiramiento matutino", "Salud", "Disciplina", hoy, "", "Diaria", "", "07:15", "", 20, "Fácil", 10, 12, 8, 5, 0, "+Ánimo fresco", "corazon"),
            ("11111111-1111-4111-8111-111111111103", "Quiero aprender matemática (ECUACIONES E INECUACIONES)", "Académico", "Conocimiento", hoy, "", "Diaria", "", "11:30", "", 60, "Media", 25, 18, -10, 0, 0, "+Enfoque mental", "libro"),
            ("11111111-1111-4111-8111-111111111104", "Repasar apuntes y flashcards", "Académico", "Conocimiento", hoy, "", "Diaria", "", "15:00", "", 30, "Fácil", 12, 10, -5, 0, 0, "+Claridad", "cerebro"),
            ("11111111-1111-4111-8111-111111111105", "Meditación consciente 10 min", "Bienestar", "Fe", hoy, "", "Diaria", "", "06:45", "", 10, "Fácil", 10, 12, 12, 5, 0, "+Calma interior", "estrella"),
            ("11111111-1111-4111-8111-111111111106", "Sesión de bocetos / Lluvia de ideas", "Personal", "Creatividad", hoy, "", "Semanal", "", "17:30", "", 40, "Media", 18, 14, -5, 0, 0, "+Inspiración", "paleta"),
            ("11111111-1111-4111-8111-111111111107", "Avanzar proyecto principal", "Trabajo", "Confianza", hoy, "", "Diaria", "", "19:00", "", 60, "Alta", 25, 22, -12, 0, 0, "+Orgullo", "espada"),
            ("11111111-1111-4111-8111-111111111108", "Desconexión sin pantallas antes de dormir", "Bienestar", "Disciplina", hoy, "", "Diaria", "", "22:15", "", 30, "Fácil", 15, 10, 15, 5, 0, "+Descanso", "reloj"),
        ]
        for mid, nom, area, hab, ini, fin, freq, dias, hora, plazo, mins, dif, xp, mon, ene, vid, var, animo, picon in misiones_seed:
            db.execute(
                "INSERT OR IGNORE INTO misiones VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                (mid, nom, area, hab, ini, fin, freq, dias, hora, plazo, mins, dif, xp, mon, ene, vid, var),
            )
            db.execute(
                "INSERT OR IGNORE INTO misiones_rpg VALUES (?,?,?,0)",
                (mid, animo, picon),
            )
        wishlist_seed = [
            ("w1", "11111111-1111-4111-8111-111111111103", "Libro de Álgebra de Baldor", "Alta", 120, 0, "Sistema"),
            ("w2", "11111111-1111-4111-8111-111111111103", "Tableta gráfica para ejercicios", "Media", 450, 0, "Sistema"),
            ("w3", "11111111-1111-4111-8111-111111111103", "Auriculares con cancelación de ruido", "Alta", 320, 0, "Sistema"),
            ("w4", "11111111-1111-4111-8111-111111111101", "Bandas de resistencia elásticas", "Media", 95, 0, "Sistema"),
        ]
        db.executemany("INSERT OR IGNORE INTO tarea_wishlist VALUES (?,?,?,?,?,?,?)", wishlist_seed)

    if not db.execute("SELECT 1 FROM premios LIMIT 1").fetchone():
        premios_seed = [
            ("22222222-2222-4222-8222-222222222201", "Netflix (1 episodio)", 50, "Recompensas", "estrella", "Disfruta un episodio de tu serie favorita sin culpa.", "recompensa", 0),
            ("22222222-2222-4222-8222-222222222202", "Fiesta / Salida con amigos", 98, "Recompensas", "musica", "Noche libre de celebración con tu grupo.", "recompensa", 0),
            ("22222222-2222-4222-8222-222222222203", "Capricho especial", 1500, "Recompensas", "corona", "Un regalo grande que llevas tiempo queriendo.", "recompensa", 0),
            ("22222222-2222-4222-8222-222222222204", "Amuleto Crítico x1.5 (24h)", 120, "Recompensas del poder", "fuego", "Duplica la probabilidad de golpes ¡CRÍTICO! x1.5 durante 24 horas.", "critico_boost", 1),
            ("22222222-2222-4222-8222-222222222205", "Escudo de Racha (1 día)", 150, "Recompensas del poder", "escudo", "Protege tus rachas de habilidad y corazones de supervivencia por 24 horas.", "escudo", 1),
            ("22222222-2222-4222-8222-222222222206", "Aura de Sabiduría (+25% XP)", 200, "Recompensas del poder", "libro", "Aumenta en +25% toda la experiencia ganada hoy.", "xp_boost", 1),
            ("22222222-2222-4222-8222-222222222207", "Poción de Vida (+30 HP)", 40, "Consumibles", "corazon", "Restaura +30 puntos de Salud al instante.", "heal_hp", 30),
            ("22222222-2222-4222-8222-222222222208", "Elixir de Energía (+40 ⚡)", 35, "Consumibles", "rayo", "Recarga +40 puntos de Energía para tus misiones.", "heal_energia", 40),
            ("22222222-2222-4222-8222-222222222209", "Cofre Misterioso 16-bit", 80, "Consumibles", "cofre", "Ábrelo en tu inventario para recibir monedas o XP sorpresa.", "cofre", 1),
        ]
        for pid, nom, coste, tipo, picon, desc, ef_tipo, ef_val in premios_seed:
            db.execute("INSERT OR IGNORE INTO premios VALUES (?,?,?)", (pid, nom, coste))
            db.execute(
                "INSERT OR IGNORE INTO premios_rpg VALUES (?,?,?,?,?,?)",
                (pid, tipo, picon, desc, ef_tipo, ef_val),
            )

    if not db.execute("SELECT 1 FROM inventario LIMIT 1").fetchone():
        db.execute(
            "INSERT OR IGNORE INTO inventario VALUES (?,?,?,?,?,?,?,?,?)",
            (
                str(uuid4()),
                "22222222-2222-4222-8222-222222222207",
                "Poción de Vida (+30 HP)",
                "Consumibles",
                "corazon",
                "heal_hp",
                30,
                2,
                hoy,
            ),
        )
        db.execute(
            "INSERT OR IGNORE INTO inventario VALUES (?,?,?,?,?,?,?,?,?)",
            (
                str(uuid4()),
                "22222222-2222-4222-8222-222222222205",
                "Escudo de Racha (1 día)",
                "Recompensas del poder",
                "escudo",
                "escudo",
                1,
                1,
                hoy,
            ),
        )

    if not db.execute("SELECT 1 FROM destino_tareas LIMIT 1").fetchone():
        destino_seed = [
            ("d1", "Medita por 10m", "Fe", 10, "estrella", 15, 25),
            ("d2", "Lee no ficción", "Conocimiento", 20, "libro", 20, 25),
            ("d3", "Lluvia de ideas", "Creatividad", 15, "paleta", 18, 22),
            ("d4", "Entrena el core", "Disciplina", 15, "pesa", 22, 30),
            ("d5", "Estira y relájate", "Disciplina", 10, "corazon", 14, 20),
            ("d6", "Ordena tu escritorio", "Disciplina", 10, "escudo", 15, 20),
            ("d7", "Repasa flashcards 15m", "Conocimiento", 15, "cerebro", 18, 24),
            ("d8", "Hidrátate 500ml", "Confianza", 5, "pocion", 10, 18),
            ("d9", "Escribe 3 victorias de hoy", "Confianza", 10, "corona", 16, 22),
        ]
        db.executemany("INSERT OR IGNORE INTO destino_tareas VALUES (?,?,?,?,?,?,?)", destino_seed)

    # Financiero / Diario / Rutinas base de ejemplo si todo está vacío
    if not db.execute("SELECT 1 FROM movimientos LIMIT 1").fetchone():
        db.execute(
            "INSERT OR IGNORE INTO movimientos VALUES (?,?,?,?,?,?)",
            (str(uuid4()), hoy, "Ingreso", "Beca", 45000, "Depósito mensual de estudios"),
        )
        db.execute(
            "INSERT OR IGNORE INTO movimientos VALUES (?,?,?,?,?,?)",
            (str(uuid4()), hoy, "Gasto", "Comida", 1250, "Almuerzo saludable"),
        )
        db.execute("INSERT OR IGNORE INTO limites VALUES (?,?)", (hoy, 3500))


def iniciar(db_path=None):
    with closing(conectar(db_path)) as db:
        db.executescript(CORE_SQL)
        db.executescript(JUEGO_SQL)
        db.executescript(PLUS_SQL)
        db.executescript(RPG_SQL)
        cols = {r[1] for r in db.execute("PRAGMA table_info(avatar_rpg)").fetchall()}
        if "genero" not in cols:
            db.execute("ALTER TABLE avatar_rpg ADD COLUMN genero TEXT NOT NULL DEFAULT 'Mujer'")
        with db:
            seed_initial_data(db)


def fila_juego(tabla, m):
    uid = lambda k: str(UUID(m[k]))
    if tabla == "habilidades":
        return (nombre_corto(m["nombre"]), elegir(m["icono"], ICONOS_LEGACY + ("⚔️", "⭐", "🛡️", "🔥", "👑")))
    if tabla == "misiones":
        fi, ff = fecha_valida(m["inicio"]), m["fin"]
        if ff and fecha_valida(ff) < fi:
            raise ValueError("La fecha final debe ser igual o posterior al inicio.")
        freq = elegir(m["frecuencia"], FRECUENCIAS)
        dias = m["dias"]
        if not re.fullmatch(r"[0-6]{0,7}", dias) or (freq == "Personalizada" and not dias):
            raise ValueError("Selecciona los días de la semana para esta misión.")
        return (
            uid("id"),
            nombre_corto(m["nombre"]),
            elegir(m["area"], AREAS + ("Estudios",)),
            nombre_corto(m["habilidad"]),
            fi,
            ff,
            freq,
            dias,
            hora_valida(m["hora"]),
            hora_valida(m["plazo"]),
            numero(m["minutos"], 1, 1440),
            elegir(m["dificultad"], DIFICULTADES),
            numero(m["xp"], 1, 200),
            numero(m["monedas"], 0, 200),
            numero(m["energia"], -100, 100),
            numero(m["vida"], -100, 100),
            numero(m["varias"], 0, 1),
        )
    if tabla == "acciones":
        return (uid("id"), uid("mision"), fecha_valida(m["fecha"]), elegir(m["estado"], ("Hecha", "Omitida")))
    if tabla == "premios":
        return (uid("id"), nombre_corto(m["nombre"]), numero(m["coste"], 1, 99999))
    if tabla == "canjes":
        return (uid("id"), uid("premio"), fecha_valida(m["fecha"]))
    return (
        numero(m["id"], 1, 1),
        nombre_corto(m["nombre"]),
        str(m["tema"]),
        str(m["piel"]),
        str(m["pelo"]),
        str(m["sombrero"]),
        str(m["gafas"]),
        str(m["ropa"]),
    )


def insertar_juego(db, tabla, m, modo="IGNORE"):
    valores = fila_juego(tabla, m)
    return db.execute(
        f"INSERT OR {modo} INTO {tabla} VALUES ({','.join('?' for _ in valores)})",
        valores,
    ).rowcount


def validar_extra(tabla, item):
    for k in ("fecha", "fin", "inicio"):
        if k in item and item[k] and tabla != "bloques":
            fecha_valida(item[k])
    if tabla == "marcas":
        mensual_valido(item["mes"])
    if tabla == "bloques":
        if hmin(item["fin"]) <= hmin(item["inicio"]):
            raise ValueError("Intervalo inválido.")
    if tabla == "rutinas" and date.fromisoformat(item["inicio"]).year < 2000:
        raise ValueError("Fecha de rutina inválida.")
    if tabla == "archivos" or (tabla == "pruebas" and item["foto"]):
        b = base64.b64decode(item.get("datos", item.get("foto")), validate=True)
        if len(b) > 8 * 1024**2 or (tabla == "pruebas" and not b.startswith(b"\xff\xd8\xff")):
            raise ValueError("Adjunto inválido.")


def respaldo(db):
    db.execute("BEGIN")
    return {
        "formato": "mi-ritmo-5",
        **{
            k: [dict(r) for r in db.execute("SELECT * FROM " + k)]
            for k in ("movimientos", "diario", "limites")
            + TABLAS_JUEGO
            + PLUS_TABLAS
            + ("metas_diarias",)
            + RPG_TABLAS
        },
    }


def restaurar(db, copia):
    if not isinstance(copia, dict) or copia.get("formato") not in (
        "mi-ritmo-1",
        "mi-ritmo-2",
        "mi-ritmo-3",
        "mi-ritmo-4",
        "mi-ritmo-5",
    ):
        raise ValueError("Selecciona una copia JSON de Mi Ritmo.")
    tablas = (
        ("movimientos", validar_mov, 6),
        ("diario", validar_diario, 3),
        ("limites", lambda r: (fecha_valida(r["fecha"]), validar_centimos(r["centimos"])), 2),
    )
    insertados = omitidos = 0
    for tabla, validar, n in tablas:
        filas = copia[tabla]
        if not isinstance(filas, list):
            raise ValueError("La copia está incompleta.")
        for fila in filas:
            valores = validar(fila)
            cambio = db.execute(
                f"INSERT INTO {tabla} VALUES ({','.join(['?'] * n)}) ON CONFLICT DO NOTHING",
                valores,
            )
            insertados += cambio.rowcount
            omitidos += 1 - cambio.rowcount
    if copia["formato"] in ("mi-ritmo-2", "mi-ritmo-3", "mi-ritmo-4", "mi-ritmo-5"):
        for tabla in TABLAS_JUEGO:
            if not isinstance(copia.get(tabla), list):
                raise ValueError("La copia del juego está incompleta.")
            for fila in copia[tabla]:
                if tabla == "acciones":
                    tarea = db.execute("SELECT * FROM misiones WHERE id=?", (fila["mision"],)).fetchone()
                    if not tarea or not corresponde(tarea, fecha_valida(fila["fecha"])):
                        raise ValueError("La acción de la copia no corresponde a una misión programada.")
                n = insertar_juego(db, tabla, fila)
                insertados += n
                omitidos += 1 - n
    if copia["formato"] in ("mi-ritmo-3", "mi-ritmo-4", "mi-ritmo-5"):
        extra_tables = PLUS_TABLAS + (("metas_diarias",) if copia["formato"] in ("mi-ritmo-4", "mi-ritmo-5") else ())
        if copia["formato"] == "mi-ritmo-5":
            extra_tables = extra_tables + RPG_TABLAS
        for k in extra_tables:
            cols = [r[1] for r in db.execute("PRAGMA table_info(" + k + ")")]
            if not isinstance(copia.get(k), list):
                raise ValueError("Copia incompleta.")
            for item in copia[k]:
                if not isinstance(item, dict) or set(item) != set(cols):
                    raise ValueError("Registro de copia inválido.")
                if k in PLUS_TABLAS or k == "metas_diarias":
                    validar_extra(k, item)
                n = db.execute(
                    "INSERT INTO " + k + " VALUES (" + ",".join("?" for _ in cols) + ") ON CONFLICT DO NOTHING",
                    [item[c] for c in cols],
                ).rowcount
                insertados += n
                omitidos += 1 - n
    return f"Copia restaurada. Nuevos registros: {insertados}. Ya existentes: {omitidos}."

# === pixel_art.py ===
"""Generadores SVG Pixel Art de 16-bit para íconos RPG, medallas y editor de avatar."""

from html import escape
import json
import struct
import zlib

# Sprites 16x16 codificados por filas; '.' es transparente.
SPRITES_16 = {
    "moneda": (
        {
            "Y": "#FACC15",
            "G": "#CA8A04",
            "L": "#FEF08A",
            "B": "#854D0E",
        },
        [
            ".....BBBBBB.....",
            "...BBYYYYYYBB...",
            "..BYYLLLLLLYYB..",
            ".BYLLYYYYYYGGYB.",
            ".BYLYYGGGGYYGYB.",
            "BYLYYGYLLYGGYGYB",
            "BYLYYGYLLYGGYGYB",
            "BYLYYGYLLYGGYGYB",
            "BYLYYGYLLYGGYGYB",
            "BYLYYGYLLYGGYGYB",
            ".BYLYYGGGGYYGYB.",
            ".BYYLYYYYYYGGYB.",
            "..BYYGGGGGGYYB..",
            "...BBGGGGGGGB...",
            ".....BBBBBB.....",
            "................",
        ],
    ),
    "corazon": (
        {
            "R": "#EF4444",
            "D": "#991B1B",
            "L": "#FCA5A5",
            "O": "#450A0A",
        },
        [
            "................",
            "..OOOO....OOOO..",
            ".ORLLRO..ORRRRO.",
            "ORLLRRROORRRRRRO",
            "ORLRRRRRRRRRRRRO",
            "ORRRRRRRRRRRRRRO",
            "ORRRRRRRRRRRRDO.",
            ".ORRRRRRRRRRDDO.",
            "..ORRRRRRRRDDO..",
            "...ORRRRRRDDO...",
            "....ORRRRDDO....",
            ".....ORRDDO.....",
            "......ORDO......",
            ".......OO.......",
            "................",
            "................",
        ],
    ),
    "rayo": (
        {
            "Y": "#FACC15",
            "L": "#FEF9C3",
            "O": "#D97706",
            "B": "#78350F",
        },
        [
            ".......BBBB.....",
            "......BLLYB.....",
            ".....BLLYB......",
            "....BLLYYB......",
            "...BLLYOYB......",
            "..BLLYOOYBBBB...",
            ".BLLYOOOOOOYYB..",
            ".BBBBBBYYOOYYB..",
            "......BYYOOYB...",
            ".....BYYOOYB....",
            "....BYYOOYB.....",
            "...BYYOOYB......",
            "..BYYOYYB.......",
            "..BYYBYB........",
            "..BBBB..........",
            "................",
        ],
    ),
    "fuego": (
        {
            "R": "#EA580C",
            "O": "#F97316",
            "Y": "#FACC15",
            "L": "#FEF08A",
            "B": "#7C2D12",
        },
        [
            "........BB......",
            ".......BRB......",
            "......BRORB.....",
            ".....BROORB.....",
            "....BROYYORB....",
            "...BROYYYYORB...",
            "..BROYYLLYYORB..",
            "..ROYYLLLLYYOR..",
            ".BROYLLLLLLYORB.",
            ".BROYYLLLLYYORB.",
            ".BROOYYYYYYOORB.",
            "..BROOOOOOOORB..",
            "..BBRROOOORRRB..",
            "...BBBRRRRBBB...",
            ".....BBBBBB.....",
            "................",
        ],
    ),
    "espada": (
        {
            "S": "#E2E8F0",
            "M": "#94A3B8",
            "D": "#475569",
            "G": "#FBBF24",
            "W": "#78350F",
            "B": "#1E293B",
        },
        [
            "............BBBB",
            "...........BSSMB",
            "..........BSSMDB",
            ".........BSSMDB.",
            "........BSSMDB..",
            ".......BSSMDB...",
            "......BSSMDB....",
            "..BB.BSSMDB.....",
            "..BGBSSMDB......",
            "...BGGMDB.......",
            "..BWGGGB........",
            ".BWWBGGGB.......",
            "BWWB..BB........",
            "BGB.............",
            "BB..............",
            "................",
        ],
    ),
    "libro": (
        {
            "C": "#38BDF8",
            "D": "#0284C7",
            "P": "#F8FAFC",
            "S": "#CBD5E1",
            "R": "#EF4444",
            "B": "#1E293B",
        },
        [
            "................",
            "..BBBBBBBBBBBB..",
            ".BCCCCCCCCCCCCB.",
            ".BCDDDDDDDDDDCB.",
            ".BCCCCCCCCCCCCB.",
            ".BCDDDDDDDDDDCB.",
            ".BCBBBBBBBBBBCB.",
            ".BCPPPPPPPPPPCB.",
            ".BCSPSPSPSPSPCB.",
            ".BCPPPPPPPPPPCB.",
            ".BCDDDDDDDDDDCB.",
            ".BCCCCCCCRCCCCB.",
            "..BBBBBBBRRBBB..",
            ".........R......",
            "................",
            "................",
        ],
    ),
    "estrella": (
        {
            "Y": "#FACC15",
            "L": "#FEF08A",
            "O": "#EAB308",
            "B": "#854D0E",
        },
        [
            ".......BB.......",
            "......BYYB......",
            ".....BYLLYB.....",
            ".....BYLLYB.....",
            ".BBBBYLLLYOBBBB.",
            "BYYYYLLLLLYOOOOB",
            ".BYYLLLLLLYYOOB.",
            "..BYYLLLLYYOOB..",
            "...BYYYYYYOOB...",
            "...BYYOOBYOOB...",
            "..BYYOOB..BOOB..",
            "..BYOOB....BOOB.",
            ".BYOOB......BOOB",
            ".BBBB........BBB",
            "................",
            "................",
        ],
    ),
    "paleta": (
        {
            "W": "#D97706",
            "L": "#FDE68A",
            "B": "#78350F",
            "R": "#EF4444",
            "G": "#4ADE80",
            "C": "#38BDF8",
            "V": "#A78BFA",
        },
        [
            "....BBBBBBBB....",
            "..BBLLLLLLLLBB..",
            ".BLLRRLLGGLLLLB.",
            ".BLLRRLLGGLLCCB.",
            "BLLLLLLLLLLLCCB.",
            "BLLVVLLLLLLLLBB.",
            "BLLVVLLLLBBBB...",
            "BLLLLLLLLB......",
            ".BLLWWLLB.......",
            ".BLLWWLLBB......",
            "..BLLLLLLBB.....",
            "...BBBBBBBB.....",
            "................",
            "................",
            "................",
            "................",
        ],
    ),
    "escudo": (
        {
            "E": "#4ADE80",
            "D": "#15803D",
            "G": "#FBBF24",
            "L": "#BBF7D0",
            "B": "#14532D",
        },
        [
            "..BBBBBBBBBBBB..",
            ".BGGGGGGGGGGGGB.",
            ".BGELLLLLLLLEGB.",
            ".BGELLEEEEEDEGB.",
            ".BGELEEEEEEDEGB.",
            ".BGELEGGGGEDEGB.",
            ".BGELEGGGGEDEGB.",
            ".BGEEEEEEEEDEGB.",
            "..BGEEEEEEEDGB..",
            "..BGEEDDDDDEGB..",
            "...BGEDDDDEGB...",
            "....BGEDDEGB....",
            ".....BGGGGGB....",
            "......BGGGB.....",
            ".......BBB......",
            "................",
        ],
    ),
    "pesa": (
        {
            "S": "#CBD5E1",
            "D": "#475569",
            "L": "#F8FAFC",
            "B": "#0F172A",
        },
        [
            "................",
            "................",
            "..BB........BB..",
            ".BSDB......BSDB.",
            "BLSSDB....BLSSDB",
            "BLSSDBBBBBBLSSDB",
            "BLSSDDDDDDDDSSDB",
            "BLSSDBBBBBBLSSDB",
            "BLSSDB....BLSSDB",
            ".BSDB......BSDB.",
            "..BB........BB..",
            "................",
            "................",
            "................",
            "................",
            "................",
        ],
    ),
    "corona": (
        {
            "G": "#FACC15",
            "D": "#CA8A04",
            "L": "#FEF08A",
            "R": "#EF4444",
            "C": "#38BDF8",
            "B": "#713F12",
        },
        [
            "................",
            ".......BB.......",
            "..BB..BGGB..BB..",
            ".BGGB.BGGB.BGGB.",
            ".BGLB.BGLB.BGLB.",
            ".BGLGBGLLGBGGLB.",
            ".BGLLGRLLRCGGLB.",
            ".BGGGGGGGGGGGGB.",
            ".BGDDDDDDDDDDGB.",
            ".BGGGGGGGGGGGGB.",
            ".BDDDDDDDDDDDDB.",
            "..BBBBBBBBBBBB..",
            "................",
            "................",
            "................",
            "................",
        ],
    ),
    "pocion": (
        {
            "W": "#B45309",
            "G": "#E2E8F0",
            "B": "#1E293B",
            "P": "#EC4899",
            "L": "#FBCFE8",
            "D": "#BE185D",
        },
        [
            "......BBBB......",
            "......BWWB......",
            "......BWWB......",
            ".....BGGGGB.....",
            "......BGGB......",
            ".....BGGGGB.....",
            "...BBGGGGGGGB...",
            "..BGGPPPPPPGGb..".replace("b", "B"),
            ".BGPPLLLLLPPDDB.",
            ".BGPPPLLLLPPPDB.",
            ".BGPPPPPPPPPDDB.",
            ".BGPPPPPPPPPDDD.",
            "..BGGDDDDDDGGB..",
            "...BBBBBBBBBB...",
            "................",
            "................",
        ],
    ),
    "cofre": (
        {
            "W": "#B45309",
            "D": "#78350F",
            "L": "#D97706",
            "G": "#FACC15",
            "B": "#451A03",
        },
        [
            "................",
            "..BBBBBBBBBBBB..",
            ".BGGGGGGGGGGGGB.",
            ".BGLLLLLLLLLLGB.",
            ".BGWWWWWWWWWWGB.",
            ".BGGGGGGGGGGGGB.",
            ".BBBBBGGBBBBBBB.",
            ".BDWWWGGBWWWWD B".replace(" ", ""),
            ".BDWWWGGWWWWWD B".replace(" ", ""),
            ".BDWWWWWWWWWWDB.",
            ".BDDDDDDDDDDDDB.",
            ".BGGGGGGGGGGGGB.",
            "..BBBBBBBBBBBB..",
            "................",
            "................",
            "................",
        ],
    ),
    "dado": (
        {
            "W": "#F8FAFC",
            "S": "#CBD5E1",
            "D": "#1E293B",
            "B": "#0F172A",
        },
        [
            "................",
            "..BBBBBBBBBBBB..",
            ".BWWWWWWWWWWWWB.",
            ".BWWDDWWWWDDWWB.",
            ".BWWDDWWWWDDWWB.",
            ".BWWWWWWWWWWWWB.",
            ".BWWWWWWDDWWWWB.",
            ".BWWWWWWDDWWWWB.",
            ".BWWWWWWWWWWWWB.",
            ".BWWDDWWWWDDWWB.",
            ".BWWDDWWWWDDWWB.",
            ".BSSSSSSSSSSSSB.",
            "..BBBBBBBBBBBB..",
            "................",
            "................",
            "................",
        ],
    ),
    "musica": (
        {
            "N": "#A78BFA",
            "L": "#DDD6FE",
            "B": "#4C1D95",
        },
        [
            "........BBBBBBB.",
            ".......BLLLLLLNB",
            ".......BNNNNNNNB",
            ".......BNNBBBBNB",
            ".......BNNB..BNB",
            ".......BNNB..BNB",
            ".......BNNB..BNB",
            "....BBBBNNB..BNB",
            "...BLLNNNNB.BBNB",
            "...BNNNNNNB.BNNB",
            "...BNNNNNNB.BNNB",
            "....BBBBBB...BBB",
            "................",
            "................",
            "................",
            "................",
        ],
    ),
    "planta": (
        {
            "G": "#4ADE80",
            "D": "#16A34A",
            "L": "#BBF7D0",
            "W": "#92400E",
            "B": "#14532D",
        },
        [
            "................",
            "...BBBB..BBBB...",
            "..BLLGGBBGGDDB..",
            "..BGGGGGGGGGDB..",
            "...BBGGDDGGDB...",
            ".....BBDDDBB....",
            ".......BD.......",
            ".......BD.......",
            ".....BBWWBB.....",
            "....BWWWWWWB....",
            "....BWWWWWWB....",
            ".....BBBBBB.....",
            "................",
            "................",
            "................",
            "................",
        ],
    ),
    "cerebro": (
        {
            "P": "#F472B6",
            "L": "#FBCFE8",
            "D": "#DB2777",
            "B": "#831843",
        },
        [
            "................",
            "....BBBBBBBB....",
            "..BBLLPPPPPPBB..",
            ".BLLPPPPDDPPPPB.",
            ".BLPPDDPPPPDDPB.",
            "BPPPPPDDPPDDPPPB",
            "BPPDDPPPPPPPPPPB",
            "BPPPPPPDDPPDDPPB",
            ".BPPDDPPPPPPPPB.",
            ".BPPPPDDDDDDPPB.",
            "..BBDDDDDDDDDB..",
            "....BBBBBBBB....",
            "................",
            "................",
            "................",
            "................",
        ],
    ),
    "reloj": (
        {
            "G": "#FBBF24",
            "S": "#E0F2FE",
            "Y": "#FDE047",
            "B": "#1E293B",
        },
        [
            "..BBBBBBBBBBBB..",
            "..BGGGGGGGGGGB..",
            "...BSSSSSSSSB...",
            "...BSYYYYYYSB...",
            "....BSYYYYSB....",
            ".....BSYYSB.....",
            "......BSSB......",
            "......BYYB......",
            ".....BSYYSB.....",
            "....BSYYYYSB....",
            "...BSYYYYYYSB...",
            "..BGGGGGGGGGGB..",
            "..BBBBBBBBBBBB..",
            "................",
            "................",
            "................",
        ],
    ),
    "medalla": (
        {
            "R": "#EF4444",
            "C": "#38BDF8",
            "G": "#FACC15",
            "L": "#FEF08A",
            "D": "#CA8A04",
            "B": "#1E293B",
        },
        [
            "...BBBB..BBBB...",
            "...BRRBBBBCCB...",
            "....BRRBBCBB....",
            ".....BRBCBB.....",
            ".....BGGGGB.....",
            "....BGLLLLGB....",
            "...BGLGGGGDGB...",
            "...BGLGGGGDGB...",
            "...BGGDDDDGGB...",
            "....BGGGGGGb....".replace("b", "B"),
            ".....BBBBBB.....",
            "................",
            "................",
            "................",
            "................",
            "................",
        ],
    ),
}


def pixel_svg(name, size=28, cls="", color_override=None):
    """Renderiza un sprite pixel art 16x16 como SVG nítido."""
    palette, grid = SPRITES_16.get(name, SPRITES_16["estrella"])
    rects = []
    for y, row in enumerate(grid):
        x = 0
        while x < len(row):
            ch = row[x]
            if ch == ".":
                x += 1
                continue
            run = 1
            while x + run < len(row) and row[x + run] == ch:
                run += 1
            col = color_override if (color_override and ch in ("G", "E", "Y")) else palette.get(ch, "#FFFFFF")
            rects.append(f'<rect x="{x}" y="{y}" width="{run}" height="1" fill="{col}"/>')
            x += run
    c_attr = f' class="px-icon {escape(cls)}"' if cls else ' class="px-icon"'
    return (
        f'<svg{c_attr} width="{size}" height="{size}" viewBox="0 0 16 16" '
        f'shape-rendering="crispEdges" aria-hidden="true">{"".join(rects)}</svg>'
    )


def avatar_svg(cfg, size=128, cls="avatar-svg"):
    """Renderiza un personaje Pixel Art 24x24 modular (Mujer, Hombre, Neutro) por capas."""
    genero = cfg.get("genero", "Mujer")
    skin = cfg.get("piel_color", "#E8B48A")
    hair = cfg.get("pelo_color", "#5A352A")
    facial_c = cfg.get("vello_color", "#F472B6")
    cloth_c = cfg.get("ropa_color", "#4ADE80")
    pierce_c = cfg.get("piercing_color", "#FBBF24")
    extra_c = cfg.get("extras_color", "#38BDF8")
    hat_c = cfg.get("sombrero_color", "#22C55E")

    px = {}

    def fill_rect(x0, y0, w, h, col):
        for yy in range(y0, y0 + h):
            for xx in range(x0, x0 + w):
                if 0 <= xx < 24 and 0 <= yy < 24:
                    px[(xx, yy)] = col

    # Cabeza y cuello (rostro ligeramente más estilizado para Mujer)
    fill_rect(7, 5, 10, 10, skin)
    if genero == "Mujer":
        px.pop((7, 14), None)
        px.pop((16, 14), None)
    fill_rect(6, 7, 1, 5, skin)
    fill_rect(17, 7, 1, 5, skin)
    fill_rect(10, 15, 4, 2, skin)

    # Ojos (pestañas en Mujer / Neutro)
    fill_rect(8, 9, 2, 2, "#111827")
    fill_rect(14, 9, 2, 2, "#111827")
    px[(8, 9)] = "#FFFFFF"
    px[(14, 9)] = "#FFFFFF"
    if genero in ("Mujer", "Neutro"):
        px[(7, 9)] = "#111827"
        px[(16, 9)] = "#111827"
    fill_rect(11, 13, 2, 1, "#D97777" if genero == "Mujer" else "#9A4E4E")

    # Cabello (9 estilos para mujer, hombre y neutro)
    pelo = cfg.get("pelo", "Coleta alta")
    if pelo != "Rapado":
        fill_rect(7, 4, 10, 2, hair)
        fill_rect(6, 5, 2, 3, hair)
        fill_rect(16, 5, 2, 3, hair)
        if pelo == "Ondulado":
            fill_rect(6, 3, 12, 2, hair)
            fill_rect(5, 6, 2, 6, hair)
            fill_rect(17, 6, 2, 6, hair)
        elif pelo == "Despeinado":
            fill_rect(7, 3, 3, 2, hair)
            fill_rect(11, 2, 3, 3, hair)
            fill_rect(15, 3, 2, 2, hair)
        elif pelo == "Largo" or pelo == "Melena larga":
            fill_rect(5, 5, 2, 12, hair)
            fill_rect(17, 5, 2, 12, hair)
            fill_rect(7, 3, 10, 2, hair)
        elif pelo == "Coleta alta":
            fill_rect(7, 3, 10, 2, hair)
            fill_rect(10, 1, 4, 2, hair)
            fill_rect(17, 4, 3, 4, hair)
            fill_rect(18, 8, 2, 5, hair)
        elif pelo == "Moño doble":
            fill_rect(7, 4, 10, 2, hair)
            fill_rect(4, 2, 3, 3, hair)
            fill_rect(17, 2, 3, 3, hair)
            fill_rect(5, 6, 2, 5, hair)
            fill_rect(17, 6, 2, 5, hair)
        elif pelo == "Bob elegante":
            fill_rect(6, 3, 12, 2, hair)
            fill_rect(5, 5, 2, 8, hair)
            fill_rect(17, 5, 2, 8, hair)
            fill_rect(8, 5, 5, 1, hair)
        elif pelo == "Trenzas":
            fill_rect(6, 3, 12, 2, hair)
            fill_rect(5, 5, 2, 12, hair)
            fill_rect(17, 5, 2, 12, hair)
            px[(5, 10)] = "#FBBF24"
            px[(18, 10)] = "#FBBF24"

    # Vello facial o Maquillaje
    vf = cfg.get("vello_facial", "Sin vello")
    if vf == "Rubor suave":
        fill_rect(7, 11, 2, 1, facial_c)
        fill_rect(15, 11, 2, 1, facial_c)
    elif vf == "Labial coral":
        fill_rect(10, 13, 4, 1, facial_c)
    elif vf == "Delineado + Rubor":
        fill_rect(7, 11, 2, 1, facial_c)
        fill_rect(15, 11, 2, 1, facial_c)
        px[(7, 8)] = "#111827"
        px[(16, 8)] = "#111827"
        fill_rect(11, 13, 2, 1, facial_c)
    elif vf == "Bigote retro":
        fill_rect(9, 12, 6, 1, facial_c)
    elif vf == "Candado":
        fill_rect(9, 12, 6, 1, facial_c)
        fill_rect(10, 14, 4, 2, facial_c)
    elif vf == "Barba corta":
        fill_rect(7, 13, 10, 2, facial_c)
        fill_rect(9, 14, 6, 2, facial_c)
    elif vf == "Barba completa":
        fill_rect(6, 11, 1, 3, facial_c)
        fill_rect(17, 11, 1, 3, facial_c)
        fill_rect(7, 12, 10, 4, facial_c)
        fill_rect(9, 15, 6, 2, facial_c)

    # Ropa (silueta adaptada por género y 9 estilos)
    ropa = cfg.get("ropa", "Vestido Aventurera")
    if genero == "Mujer":
        fill_rect(6, 17, 12, 7, cloth_c)
        fill_rect(5, 18, 1, 4, cloth_c)
        fill_rect(18, 18, 1, 4, cloth_c)
    else:
        fill_rect(5, 17, 14, 7, cloth_c)
        fill_rect(4, 18, 1, 5, cloth_c)
        fill_rect(19, 18, 1, 5, cloth_c)

    if ropa == "Vestido Aventurera":
        fill_rect(10, 17, 4, 2, "#FEF08A")
        fill_rect(6, 20, 12, 1, "#78350F")
        fill_rect(11, 20, 2, 1, "#FBBF24")
        fill_rect(5, 22, 14, 2, cloth_c)
    elif ropa == "Falda Escolar RPG":
        fill_rect(7, 17, 10, 3, "#F8FAFC")
        fill_rect(11, 18, 2, 2, cloth_c)
        fill_rect(6, 20, 12, 4, cloth_c)
    elif ropa == "Armadura Valquiria":
        fill_rect(5, 17, 3, 2, "#E2E8F0")
        fill_rect(16, 17, 3, 2, "#E2E8F0")
        fill_rect(9, 18, 6, 4, "#F8FAFC")
        fill_rect(11, 19, 2, 2, "#FBBF24")
    elif ropa == "Kimono Místico":
        fill_rect(8, 17, 8, 7, cloth_c)
        fill_rect(10, 17, 4, 2, "#F8FAFC")
        fill_rect(6, 20, 12, 2, "#FACC15")
    elif ropa == "Túnica Aventurero":
        fill_rect(11, 17, 2, 7, "#FEF08A")
        fill_rect(5, 20, 14, 1, "#78350F")
        fill_rect(11, 20, 2, 1, "#FBBF24")
    elif ropa == "Sudadera Gamer":
        fill_rect(8, 17, 8, 2, "#1E293B")
        fill_rect(10, 19, 4, 3, "#FFFFFF")
    elif ropa == "Armadura Ligera":
        fill_rect(5, 17, 4, 3, "#94A3B8")
        fill_rect(15, 17, 4, 3, "#94A3B8")
        fill_rect(9, 18, 6, 4, "#CBD5E1")
    elif ropa == "Chaqueta Urbana":
        fill_rect(10, 17, 4, 7, "#0F172A")
        fill_rect(11, 17, 2, 7, "#E2E8F0")
    elif ropa == "Capa Mística":
        fill_rect(4, 17, 3, 7, "#4C1D95")
        fill_rect(17, 17, 3, 7, "#4C1D95")
        fill_rect(10, 17, 4, 2, "#FACC15")

    # Piercings y Aretes
    pier = cfg.get("piercings", "Ninguno")
    if pier == "Aro dorado":
        px[(6, 11)] = pierce_c
    elif pier == "Doble aro":
        px[(6, 11)] = pierce_c
        px[(17, 11)] = pierce_c
    elif pier == "Aretes estrella":
        fill_rect(5, 11, 2, 2, pierce_c)
        fill_rect(17, 11, 2, 2, pierce_c)
    elif pier == "Piercing ceja":
        px[(15, 8)] = pierce_c
    elif pier == "Nostril":
        px[(12, 11)] = pierce_c

    # Extras
    ext = cfg.get("extras", "Ninguno")
    if ext == "Lazo pixel":
        fill_rect(6, 3, 3, 2, extra_c)
        px[(7, 4)] = "#FEF08A"
    elif ext == "Gafas neón":
        fill_rect(7, 9, 4, 2, extra_c)
        fill_rect(13, 9, 4, 2, extra_c)
        fill_rect(11, 9, 2, 1, "#111827")
    elif ext == "Gafas redondas":
        fill_rect(7, 8, 4, 3, "#0F172A")
        fill_rect(13, 8, 4, 3, "#0F172A")
        fill_rect(8, 9, 2, 1, extra_c)
        fill_rect(14, 9, 2, 1, extra_c)
        fill_rect(11, 9, 2, 1, "#94A3B8")
    elif ext == "Auriculares":
        fill_rect(5, 7, 1, 5, extra_c)
        fill_rect(18, 7, 1, 5, extra_c)
        fill_rect(6, 3, 12, 1, extra_c)
    elif ext == "Cicatriz épica":
        px[(14, 8)] = extra_c
        px[(15, 9)] = extra_c
        px[(15, 11)] = extra_c
        px[(16, 12)] = extra_c
    elif ext == "Bufanda RPG":
        fill_rect(6, 15, 12, 2, extra_c)
        fill_rect(14, 17, 3, 4, extra_c)

    # Sombreros y Tiara
    hat = cfg.get("sombreros", "Sin sombrero")
    if hat == "Tiara estelar":
        fill_rect(8, 3, 8, 1, hat_c)
        fill_rect(11, 2, 2, 2, hat_c)
        px[(11, 2)] = "#FEF08A"
    elif hat == "Diadema orejas":
        fill_rect(7, 3, 10, 1, hat_c)
        fill_rect(6, 1, 2, 2, hat_c)
        fill_rect(16, 1, 2, 2, hat_c)
    elif hat == "Boina artista":
        fill_rect(6, 2, 11, 3, hat_c)
        fill_rect(11, 1, 2, 1, hat_c)
    elif hat == "Gorra pixel":
        fill_rect(6, 3, 12, 3, hat_c)
        fill_rect(15, 5, 5, 1, hat_c)
    elif hat == "Sombrero mago":
        fill_rect(4, 5, 16, 1, hat_c)
        fill_rect(7, 3, 10, 2, hat_c)
        fill_rect(9, 1, 6, 2, hat_c)
        fill_rect(7, 4, 10, 1, "#FACC15")
    elif hat == "Corona dorada":
        fill_rect(7, 3, 10, 2, hat_c)
        fill_rect(7, 2, 2, 1, hat_c)
        fill_rect(11, 1, 2, 2, hat_c)
        fill_rect(15, 2, 2, 1, hat_c)
        px[(11, 3)] = "#EF4444"
    elif hat == "Capucha bosque":
        fill_rect(5, 2, 14, 3, hat_c)
        fill_rect(5, 4, 2, 6, hat_c)
        fill_rect(17, 4, 2, 6, hat_c)

    rects = [
        f'<rect x="{x}" y="{y}" width="1" height="1" fill="{col}"/>'
        for (x, y), col in sorted(px.items())
    ]
    return (
        f'<svg class="{escape(cls)}" width="{size}" height="{size}" viewBox="0 0 24 24" '
        f'shape-rendering="crispEdges" role="img" aria-label="Avatar Pixel Art">{"".join(rects)}</svg>'
    )


def app_icon_png(size=192):
    """Genera un PNG nítido 16-bit de escudo/estrella RPG para instalar como PWA en Android e iPhone."""
    _, grid = SPRITES_16["escudo"]
    pal = SPRITES_16["escudo"][0]
    bg = bytes.fromhex("0D1F17")
    scale = max(1, size // 16)
    actual = 16 * scale
    rows = []
    for y in range(actual):
        gy = y // scale
        line = bytearray(b"\x00")
        for x in range(actual):
            gx = x // scale
            ch = grid[gy][gx]
            col = bg if ch == "." else bytes.fromhex(pal[ch][1:])
            line.extend(col)
        rows.append(bytes(line))
    raw = b"".join(rows)

    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    return (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", struct.pack(">IIBBBBB", actual, actual, 8, 2, 0, 0, 0))
        + chunk(b"IDAT", zlib.compress(raw, 6))
        + chunk(b"IEND", b"")
    )


def avatar_config_json(cfg):
    return json.dumps(cfg, ensure_ascii=False)

# === themes.py ===
"""Hojas de estilo globales, sistema de temas dinámicos y animaciones RPG."""

THEME_CSS = """
:root, [data-theme="Bosque Oscuro"] {
  color-scheme: dark;
  --bg: #0D1F17;
  --bg-alt: #12261D;
  --card: #183327;
  --card-hover: #1E4031;
  --surface: #10231B;
  --line: #284D3C;
  --ink: #F4F7F2;
  --mute: #9BB8A9;
  --accent: #4ADE80;
  --accent-ink: #062114;
  --accent-dim: rgba(74, 222, 128, 0.20);
  --xp-bar: #4ADE80;
  --hp-bar: #EF4444;
  --en-bar: #FACC15;
  --gold: #FBBF24;
  --danger: #F87171;
  --nav-bg: rgba(13, 31, 23, 0.92);
  --shadow: 0 10px 28px rgba(0, 0, 0, 0.35);
  --shadow-sm: 0 4px 14px rgba(0, 0, 0, 0.22);
}

[data-theme="Claro Minimalista"] {
  color-scheme: light;
  --bg: #F7F7F2;
  --bg-alt: #EFEFE8;
  --card: #FFFFFF;
  --card-hover: #F9FAF7;
  --surface: #F2F2EC;
  --line: #E2E4DC;
  --ink: #1A2420;
  --mute: #64746B;
  --accent: #16A34A;
  --accent-ink: #FFFFFF;
  --accent-dim: rgba(22, 163, 74, 0.14);
  --xp-bar: #22C55E;
  --hp-bar: #EF4444;
  --en-bar: #EAB308;
  --gold: #D97706;
  --danger: #DC2626;
  --nav-bg: rgba(255, 255, 255, 0.94);
  --shadow: 0 8px 24px rgba(26, 36, 32, 0.08);
  --shadow-sm: 0 3px 10px rgba(26, 36, 32, 0.05);
}

[data-theme="Azul Nocturno"] {
  color-scheme: dark;
  --bg: #08101E;
  --bg-alt: #0E192D;
  --card: #15233C;
  --card-hover: #1C2E4F;
  --surface: #0C1628;
  --line: #273D63;
  --ink: #F1F5F9;
  --mute: #94A8C7;
  --accent: #38BDF8;
  --accent-ink: #062133;
  --accent-dim: rgba(56, 189, 248, 0.20);
  --xp-bar: #38BDF8;
  --hp-bar: #F43F5E;
  --en-bar: #FACC15;
  --gold: #FBBF24;
  --danger: #FB7185;
  --nav-bg: rgba(9, 17, 30, 0.92);
  --shadow: 0 10px 30px rgba(0, 0, 0, 0.42);
  --shadow-sm: 0 4px 14px rgba(0, 0, 0, 0.25);
}

[data-theme="Lavanda Claro"] {
  color-scheme: light;
  --bg: #F3F0FA;
  --bg-alt: #EAE4F7;
  --card: #FFFFFF;
  --card-hover: #FAF8FF;
  --surface: #EFEBF9;
  --line: #DCD4F0;
  --ink: #231B36;
  --mute: #6B5F88;
  --accent: #7C3AED;
  --accent-ink: #FFFFFF;
  --accent-dim: rgba(124, 58, 237, 0.14);
  --xp-bar: #8B5CF6;
  --hp-bar: #E11D48;
  --en-bar: #D97706;
  --gold: #D97706;
  --danger: #DC2626;
  --nav-bg: rgba(255, 255, 255, 0.93);
  --shadow: 0 8px 24px rgba(35, 27, 54, 0.08);
  --shadow-sm: 0 3px 10px rgba(35, 27, 54, 0.05);
}

* { box-sizing: border-box; }
html { scroll-behavior: smooth; }
body {
  margin: 0;
  min-height: 100vh;
  background: radial-gradient(120% 70% at 15% -10%, var(--accent-dim), transparent 55%),
              linear-gradient(180deg, var(--bg), var(--bg-alt));
  color: var(--ink);
  font: 15px/1.5 "Inter", system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
  font-variant-numeric: tabular-nums;
  -webkit-font-smoothing: antialiased;
}

a { color: var(--accent); text-decoration: none; }
a:hover { text-decoration: underline; }
h1, h2, h3, p { margin: 0 0 10px; }
h1 { font-size: clamp(1.55rem, 3.6vw, 2.15rem); font-weight: 800; letter-spacing: -0.03em; }
h2 { font-size: 1.15rem; font-weight: 700; letter-spacing: -0.015em; }
h3 { font-size: 1rem; font-weight: 700; }
small, .hint { color: var(--mute); font-size: 0.84rem; }

/* Header superior */
.topbar {
  position: sticky;
  top: 0;
  z-index: 40;
  background: var(--nav-bg);
  backdrop-filter: blur(14px);
  -webkit-backdrop-filter: blur(14px);
  border-bottom: 1px solid var(--line);
}
.topbar-inner {
  max-width: 1040px;
  margin: auto;
  padding: 10px 16px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
}
.brand {
  display: flex;
  align-items: center;
  gap: 10px;
  color: var(--ink);
  font-weight: 800;
  font-size: 1rem;
  letter-spacing: -0.02em;
  text-decoration: none !important;
}
.brand-badge {
  width: 34px;
  height: 34px;
  border-radius: 10px;
  background: var(--accent);
  color: var(--accent-ink);
  display: grid;
  place-items: center;
  font-weight: 900;
  box-shadow: 0 4px 12px var(--accent-dim);
}
.top-actions {
  display: flex;
  align-items: center;
  gap: 8px;
  flex-wrap: wrap;
}
.pill-stat {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 6px 11px;
  background: var(--card);
  border: 1px solid var(--line);
  border-radius: 999px;
  font-weight: 700;
  font-size: 0.85rem;
  color: var(--ink);
  box-shadow: var(--shadow-sm);
}
.icon-btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  padding: 7px 11px;
  border-radius: 12px;
  background: var(--card);
  border: 1px solid var(--line);
  color: var(--ink);
  font: inherit;
  font-size: 0.85rem;
  font-weight: 700;
  cursor: pointer;
  text-decoration: none !important;
  transition: transform 0.14s, border-color 0.15s, background 0.15s;
}
.icon-btn:hover { border-color: var(--accent); background: var(--card-hover); }
.icon-btn:active { transform: scale(0.96); }

/* Contenido principal */
main.app-main {
  max-width: 1040px;
  margin: auto;
  padding: 18px 16px 108px;
}

/* Tarjetas modernas */
.card, details.card-details {
  background: var(--card);
  border: 1px solid var(--line);
  border-radius: 20px;
  padding: 18px;
  margin-bottom: 14px;
  box-shadow: var(--shadow-sm);
  transition: border-color 0.2s, transform 0.18s;
}
.card-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
  margin-bottom: 12px;
}

/* Botones */
.btn, button.btn-primary, form button:not(.icon-btn):not(.chip-btn):not(.fab):not(.task-check):not(.swatch):not(.close-x):not(.tab-btn):not(.soft) {
  cursor: pointer;
  font: inherit;
  font-weight: 700;
  font-size: 0.9rem;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 7px;
  background: var(--accent);
  color: var(--accent-ink);
  border: 0;
  border-radius: 13px;
  padding: 10px 16px;
  text-decoration: none !important;
  box-shadow: 0 4px 14px var(--accent-dim);
  transition: transform 0.14s, filter 0.14s;
}
.btn:hover, button.btn-primary:hover { filter: brightness(1.06); }
.btn:active, button.btn-primary:active { transform: scale(0.97); }
.btn.soft, button.soft {
  background: var(--surface);
  color: var(--ink);
  border: 1px solid var(--line);
  box-shadow: none;
}
.btn.danger-btn {
  background: var(--hp-bar);
  color: #FFFFFF;
  box-shadow: none;
}
.btn-sm { padding: 7px 12px !important; font-size: 0.82rem !important; border-radius: 10px !important; }

/* Formularios */
label { display: block; font-size: 0.88rem; font-weight: 600; margin-top: 11px; color: var(--ink); }
input, select, textarea {
  display: block;
  width: 100%;
  margin-top: 5px;
  font: inherit;
  background: var(--surface);
  border: 1px solid var(--line);
  color: var(--ink);
  border-radius: 12px;
  padding: 10px 12px;
  transition: border-color 0.16s, box-shadow 0.16s;
}
input:focus, select:focus, textarea:focus {
  outline: none;
  border-color: var(--accent);
  box-shadow: 0 0 0 3px var(--accent-dim);
}
input[type="checkbox"], input[type="radio"] {
  display: inline-block;
  width: auto;
  margin-top: 0;
  accent-color: var(--accent);
}
.form-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 10px 14px;
}

/* Chips y Filtros */
.chips {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-bottom: 14px;
  align-items: center;
}
.chip, .chip-btn {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 7px 13px;
  border-radius: 999px;
  background: var(--card);
  border: 1px solid var(--line);
  color: var(--mute);
  font: inherit;
  font-size: 0.84rem;
  font-weight: 700;
  cursor: pointer;
  text-decoration: none !important;
  transition: all 0.15s;
}
.chip:hover, .chip-btn:hover { border-color: var(--accent); color: var(--ink); }
.chip.chosen, .chip-btn.chosen {
  background: var(--accent);
  color: var(--accent-ink);
  border-color: transparent;
}

/* Dashboard Widgets (3 columnas adaptables) */
.dashboard-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 12px;
  margin-bottom: 16px;
}
.widget-card {
  background: var(--card);
  border: 1px solid var(--line);
  border-radius: 20px;
  padding: 15px;
  box-shadow: var(--shadow-sm);
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 10px;
}
.widget-title {
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-size: 0.82rem;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: var(--mute);
}
.survival-hearts {
  display: flex;
  align-items: center;
  gap: 4px;
}
.heart-dead { opacity: 0.25; filter: grayscale(1); }

/* Barras RPG */
.rpg-bar-wrap { margin-top: 6px; }
.rpg-bar-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-size: 0.82rem;
  font-weight: 700;
  margin-bottom: 4px;
}
.rpg-bar-label { display: inline-flex; align-items: center; gap: 6px; }
.rpg-track {
  width: 100%;
  height: 11px;
  background: var(--surface);
  border: 1px solid var(--line);
  border-radius: 999px;
  overflow: hidden;
}
.rpg-fill {
  height: 100%;
  border-radius: 999px;
  transition: width 0.45s cubic-bezier(0.22, 1, 0.36, 1);
}
.rpg-fill.xp { background: linear-gradient(90deg, #22C55E, var(--xp-bar)); }
.rpg-fill.hp { background: linear-gradient(90deg, #DC2626, var(--hp-bar)); }
.rpg-fill.en { background: linear-gradient(90deg, #EAB308, var(--en-bar)); }

/* Tarjetas de Tareas / Hoy */
.cat-group { margin-bottom: 16px; }
.cat-group-title {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 0.85rem;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: var(--mute);
  margin: 14px 0 8px;
}
.cat-dot { width: 10px; height: 10px; border-radius: 50%; display: inline-block; }

.task-card {
  display: flex;
  align-items: center;
  gap: 14px;
  background: var(--card);
  border: 1px solid var(--line);
  border-radius: 18px;
  padding: 13px 15px;
  margin-bottom: 9px;
  box-shadow: var(--shadow-sm);
  transition: transform 0.16s, border-color 0.16s, opacity 0.25s;
}
.task-card:hover { border-color: var(--accent); transform: translateY(-1px); }
.task-card.done { opacity: 0.62; }
.task-card.fate-highlight {
  border-color: var(--gold);
  box-shadow: 0 0 0 2px rgba(251, 191, 36, 0.28);
}
.task-icon-box {
  width: 46px;
  height: 46px;
  flex: none;
  border-radius: 14px;
  background: var(--surface);
  border: 1px solid var(--line);
  display: grid;
  place-items: center;
}
.task-body { flex: 1; min-width: 0; }
.task-top-row {
  display: flex;
  align-items: center;
  gap: 8px;
  flex-wrap: wrap;
}
.task-title {
  font-weight: 700;
  font-size: 0.98rem;
  color: var(--ink);
  overflow-wrap: anywhere;
}
.freq-badge {
  font-size: 0.72rem;
  font-weight: 700;
  padding: 2px 8px;
  border-radius: 999px;
  background: var(--accent-dim);
  color: var(--accent);
}
.task-rewards {
  display: flex;
  flex-wrap: wrap;
  gap: 6px 10px;
  margin-top: 5px;
  font-size: 0.79rem;
  color: var(--mute);
  font-weight: 600;
}
.rw-xp { color: var(--xp-bar); font-weight: 800; }
.rw-coin { color: var(--gold); font-weight: 800; }
.rw-impact { color: var(--accent); }

.task-check {
  width: 42px;
  height: 42px;
  flex: none;
  border-radius: 14px;
  border: 2px solid var(--accent);
  background: var(--surface);
  color: var(--accent);
  font-size: 1.25rem;
  font-weight: 900;
  cursor: pointer;
  display: grid;
  place-items: center;
  transition: all 0.16s;
}
.task-check:hover { background: var(--accent-dim); transform: scale(1.06); }
.task-check.checked { background: var(--accent); color: var(--accent-ink); border-color: var(--accent); }

/* Habilidades Grid */
.skills-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(240px, 1fr));
  gap: 14px;
}
.skill-card {
  background: var(--card);
  border: 1px solid var(--line);
  border-radius: 20px;
  padding: 16px;
  box-shadow: var(--shadow-sm);
  display: flex;
  flex-direction: column;
  gap: 10px;
  position: relative;
}
.skill-head {
  display: flex;
  align-items: center;
  gap: 12px;
}
.skill-badges {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
  font-size: 0.83rem;
  font-weight: 700;
}
.streak-pill {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  padding: 3px 9px;
  border-radius: 999px;
  background: rgba(249, 115, 22, 0.15);
  color: #FB923C;
  font-weight: 800;
  font-size: 0.8rem;
}
.medal-pill {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  padding: 3px 9px;
  border-radius: 999px;
  background: var(--surface);
  border: 1px solid var(--line);
  font-size: 0.78rem;
  font-weight: 700;
}

/* Tienda y Recompensas */
.shop-hero {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 12px;
  background: var(--card);
  border: 1px solid var(--line);
  border-radius: 20px;
  padding: 16px 20px;
  margin-bottom: 14px;
  box-shadow: var(--shadow-sm);
}
.coin-counter {
  display: flex;
  align-items: center;
  gap: 10px;
}
.coin-counter strong {
  font-size: 1.75rem;
  font-weight: 900;
  color: var(--gold);
  letter-spacing: -0.02em;
}
.shop-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(210px, 1fr));
  gap: 14px;
}
.shop-card {
  background: var(--card);
  border: 1px solid var(--line);
  border-radius: 20px;
  padding: 16px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 10px;
  box-shadow: var(--shadow-sm);
}
.shop-card.add-reward-card {
  border: 2px dashed var(--accent);
  background: var(--accent-dim);
  align-items: center;
  justify-content: center;
  text-align: center;
  cursor: pointer;
  min-height: 175px;
}
.price-tag {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  font-weight: 800;
  color: var(--gold);
  font-size: 0.95rem;
}

/* Planificador Circular 24h */
.planner-layout {
  display: grid;
  grid-template-columns: minmax(280px, 380px) 1fr;
  gap: 18px;
  align-items: start;
}
.clock-card {
  background: var(--card);
  border: 1px solid var(--line);
  border-radius: 24px;
  padding: 18px;
  text-align: center;
  box-shadow: var(--shadow-sm);
}
.clock-wrap {
  position: relative;
  width: min(100%, 310px);
  aspect-ratio: 1;
  margin: 6px auto 12px;
}
.clock-svg {
  width: 100%;
  height: 100%;
  display: block;
}
.clock-arc {
  cursor: pointer;
  transition: opacity 0.16s, stroke-width 0.16s;
}
.clock-arc:hover { opacity: 0.85; }
.clock-center {
  position: absolute;
  inset: 22%;
  border-radius: 50%;
  background: var(--surface);
  border: 1px solid var(--line);
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 10px;
  box-shadow: inset 0 2px 10px rgba(0, 0, 0, 0.22);
}
.clock-range {
  font-size: 0.84rem;
  font-weight: 800;
  color: var(--accent);
  line-height: 1.25;
}
.clock-sub {
  font-size: 0.75rem;
  color: var(--mute);
  margin-top: 3px;
}

/* Perfil y Avatar */
.profile-hero {
  background: var(--card);
  border: 1px solid var(--line);
  border-radius: 24px;
  padding: 22px;
  display: grid;
  grid-template-columns: auto 1fr auto;
  gap: 18px;
  align-items: center;
  box-shadow: var(--shadow-sm);
  margin-bottom: 14px;
}
.avatar-frame {
  width: 108px;
  height: 108px;
  border-radius: 50%;
  background: radial-gradient(circle, var(--accent-dim), var(--surface));
  border: 3px solid var(--accent);
  display: grid;
  place-items: center;
  overflow: hidden;
  box-shadow: 0 0 20px var(--accent-dim);
}
.top-skills-row {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 12px;
}
.rank-badge-num {
  position: absolute;
  top: 12px;
  right: 14px;
  width: 26px;
  height: 26px;
  border-radius: 50%;
  background: var(--accent);
  color: var(--accent-ink);
  font-weight: 900;
  font-size: 0.82rem;
  display: grid;
  place-items: center;
}

/* Editor de Avatar */
.avatar-editor-grid {
  display: grid;
  grid-template-columns: 260px 1fr;
  gap: 18px;
  align-items: start;
}
.swatch-row {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-top: 10px;
}
.swatch {
  width: 34px;
  height: 34px;
  border-radius: 10px;
  border: 2px solid var(--line);
  cursor: pointer;
  transition: transform 0.14s, border-color 0.14s;
}
.swatch.active {
  border-color: var(--ink);
  transform: scale(1.12);
  box-shadow: 0 0 0 3px var(--accent-dim);
}

/* La Tarea del Destino (Marco de Madera y Gemas RPG) */
.rpg-wood-frame {
  background: linear-gradient(145deg, #5C3A21, #3D2514);
  border: 4px solid #8B5A2B;
  outline: 3px solid #2A180B;
  border-radius: 22px;
  padding: 20px;
  position: relative;
  color: #FEF3C7;
  box-shadow: 0 18px 50px rgba(0, 0, 0, 0.72), inset 0 2px 0 rgba(255, 226, 150, 0.25);
}
.rpg-gem {
  position: absolute;
  width: 16px;
  height: 16px;
  border-radius: 4px;
  transform: rotate(45deg);
  border: 2px solid #FDE68A;
  box-shadow: 0 0 10px currentColor;
}
.rpg-gem.tl { top: 10px; left: 10px; background: #10B981; color: #10B981; }
.rpg-gem.tr { top: 10px; right: 10px; background: #EF4444; color: #EF4444; }
.rpg-gem.bl { bottom: 10px; left: 10px; background: #3B82F6; color: #3B82F6; }
.rpg-gem.br { bottom: 10px; right: 10px; background: #F59E0B; color: #F59E0B; }

.fate-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 10px;
  margin: 16px 0;
}
.fate-cell {
  background: rgba(24, 14, 7, 0.78);
  border: 2px solid #7C4D25;
  border-radius: 14px;
  padding: 11px 8px;
  text-align: center;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 6px;
  color: #FEF3C7;
  font-size: 0.8rem;
  font-weight: 700;
  transition: transform 0.12s, border-color 0.12s, background 0.12s;
}
.fate-cell.active {
  background: linear-gradient(145deg, #B45309, #78350F);
  border-color: #FACC15;
  transform: scale(1.05);
  box-shadow: 0 0 16px rgba(250, 204, 21, 0.55);
}

/* Bottom Navigation Bar Fija (5 Pestañas) */
nav.bottom-nav {
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  z-index: 45;
  background: var(--nav-bg);
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
  border-top: 1px solid var(--line);
  padding: 6px 8px max(8px, env(safe-area-inset-bottom));
  box-shadow: 0 -8px 26px rgba(0, 0, 0, 0.25);
}
.bottom-nav-inner {
  max-width: 720px;
  margin: auto;
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  gap: 4px;
}
.bottom-nav a {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 3px;
  padding: 6px 4px;
  border-radius: 14px;
  color: var(--mute);
  font-size: 0.73rem;
  font-weight: 700;
  text-decoration: none !important;
  transition: background 0.15s, color 0.15s;
}
.bottom-nav a[aria-current="page"] {
  color: var(--accent);
  background: var(--accent-dim);
}

/* Botón flotante (+) */
.fab {
  position: fixed;
  right: max(18px, calc(50% - 500px));
  bottom: 84px;
  z-index: 44;
  width: 56px;
  height: 56px;
  border-radius: 18px;
  background: var(--accent);
  color: var(--accent-ink);
  border: 0;
  font-size: 1.8rem;
  font-weight: 900;
  cursor: pointer;
  display: grid;
  place-items: center;
  box-shadow: 0 10px 26px var(--accent-dim), 0 4px 12px rgba(0, 0, 0, 0.35);
  transition: transform 0.15s;
}
.fab:hover { transform: scale(1.07); }
.fab:active { transform: scale(0.95); }

/* Modales */
.modal-backdrop {
  position: fixed;
  inset: 0;
  z-index: 80;
  background: rgba(0, 0, 0, 0.68);
  backdrop-filter: blur(4px);
  display: none;
  align-items: center;
  justify-content: center;
  padding: 16px;
}
.modal-backdrop.open { display: flex; }
.modal-box {
  width: min(100%, 540px);
  max-height: 90vh;
  overflow-y: auto;
  background: var(--card);
  border: 1px solid var(--line);
  border-radius: 24px;
  padding: 22px;
  box-shadow: var(--shadow);
  position: relative;
}
.close-x {
  position: absolute;
  top: 14px;
  right: 14px;
  width: 34px;
  height: 34px;
  border-radius: 10px;
  border: 1px solid var(--line);
  background: var(--surface);
  color: var(--ink);
  font-weight: 800;
  cursor: pointer;
}

/* Level Up Modal */
.levelup-box {
  text-align: center;
  background: radial-gradient(circle at top, rgba(250, 204, 21, 0.28), transparent 60%), var(--card);
  border: 2px solid var(--gold);
  box-shadow: 0 0 45px rgba(250, 204, 21, 0.35);
}
.levelup-title {
  font-size: 2.1rem;
  font-weight: 900;
  color: var(--gold);
  letter-spacing: 0.04em;
  text-shadow: 0 2px 12px rgba(250, 204, 21, 0.45);
}

/* Animaciones emergentes de recompensa */
.toast-layer {
  position: fixed;
  top: 72px;
  right: 18px;
  z-index: 95;
  display: flex;
  flex-direction: column;
  gap: 8px;
  pointer-events: none;
}
.rpg-toast {
  background: var(--card);
  border: 2px solid var(--accent);
  color: var(--ink);
  padding: 10px 15px;
  border-radius: 14px;
  font-weight: 800;
  font-size: 0.9rem;
  box-shadow: var(--shadow);
  display: flex;
  align-items: center;
  gap: 8px;
  animation: popRise 0.35s ease-out;
}
.crit-badge {
  display: inline-block;
  padding: 3px 9px;
  border-radius: 8px;
  background: linear-gradient(135deg, #F59E0B, #EA580C);
  color: #FFFFFF;
  font-weight: 900;
  font-size: 0.78rem;
  letter-spacing: 0.03em;
  box-shadow: 0 0 12px rgba(245, 158, 11, 0.55);
}

/* Avisos */
.notice {
  padding: 12px 15px;
  border-radius: 14px;
  background: var(--accent-dim);
  border: 1px solid var(--accent);
  color: var(--ink);
  font-weight: 600;
  margin-bottom: 14px;
}

/* Theme selector cards */
.theme-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 10px;
}
.theme-option {
  border: 2px solid var(--line);
  border-radius: 16px;
  padding: 12px;
  background: var(--surface);
  cursor: pointer;
  text-align: left;
  color: var(--ink);
  font: inherit;
}
.theme-option.active {
  border-color: var(--accent);
  box-shadow: 0 0 0 3px var(--accent-dim);
}
.theme-dots { display: flex; gap: 6px; margin-bottom: 8px; }
.theme-dots span { width: 18px; height: 18px; border-radius: 50%; border: 1px solid rgba(128,128,128,0.35); }

/* Tabs genéricas */
.tab-bar {
  display: flex;
  gap: 6px;
  flex-wrap: wrap;
  margin-bottom: 14px;
  border-bottom: 1px solid var(--line);
  padding-bottom: 10px;
}
.tab-btn {
  background: var(--surface);
  color: var(--mute);
  border: 1px solid var(--line);
  border-radius: 12px;
  padding: 8px 14px;
  font: inherit;
  font-weight: 700;
  font-size: 0.85rem;
  cursor: pointer;
  text-decoration: none !important;
}
.tab-btn.active {
  background: var(--accent);
  color: var(--accent-ink);
  border-color: transparent;
}

.entry {
  border-top: 1px solid var(--line);
  padding: 11px 0;
  overflow-wrap: anywhere;
}
.entry:first-child { border-top: 0; padding-top: 0; }
.row { display: flex; justify-content: space-between; align-items: center; gap: 10px; }
.journal { white-space: pre-wrap; overflow-wrap: anywhere; line-height: 1.6; }
.chat-bubble { background: var(--surface); border-radius: 16px; padding: 12px 14px; margin: 8px 0; border: 1px solid var(--line); }
.chat-bubble.user { border-color: var(--accent); background: var(--accent-dim); }
.chat-label { font-size: 0.75rem; color: var(--mute); font-weight: 700; margin-bottom: 4px; }
.evid { max-height: 240px; max-width: 100%; border-radius: 14px; }
.alerta {
  position: fixed;
  z-index: 90;
  right: 14px;
  top: 14px;
  background: var(--card);
  border: 2px solid var(--accent);
  color: var(--ink);
  padding: 14px;
  border-radius: 16px;
  box-shadow: var(--shadow);
}

@keyframes popRise {
  0% { opacity: 0; transform: translateY(14px) scale(0.92); }
  100% { opacity: 1; transform: translateY(0) scale(1); }
}

@media (max-width: 820px) {
  .dashboard-grid, .planner-layout, .top-skills-row, .avatar-editor-grid {
    grid-template-columns: 1fr;
  }
  .profile-hero {
    grid-template-columns: 1fr;
    text-align: center;
    justify-items: center;
  }
}

@media (max-width: 560px) {
  .form-grid, .theme-grid { grid-template-columns: 1fr; }
  .pill-stat.hide-sm { display: none; }
}

/* Panel Interactivo de Ejecución de Tarea (Acordeón RPG) */
.task-wrapper {
  background: var(--card);
  border: 1px solid var(--line);
  border-radius: 18px;
  margin-bottom: 10px;
  box-shadow: var(--shadow-sm);
  overflow: hidden;
  transition: border-color 0.16s, box-shadow 0.16s;
}
.task-wrapper:hover { border-color: var(--accent); }
.task-wrapper.fate-highlight {
  border-color: var(--gold);
  box-shadow: 0 0 0 2px rgba(251, 191, 36, 0.28);
}
.task-wrapper .task-card {
  margin-bottom: 0;
  border: 0;
  border-radius: 0;
  box-shadow: none;
  background: transparent;
  cursor: pointer;
}
.task-wrapper .task-card:hover { transform: none; }
.task-chevron {
  font-size: 0.85rem;
  color: var(--mute);
  transition: transform 0.2s;
  margin-left: 4px;
}
.task-wrapper.expanded .task-chevron { transform: rotate(180deg); color: var(--accent); }

.task-panel {
  display: none;
  border-top: 1px solid var(--line);
  background: var(--surface);
  padding: 16px;
}
.task-wrapper.expanded .task-panel { display: block; animation: popRise 0.22s ease-out; }

.panel-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 14px;
}
.panel-box {
  background: var(--card);
  border: 1px solid var(--line);
  border-radius: 16px;
  padding: 14px;
}
.panel-box h4 {
  margin: 0 0 8px;
  font-size: 0.92rem;
  font-weight: 800;
  color: var(--ink);
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 6px;
}
.timer-display {
  font-size: 2rem;
  font-weight: 900;
  color: var(--accent);
  letter-spacing: 0.02em;
  margin: 4px 0;
}
.timer-meta {
  display: flex;
  justify-content: space-between;
  font-size: 0.78rem;
  color: var(--mute);
  margin-bottom: 6px;
}
.timer-controls {
  display: flex;
  flex-wrap: wrap;
  gap: 7px;
  margin-top: 10px;
}

/* Checkpoints analíticos */
.checkpoints-row {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(92px, 1fr));
  gap: 8px;
  margin-top: 10px;
}
.cp-box {
  border: 1px solid var(--line);
  border-radius: 12px;
  padding: 8px 6px;
  text-align: center;
  background: var(--surface);
  color: var(--mute);
  font: inherit;
  font-size: 0.76rem;
  font-weight: 700;
  cursor: not-allowed;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 3px;
  transition: all 0.16s;
}
.cp-box.unlocked {
  border-color: var(--accent);
  color: var(--ink);
  background: var(--accent-dim);
  cursor: pointer;
}
.cp-box.unlocked:hover { transform: translateY(-2px); }
.cp-box.done {
  border-color: var(--xp-bar);
  background: var(--accent);
  color: var(--accent-ink);
  cursor: default;
}

.final-check-btn {
  width: 100%;
  margin-top: 12px;
  padding: 11px 16px;
  border-radius: 14px;
  font: inherit;
  font-weight: 800;
  font-size: 0.92rem;
  border: 0;
  cursor: pointer;
  background: linear-gradient(135deg, #22C55E, var(--accent));
  color: var(--accent-ink);
  box-shadow: 0 4px 16px var(--accent-dim);
}
.final-check-btn:disabled {
  background: var(--surface);
  color: var(--mute);
  border: 1px solid var(--line);
  box-shadow: none;
  cursor: not-allowed;
}

/* Tags de recursos */
.tag-cloud {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  margin: 6px 0;
}
.tag-pill {
  padding: 5px 10px;
  border-radius: 999px;
  border: 1px solid var(--line);
  background: var(--surface);
  color: var(--mute);
  font: inherit;
  font-size: 0.76rem;
  font-weight: 700;
  cursor: pointer;
}
.tag-pill.active {
  background: var(--accent);
  color: var(--accent-ink);
  border-color: transparent;
}

/* Wishlist / Upgrades */
.wish-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
  padding: 8px 0;
  border-top: 1px solid var(--line);
  font-size: 0.84rem;
}
.wish-item:first-child { border-top: 0; padding-top: 0; }
.prio-Alta { color: #F87171; font-weight: 800; }
.prio-Media { color: #FBBF24; font-weight: 800; }
.prio-Baja { color: var(--accent); font-weight: 800; }

/* Evidencia Drag & Drop y Tutor IA */
.dropzone {
  border: 2px dashed var(--line);
  border-radius: 14px;
  padding: 14px;
  text-align: center;
  background: var(--surface);
  cursor: pointer;
  transition: border-color 0.16s, background 0.16s;
}
.dropzone.dragover {
  border-color: var(--accent);
  background: var(--accent-dim);
}
.evid-preview {
  max-height: 170px;
  max-width: 100%;
  border-radius: 12px;
  margin-top: 8px;
  border: 1px solid var(--line);
}
.ai-tutor-card {
  margin-top: 12px;
  background: var(--surface);
  border: 1px solid var(--accent);
  border-radius: 16px;
  padding: 14px;
}
.ai-badge {
  display: inline-block;
  padding: 4px 10px;
  border-radius: 999px;
  font-size: 0.8rem;
  font-weight: 800;
  margin-bottom: 8px;
}
.ai-badge.ok { background: rgba(74, 222, 128, 0.2); color: #4ADE80; }
.ai-badge.warn { background: rgba(251, 191, 36, 0.2); color: #FBBF24; }
.ai-badge.err { background: rgba(248, 113, 113, 0.2); color: #F87171; }

@media (max-width: 780px) {
  .panel-grid { grid-template-columns: 1fr; }
}
"""

# === finance_extra.py ===
"""Lógica base conservada: finanzas, diario, ahorro, sueño, rutinas, horario, iCal y Tutor IA."""

import base64
import csv
from datetime import date, datetime, timedelta, timezone
from html import escape
import io
import json
import mimetypes
import os
from pathlib import Path
import re
import unicodedata
from urllib.error import URLError
from urllib.request import Request, urlopen
from uuid import UUID, uuid4
import zipfile
import xml.etree.ElementTree as ET


CLAVE_SESION = ""


def e(valor):
    return escape(str(valor), quote=True)


def set_clave_sesion(clave):
    global CLAVE_SESION
    CLAVE_SESION = texto_limpio(clave, 400)


def dato(db, sql, args=()):
    return db.execute(sql, args).fetchone()[0]


def horas_fmt(minutos):
    return f"{minutos // 60} h {minutos % 60:02} min"


def bloques_dia(db, d):
    return list(db.execute("SELECT * FROM bloques WHERE dia=? ORDER BY inicio", (date.fromisoformat(d).weekday(),)))


def resumen_mes(db, mes):
    args = (mensual_valido(mes) + "%",)

    def suma(sql):
        return dato(db, sql, args) or 0

    ingresos = suma("SELECT SUM(centimos) FROM movimientos WHERE tipo='Ingreso' AND fecha LIKE ?")
    gastos = suma("SELECT SUM(centimos) FROM movimientos WHERE tipo='Gasto' AND fecha LIKE ?")
    hab = dict(db.execute("SELECT estado, count(*) FROM pruebas WHERE fecha LIKE ? GROUP BY estado", args))
    noches = db.execute("SELECT count(*), avg(minutos) FROM noches WHERE fecha LIKE ?", args).fetchone()
    return dict(
        ingresos=ingresos,
        gastos=gastos,
        ahorro=suma("SELECT sum(valor) FROM aportes WHERE fecha LIKE ?"),
        misiones=suma("SELECT count(*) FROM acciones WHERE estado='Hecha' AND fecha LIKE ?"),
        omitidas=suma("SELECT count(*) FROM acciones WHERE estado='Omitida' AND fecha LIKE ?"),
        xp=suma(
            "SELECT sum(xp) FROM acciones JOIN misiones ON misiones.id=acciones.mision WHERE estado='Hecha' AND fecha LIKE ?"
        ),
        completas=hab.get("Cumplida", 0),
        faltas=hab.get("Incumplida", 0),
        pendientes=hab.get("Por revisar", 0),
        noches=noches[0],
        min_sueno=round(noches[1] or 0),
        diario=suma("SELECT count(*) FROM diario WHERE fecha LIKE ?"),
        premios=suma("SELECT count(*) FROM canjes WHERE fecha LIKE ?"),
    )


def comparacion(db, mes, s):
    total = s["completas"] + s["faltas"]
    if not total:
        return "Todavía no hay rutinas evaluadas este mes."
    pct = round(100 * s["completas"] / total)
    ref = db.execute("SELECT * FROM marcas WHERE mes=?", (mes,)).fetchone()
    if ref:
        brecha = pct - ref["porcentaje"]
        return (
            f"Tu cumplimiento es {pct}% en {total} rutinas evaluadas. "
            f"{ref['grupo']} registró {ref['porcentaje']}% según tu referencia. Diferencia: {brecha:+d} puntos porcentuales."
        )
    return f"Has cumplido {s['completas']} de {total} rutinas evaluadas ({pct}%). Puedes añadir el porcentaje real de tu grupo en Mi mes."


def registrar_revision(db, r, f, estado, foto, nota):
    db.execute("INSERT OR REPLACE INTO pruebas VALUES (?,?,?,?,?)", (r, f, estado, foto, nota))
    db.execute(
        "INSERT INTO bitacora VALUES (?,?,?,?,?)",
        (str(uuid4()), r, f, datetime.now().isoformat(timespec="seconds"), estado + " · " + nota),
    )


def documentar_omision(db, r, f):
    med = resumen_mes(db, f[:7])
    nota = comparacion(db, f[:7], med)
    db.execute(
        "UPDATE bitacora SET detalle=detalle||? WHERE rowid=(SELECT max(rowid) FROM bitacora WHERE rutina=? AND fecha=?)",
        (" " + nota, r, f),
    )


def poner_al_dia(db, hoy):
    for r in db.execute("SELECT * FROM rutinas"):
        limite = min(hoy, r["fin"] or hoy)
        fin = date.fromisoformat(limite)
        dias = {x[0] for x in db.execute("SELECT fecha FROM pruebas WHERE rutina=? AND fecha<?", (r["id"], limite))}
        d = date.fromisoformat(r["inicio"])
        while d < fin:
            f = d.isoformat()
            if f not in dias:
                registrar_revision(db, r["id"], f, "Incumplida", "", "Día cerrado sin evidencia. −2 puntos de constancia.")
                documentar_omision(db, r["id"], f)
            d += timedelta(days=1)


def puntos_rutina(db):
    return dato(
        db,
        "SELECT COALESCE(SUM(CASE estado WHEN 'Cumplida' THEN 5 WHEN 'Incumplida' THEN -2 ELSE 0 END),0) FROM pruebas",
    )


def metas_estado(db, hoy):
    for r in db.execute(
        """SELECT m.*, d.valor diaria, COALESCE(SUM(a.valor),0) reunido,
                  COALESCE(SUM(CASE WHEN a.fecha=? THEN a.valor END),0) hoy_aportado
           FROM metas m
           LEFT JOIN metas_diarias d ON d.meta=m.id
           LEFT JOIN aportes a ON a.meta=m.id
           GROUP BY m.id ORDER BY m.fin, m.rowid""",
        (hoy,),
    ):
        falta = max(0, r["objetivo"] - r["reunido"])
        dias = max(1, (date.fromisoformat(r["fin"]) - date.fromisoformat(hoy)).days + 1)
        yield r, falta, (falta + dias - 1) // dias


def normalizar(s):
    return "".join(c for c in unicodedata.normalize("NFD", s.lower().strip()) if not unicodedata.combining(c))


def leer_lineas_horario(texto_):
    filas = []
    for linea in texto_.splitlines():
        if not linea.strip():
            continue
        sep = ";" if ";" in linea else ("\t" if "\t" in linea else ",")
        v = [z.strip() for z in next(csv.reader([linea], delimiter=sep))]
        if len(v) not in (5, 6):
            raise ValueError("Usa día;inicio;fin;actividad;lugar;minutos de aviso, una línea por bloque.")
        if normalizar(v[0]) == "dia":
            continue
        etiquetas = [normalizar(x) for x in DIAS]
        day = normalizar(v[0])[:3]
        if day not in etiquetas or hmin(v[2]) <= hmin(v[1]):
            raise ValueError("Comprueba el día y las horas de inicio y fin.")
        filas.append((etiquetas.index(day), v[1], v[2], nombre_corto(v[3]), texto_limpio(v[4], 100), numero(v[5] if len(v) == 6 else 10, 0, 120)))
    if not filas or len(filas) > 250:
        raise ValueError("Confirma entre 1 y 250 bloques.")
    return filas


def borrador_local(nombre, raw):
    ext = Path(nombre).suffix.lower()
    if ext in (".csv", ".txt", ".tsv"):
        try:
            return raw.decode("utf-8-sig")[:50000]
        except UnicodeDecodeError:
            return raw.decode("cp1252", errors="replace")[:50000]
    if ext not in (".xlsx", ".docx", ".ods"):
        return ""
    try:
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            def xml_read(path):
                if z.getinfo(path).file_size > 4 * 1024**2:
                    raise ValueError("Tabla extensa")
                doc = z.read(path)
                if b"<!DOCTYPE" in doc.upper():
                    raise ValueError("Documento XML no admitido")
                return ET.fromstring(doc)

            if ext == ".xlsx":
                ss = []
                if "xl/sharedStrings.xml" in z.namelist():
                    ss = ["".join(t.text or "" for t in node.iterfind(".//{*}t")) for node in xml_read("xl/sharedStrings.xml")]
                lines = []
                for path in sorted(n for n in z.namelist() if re.fullmatch(r"xl/worksheets/sheet[0-9]+\.xml", n))[:20]:
                    for row in xml_read(path).iterfind(".//{*}row"):
                        parts = []
                        for cell in row.findall("{*}c"):
                            val = cell.findtext("{*}v", "")
                            if cell.get("t") == "s":
                                val = ss[int(val)]
                            elif cell.get("t") == "inlineStr":
                                val = "".join(t.text or "" for t in cell.iterfind(".//{*}t"))
                            elif re.fullmatch(r"0\.[0-9]+", val):
                                minute = round(float(val) * 1440) % 1440
                                val = f"{minute // 60:02}:{minute % 60:02}"
                            parts.append(val)
                        lines.append(";".join(parts))
            elif ext == ".docx":
                rt = xml_read("word/document.xml")
                lines = [";".join("".join(c.itertext()).strip() for c in row.findall("{*}tc")) for row in rt.iterfind(".//{*}tr")]
                if not lines:
                    lines = ["".join(r.itertext()) for r in rt.iterfind(".//{*}p")]
            else:
                lines = [";".join("".join(c.itertext()).strip() for c in row) for row in xml_read("content.xml").iterfind(".//{*}table-row")]
            return "\n".join(lines)[:50000]
    except (ValueError, IndexError, KeyError, zipfile.BadZipFile, ET.ParseError, RuntimeError):
        return ""


def mime_dato(nombre, raw):
    if raw.startswith(b"\xff\xd8\xff"):
        return "image/jpeg"
    if raw.startswith(b"\x89PNG\r\n\x1a\n"):
        return "image/png"
    if raw[:4] == b"RIFF" and raw[8:12] == b"WEBP":
        return "image/webp"
    return mimetypes.guess_type(nombre)[0] or "application/octet-stream"


def consulta_ia(instruccion, contenido):
    clave = CLAVE_SESION or os.environ.get("OPENAI_API_KEY")
    if not clave:
        raise ValueError("Configura una clave de API en Tutor o Ajustes para usar esta opción.")
    payload = {
        "model": os.environ.get("MI_RITMO_MODELO", "gpt-4.1-mini"),
        "store": False,
        "max_output_tokens": 3000,
        "instructions": instruccion,
        "input": [{"role": "user", "content": contenido}],
    }
    req = Request(
        "https://api.openai.com/v1/responses",
        json.dumps(payload).encode(),
        {"Authorization": "Bearer " + clave, "Content-Type": "application/json"},
    )
    try:
        with urlopen(req, timeout=50) as res:
            obj = json.load(res)
    except (URLError, TimeoutError, OSError) as err:
        raise ValueError("La consulta no se completó. Revisa conexión, clave, saldo de API y formato del archivo.") from err
    out = "\n".join(
        v.get("text", "")
        for item in obj.get("output", [])
        for v in item.get("content", [])
        if v.get("type") == "output_text"
    ).strip()
    if not out:
        raise ValueError("No hubo una respuesta legible. Puedes continuar con la revisión manual.")
    return out


def ical(db):

    def esc(v):
        return v.replace("\\", "\\\\").replace("\n", "\\n").replace("\r", "").replace(",", "\\,").replace(";", "\\;")

    lineas = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Mi Ritmo//Agenda//ES", "CALSCALE:GREGORIAN"]
    sello = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    for i in range(30):
        d = date.today() + timedelta(days=i)
        for b in bloques_dia(db, d.isoformat()):
            stamp = d.strftime("%Y%m%d")
            lineas += [
                "BEGIN:VEVENT",
                f'UID:clase-{b["id"]}-{stamp}@mi-ritmo.local',
                "DTSTAMP:" + sello,
                "SUMMARY:" + esc(b["nombre"]),
                "LOCATION:" + esc(b["lugar"]),
                "DTSTART:" + stamp + "T" + b["inicio"].replace(":", "") + "00",
                "DTEND:" + stamp + "T" + b["fin"].replace(":", "") + "00",
                "BEGIN:VALARM",
                "TRIGGER:-PT" + str(b["aviso"]) + "M",
                "ACTION:DISPLAY",
                "DESCRIPTION:" + esc(b["nombre"] + " · " + b["lugar"]),
                "END:VALARM",
                "END:VEVENT",
            ]
        for t in del_dia(db, d.isoformat()):
            lineas += [
                "BEGIN:VEVENT",
                f'UID:{t["id"]}-{d:%Y%m%d}@mi-ritmo.local',
                "DTSTAMP:" + sello,
                "SUMMARY:" + esc(t["nombre"]),
            ]
            if t["hora"]:
                inicio = datetime.fromisoformat(f'{d}T{t["hora"]}')
                lineas += [
                    "DTSTART:" + inicio.strftime("%Y%m%dT%H%M%S"),
                    "DTEND:" + (inicio + timedelta(minutes=t["minutos"])).strftime("%Y%m%dT%H%M%S"),
                ]
            else:
                lineas += [
                    "DTSTART;VALUE=DATE:" + d.strftime("%Y%m%d"),
                    "DTEND;VALUE=DATE:" + (d + timedelta(days=1)).strftime("%Y%m%d"),
                ]
            lineas += ["END:VEVENT"]
    lineas += ["END:VCALENDAR"]
    plegadas = []
    for linea in lineas:
        parte = ""
        for caracter in linea:
            if len((parte + caracter).encode()) > 75:
                plegadas.append(parte)
                parte = " "
            parte += caracter
        plegadas.append(parte)
    return "\r\n".join(plegadas) + "\r\n"


def avisos(db):

    ahora = datetime.now()
    res = []
    for delta in (0, 1):
        dia = (ahora.date() + timedelta(days=delta)).isoformat()
        for b in bloques_dia(db, dia):
            hora = datetime.fromisoformat(dia + "T" + b["inicio"])
            if hora - timedelta(minutes=b["aviso"]) <= ahora < hora + timedelta(minutes=1):
                res.append({"id": b["id"] + dia, "texto": f'{b["inicio"]} · {b["nombre"]} · {b["lugar"] or "lugar por definir"}'})
    for t in del_dia(db, ahora.date().isoformat()):
        if t["hora"] and pendiente(t) and hmin(t["hora"]) - 5 <= ahora.hour * 60 + ahora.minute <= hmin(t["hora"]):
            res.append({"id": t["id"] + ahora.date().isoformat(), "texto": t["hora"] + " · " + t["nombre"]})
    return res


def avisos_llegada(db):
    ahora = datetime.now()
    res = []
    for b in bloques_dia(db, ahora.date().isoformat()):
        if hmin(b["inicio"]) - b["aviso"] <= ahora.hour * 60 + ahora.minute < hmin(b["fin"]):
            fila = db.execute("SELECT lat, lon FROM lugares WHERE nombre=?", (b["lugar"],)).fetchone()
            if fila:
                res.append(
                    {
                        "id": b["id"] + ahora.date().isoformat() + "-lugar",
                        "geo": list(fila),
                        "texto": "Llegaste a " + b["lugar"] + " · " + b["nombre"] + " · " + b["inicio"],
                    }
                )
    return res


def actualizar_registro(db, ruta, m):
    uid = str(UUID(m["id"]))
    if ruta == "/editar-movimiento":
        tipo, categoria = m["clase"].split(" · ", 1)
        datos = validar_mov(dict(m, tipo=tipo, categoria=categoria, centimos=dinero_a_centimos(m["monto"])))
        fila = db.execute(
            "UPDATE movimientos SET fecha=?, tipo=?, categoria=?, centimos=?, nota=? WHERE id=?",
            (*datos[1:], uid),
        )
    elif ruta == "/editar-mision":
        fila = db.execute(
            "UPDATE misiones SET nombre=?, minutos=? WHERE id=?",
            (nombre_corto(m["nombre"]), numero(m["minutos"], 1, 1440), uid),
        )
    else:
        if hmin(m["fin"]) <= hmin(m["inicio"]):
            raise ValueError("La clase debe terminar después de su inicio.")
        dia = DIAS.index(elegir(m["dia"], DIAS))
        fila = db.execute(
            "UPDATE bloques SET dia=?, inicio=?, fin=?, nombre=?, lugar=?, aviso=? WHERE id=?",
            (dia, m["inicio"], m["fin"], nombre_corto(m["nombre"]), texto_limpio(m["lugar"], 100), numero(m["aviso"], 0, 120), uid),
        )
    if not fila.rowcount:
        raise ValueError("Ese registro ya no existe. Actualiza la pantalla.")
    return "Cambios guardados."

# === rpg.py ===
"""Motor de gamificación RPG: XP, niveles, críticos x1.5, monedas, rachas, tienda y supervivencia."""

from datetime import date, datetime, timedelta
import base64
import json
import os
from pathlib import Path
import secrets
import time
from urllib.error import URLError
from urllib.request import Request, urlopen
from uuid import uuid4



def format_coins(n):
    """Formatea monedas con punto de millar estilo RPG (ej. 1.763)."""
    signo = "−" if n < 0 else ""
    return f"{signo}{abs(int(n)):,}".replace(",", ".")


def skill_rank(level):
    """Devuelve medalla y nombre de rango según nivel de habilidad."""
    if level >= 15:
        return ("Maestro", "#F472B6", "corona")
    if level >= 10:
        return ("Diamante", "#38BDF8", "estrella")
    if level >= 6:
        return ("Oro", "#FBBF24", "estrella")
    if level >= 4:
        return ("Plata", "#CBD5E1", "escudo")
    return ("Bronce", "#D97706", "escudo")


def racha_dias(dias, hoy):
    d = date.fromisoformat(hoy)
    if hoy not in dias:
        d -= timedelta(days=1)
    n = 0
    while d.isoformat() in dias:
        n += 1
        d -= timedelta(days=1)
    return n


def del_dia(db, d):
    filas = db.execute(
        """SELECT m.*, COALESCE(a.hecha,0) AS hecha, COALESCE(a.omitida,0) AS omitida,
                  COALESCE(r.animo_impacto, '') AS animo_impacto,
                  COALESCE(r.pixel_icon, hr.pixel_icon, 'estrella') AS pixel_icon
           FROM misiones m
           LEFT JOIN (
             SELECT mision, SUM(estado='Hecha') hecha, SUM(estado='Omitida') omitida
             FROM acciones WHERE fecha=? GROUP BY mision
           ) a ON a.mision=m.id
           LEFT JOIN misiones_rpg r ON r.mision_id=m.id
           LEFT JOIN habilidades_rpg hr ON hr.nombre=m.habilidad
           ORDER BY m.hora='', m.hora, m.rowid""",
        (d,),
    )
    horas = dict(db.execute("SELECT mision, hora FROM plan_dia WHERE fecha=?", (d,)))
    lista = [dict(r, hora=horas.get(r["id"], r["hora"])) for r in filas if corresponde(r, d)]
    return sorted(lista, key=lambda t: (not t["hora"], t["hora"]))


def pendiente(t):
    return not t["omitida"] and (not t["hecha"] or t["varias"])


def vencida(t):
    return bool(t["plazo"] and datetime.now().strftime("%H:%M") > t["plazo"])


def get_avatar_config(db):
    row = db.execute("SELECT * FROM avatar_rpg WHERE id=1").fetchone()
    if row:
        return dict(row)
    return dict(AVATAR_BASE)


def get_player_state(db, hoy=None):
    hoy = hoy or date.today().isoformat()
    est = db.execute("SELECT * FROM jugador_estado WHERE id=1").fetchone()
    xp_bonus = est["xp_bonus"] if est else 4677
    monedas_bonus = est["monedas_bonus"] if est else 1763
    vida = est["vida"] if est else 100
    energia = est["energia"] if est else 32
    corazones = est["corazones_supervivencia"] if est else 3
    ultimo_checkin = est["ultimo_checkin"] if est else ""
    racha_sup = est["racha_supervivencia"] if est else 0
    escudo_hasta = est["escudo_hasta"] if est else ""
    critico_hasta = est["critico_hasta"] if est else ""
    xp_boost_hasta = est["xp_boost_hasta"] if est else ""

    xp_acciones = 0
    monedas_acciones = 0
    skill_data = {}

    for a in db.execute(
        """SELECT a.*, m.habilidad, m.xp, m.monedas,
                  COALESCE(ar.bono_xp, 0) AS bono_xp,
                  COALESCE(ar.bono_monedas, 0) AS bono_monedas
           FROM acciones a
           JOIN misiones m ON m.id = a.mision
           LEFT JOIN acciones_rpg ar ON ar.accion_id = a.id
           ORDER BY a.fecha, a.rowid"""
    ):
        if a["estado"] == "Hecha":
            gain_xp = a["xp"] + a["bono_xp"]
            gain_coins = a["monedas"] + a["bono_monedas"]
            xp_acciones += gain_xp
            monedas_acciones += gain_coins
            sx, sdias = skill_data.setdefault(a["habilidad"], (0, set()))
            sdias.add(a["fecha"])
            skill_data[a["habilidad"]] = (sx + gain_xp, sdias)

    usados = db.execute(
        "SELECT COALESCE(SUM(coste),0) FROM canjes JOIN premios ON premios.id=canjes.premio"
    ).fetchone()[0]

    xp_total = xp_bonus + xp_acciones
    monedas = max(0, monedas_bonus + monedas_acciones - usados)
    nivel = 1 + xp_total // XP_PER_LEVEL
    xp_en_nivel = xp_total % XP_PER_LEVEL

    skills = []
    for row in db.execute(
        """SELECT h.nombre, h.icono,
                  COALESCE(hr.pixel_icon, 'estrella') AS pixel_icon,
                  COALESCE(hr.xp_offset, 0) AS xp_offset,
                  COALESCE(hr.racha_base, 0) AS racha_base,
                  COALESCE(hr.color, '#4ADE80') AS color
           FROM habilidades h
           LEFT JOIN habilidades_rpg hr ON hr.nombre = h.nombre
           ORDER BY h.nombre"""
    ):
        s_xp_act, s_dias = skill_data.get(row["nombre"], (0, set()))
        total_s_xp = row["xp_offset"] + s_xp_act
        s_lvl = 1 + total_s_xp // SKILL_XP_PER_LEVEL
        s_curr = total_s_xp % SKILL_XP_PER_LEVEL
        streak = row["racha_base"] + racha_dias(s_dias, hoy)
        medalla, medalla_color, medalla_icon = skill_rank(s_lvl)
        skills.append(
            {
                "nombre": row["nombre"],
                "icono_legacy": row["icono"],
                "pixel_icon": row["pixel_icon"],
                "xp_total": total_s_xp,
                "xp_actual": s_curr,
                "xp_siguiente": SKILL_XP_PER_LEVEL,
                "nivel": s_lvl,
                "racha": streak,
                "color": row["color"],
                "medalla": medalla,
                "medalla_color": medalla_color,
                "medalla_icon": medalla_icon,
            }
        )

    skills_sorted = sorted(skills, key=lambda s: (s["nivel"], s["xp_total"], s["racha"]), reverse=True)
    for idx, s in enumerate(skills_sorted, 1):
        s["rank_pos"] = idx

    return {
        "xp_total": xp_total,
        "nivel": nivel,
        "xp_actual": xp_en_nivel,
        "xp_siguiente": XP_PER_LEVEL,
        "monedas": monedas,
        "monedas_fmt": format_coins(monedas),
        "vida": max(0, min(100, vida)),
        "energia": max(0, min(100, energia)),
        "corazones": max(0, min(3, corazones)),
        "ultimo_checkin": ultimo_checkin,
        "checkin_hoy": ultimo_checkin == hoy,
        "racha_supervivencia": racha_sup,
        "escudo_activo": bool(escudo_hasta and escudo_hasta >= hoy),
        "critico_activo": bool(critico_hasta and critico_hasta >= hoy),
        "xp_boost_activo": bool(xp_boost_hasta and xp_boost_hasta >= hoy),
        "skills": skills_sorted,
        "top_skills": skills_sorted[:3],
    }


def complete_mission(db, mision_id, accion_id, estado, fecha_str, hoy):
    if fecha_valida(fecha_str) != hoy:
        raise ValueError("Abre las misiones de hoy para continuar.")
    if db.execute("SELECT 1 FROM acciones WHERE id=?", (accion_id,)).fetchone():
        return {"ok": True, "repetida": True, "mensaje": "Esta acción ya quedó guardada."}

    t = next((x for x in del_dia(db, hoy) if x["id"] == mision_id), None)
    if (
        not t
        or not pendiente(t)
        or (estado == "Omitida" and t["hecha"])
        or (estado == "Hecha" and vencida(t))
    ):
        raise ValueError("Revisa la fecha, la hora límite y el estado de esta misión.")

    antes = get_player_state(db, hoy)
    skill_antes = next((s for s in antes["skills"] if s["nombre"] == t["habilidad"]), None)
    skill_lvl_antes = skill_antes["nivel"] if skill_antes else 1

    insertar_juego(
        db,
        "acciones",
        {"id": accion_id, "mision": mision_id, "fecha": hoy, "estado": estado},
    )

    if estado == "Omitida":
        nueva_energia = max(0, antes["energia"] - 1)
        db.execute("UPDATE jugador_estado SET energia=? WHERE id=1", (nueva_energia,))
        return {
            "ok": True,
            "omitida": True,
            "critico": False,
            "xp_ganado": 0,
            "monedas_ganadas": 0,
            "delta_energia": -1,
            "delta_vida": 0,
            "level_up": False,
            "nuevo_nivel": antes["nivel"],
            "mensaje": "Misión omitida. −1 de energía.",
        }

    # Calcular probabilidad de golpe crítico x1.5 (base 20%, 45% si Amuleto Crítico activo)
    crit_chance = 45 if antes["critico_activo"] else 20
    es_critico = secrets.randbelow(100) < crit_chance

    mult = 1.5 if es_critico else 1.0
    if antes["xp_boost_activo"]:
        xp_total_ganado = max(1, round(t["xp"] * mult * 1.25))
    else:
        xp_total_ganado = max(1, round(t["xp"] * mult))
    monedas_totales = max(0, round(t["monedas"] * mult))

    bono_xp = xp_total_ganado - t["xp"]
    bono_monedas = monedas_totales - t["monedas"]

    db.execute(
        "INSERT OR REPLACE INTO acciones_rpg VALUES (?,?,?,?)",
        (accion_id, 1 if es_critico else 0, bono_xp, bono_monedas),
    )

    nueva_vida = max(0, min(100, antes["vida"] + t["vida"]))
    nueva_energia = max(0, min(100, antes["energia"] + t["energia"]))
    db.execute(
        "UPDATE jugador_estado SET vida=?, energia=? WHERE id=1",
        (nueva_vida, nueva_energia),
    )
    if not t["varias"]:
        dur_seg = max(60, int(t["minutos"]) * 60)
        prev_ses = db.execute("SELECT restante_seg, checkpoints_json FROM tarea_sesion WHERE mision_id=? AND fecha=?", (mision_id, hoy)).fetchone()
        rest = prev_ses["restante_seg"] if prev_ses else 0
        cp_j = prev_ses["checkpoints_json"] if prev_ses else "[]"
        db.execute(
            "INSERT OR REPLACE INTO tarea_sesion VALUES (?,?,?,?,?,?,?,1)",
            (mision_id, hoy, dur_seg, rest, "pausado", 0, cp_j),
        )

    despues = get_player_state(db, hoy)
    level_up = despues["nivel"] > antes["nivel"]
    skill_despues = next((s for s in despues["skills"] if s["nombre"] == t["habilidad"]), None)
    skill_level_up = bool(skill_despues and skill_despues["nivel"] > skill_lvl_antes)

    msg = f"+{xp_total_ganado} XP · +{monedas_totales} monedas"
    if es_critico:
        msg = "¡CRÍTICO! x1.5 · " + msg
    if level_up:
        msg += f" · ¡LEVEL UP! Nivel {despues['nivel']}"

    return {
        "ok": True,
        "critico": es_critico,
        "xp_ganado": xp_total_ganado,
        "monedas_ganadas": monedas_totales,
        "delta_energia": t["energia"],
        "delta_vida": t["vida"],
        "level_up": level_up,
        "nuevo_nivel": despues["nivel"],
        "skill_level_up": skill_level_up,
        "skill_nombre": t["habilidad"],
        "skill_nuevo_nivel": skill_despues["nivel"] if skill_despues else 1,
        "estado_actual": {
            "xp_actual": despues["xp_actual"],
            "xp_siguiente": despues["xp_siguiente"],
            "nivel": despues["nivel"],
            "monedas": despues["monedas"],
            "monedas_fmt": despues["monedas_fmt"],
            "vida": despues["vida"],
            "energia": despues["energia"],
        },
        "mensaje": msg,
    }


def complete_fate_task(db, destino_id, hoy):
    """Completa una tarea de La Tarea del Destino con bonificación extra de monedas."""
    row = db.execute("SELECT * FROM destino_tareas WHERE id=?", (destino_id,)).fetchone()
    if not row:
        raise ValueError("Tarea del destino no encontrada.")
    antes = get_player_state(db, hoy)
    es_critico = secrets.randbelow(100) < (45 if antes["critico_activo"] else 25)
    mult = 1.5 if es_critico else 1.0
    xp_gain = round(row["xp"] * mult)
    coins_gain = round((row["monedas"] + 15) * mult)  # +15 monedas bono del destino

    db.execute(
        "UPDATE jugador_estado SET xp_bonus=xp_bonus+?, monedas_bonus=monedas_bonus+?, energia=MIN(100, energia+5) WHERE id=1",
        (xp_gain, coins_gain),
    )
    db.execute(
        "UPDATE habilidades_rpg SET xp_offset=xp_offset+? WHERE nombre=?",
        (xp_gain, row["habilidad"]),
    )
    despues = get_player_state(db, hoy)
    return {
        "ok": True,
        "titulo": row["titulo"],
        "habilidad": row["habilidad"],
        "critico": es_critico,
        "xp_ganado": xp_gain,
        "monedas_ganadas": coins_gain,
        "delta_vida": 0,
        "delta_energia": 5,
        "level_up": despues["nivel"] > antes["nivel"],
        "nuevo_nivel": despues["nivel"],
        "estado_actual": {
            "xp_actual": despues["xp_actual"],
            "xp_siguiente": despues["xp_siguiente"],
            "nivel": despues["nivel"],
            "monedas": despues["monedas"],
            "monedas_fmt": despues["monedas_fmt"],
            "vida": despues["vida"],
            "energia": despues["energia"],
        },
        "mensaje": f"Destino cumplido: +{xp_gain} XP · +{coins_gain} monedas (incluye bono del destino).",
    }


def survival_checkin(db, hoy):
    """Registra el check-in de supervivencia diaria."""
    antes = get_player_state(db, hoy)
    if antes["checkin_hoy"]:
        return {"ok": True, "repetido": True, "mensaje": "Ya completaste el reto de supervivencia de hoy."}

    # Verificar si se perdió ayer sin escudo
    ayer = (date.fromisoformat(hoy) - timedelta(days=1)).isoformat()
    corazones = antes["corazones"]
    racha = antes["racha_supervivencia"]
    if antes["ultimo_checkin"] and antes["ultimo_checkin"] < ayer and not antes["escudo_activo"]:
        corazones = max(1, corazones - 1)
        racha = 1
    else:
        racha += 1

    xp_gain = 20
    coins_gain = 25
    hp_gain = 5
    nueva_vida = min(100, antes["vida"] + hp_gain)
    nueva_energia = min(100, antes["energia"] + 10)
    db.execute(
        """UPDATE jugador_estado
           SET xp_bonus=xp_bonus+?, monedas_bonus=monedas_bonus+?, vida=?, energia=?,
               corazones_supervivencia=?, ultimo_checkin=?, racha_supervivencia=?
           WHERE id=1""",
        (xp_gain, coins_gain, nueva_vida, nueva_energia, corazones, hoy, racha),
    )
    despues = get_player_state(db, hoy)
    return {
        "ok": True,
        "critico": False,
        "xp_ganado": xp_gain,
        "monedas_ganadas": coins_gain,
        "delta_vida": hp_gain,
        "delta_energia": 10,
        "level_up": despues["nivel"] > antes["nivel"],
        "nuevo_nivel": despues["nivel"],
        "mensaje": f"¡Reto diario superado! Racha de {racha} días · +{xp_gain} XP · +{coins_gain} monedas · +{hp_gain} HP.",
    }


def buy_shop_item(db, premio_id, canje_id, hoy):
    """Compra un artículo de la tienda (recompensa, poder o consumible)."""
    if db.execute("SELECT 1 FROM canjes WHERE id=?", (canje_id,)).fetchone():
        return "Tu compra ya está registrada."
    p = db.execute(
        """SELECT pr.*, COALESCE(pg.tipo, 'Recompensas') AS tipo,
                  COALESCE(pg.pixel_icon, 'cofre') AS pixel_icon,
                  COALESCE(pg.efecto_tipo, 'recompensa') AS efecto_tipo,
                  COALESCE(pg.efecto_valor, 0) AS efecto_valor
           FROM premios pr
           LEFT JOIN premios_rpg pg ON pg.premio_id = pr.id
           WHERE pr.id=?""",
        (premio_id,),
    ).fetchone()
    if not p:
        raise ValueError("El artículo no existe.")
    estado = get_player_state(db, hoy)
    if estado["monedas"] < p["coste"]:
        raise ValueError("Necesitas más monedas para adquirir esto.")

    insertar_juego(db, "canjes", {"id": canje_id, "premio": premio_id, "fecha": hoy})

    # Añadir al inventario si es consumible o poder (o guardar copia de recompensa usable)
    inv_existing = db.execute(
        "SELECT id, cantidad FROM inventario WHERE premio_id=?", (premio_id,)
    ).fetchone()
    if inv_existing:
        db.execute(
            "UPDATE inventario SET cantidad=cantidad+1, adquirido_fecha=? WHERE id=?",
            (hoy, inv_existing["id"]),
        )
    else:
        db.execute(
            "INSERT INTO inventario VALUES (?,?,?,?,?,?,?,?,?)",
            (
                str(uuid4()),
                premio_id,
                p["nombre"],
                p["tipo"],
                p["pixel_icon"],
                p["efecto_tipo"],
                p["efecto_valor"],
                1,
                hoy,
            ),
        )
    return f"¡Adquirido {p['nombre']}! Revisa Mi inventario para usarlo."


def use_inventory_item(db, inv_id, hoy):
    """Usa un objeto del inventario aplicando su efecto RPG."""
    item = db.execute("SELECT * FROM inventario WHERE id=?", (inv_id,)).fetchone()
    if not item or item["cantidad"] <= 0:
        raise ValueError("Ese objeto ya no está disponible en tu inventario.")

    estado = get_player_state(db, hoy)
    efecto = item["efecto_tipo"]
    val = item["efecto_valor"]
    manana = (date.fromisoformat(hoy) + timedelta(days=1)).isoformat()

    msg = f"Has disfrutado: {item['nombre']}."
    if efecto == "heal_hp":
        nueva_vida = min(100, estado["vida"] + val)
        db.execute("UPDATE jugador_estado SET vida=? WHERE id=1", (nueva_vida,))
        msg = f"+{val} HP restaurados. Salud actual: {nueva_vida}/100."
    elif efecto == "heal_energia":
        nueva_en = min(100, estado["energia"] + val)
        db.execute("UPDATE jugador_estado SET energia=? WHERE id=1", (nueva_en,))
        msg = f"+{val} ⚡ Energía recargada. Energía actual: {nueva_en}/100."
    elif efecto == "critico_boost":
        db.execute("UPDATE jugador_estado SET critico_hasta=? WHERE id=1", (manana,))
        msg = "¡Amuleto Crítico activado! Probabilidad aumentada de ¡CRÍTICO! x1.5."
    elif efecto == "escudo":
        db.execute("UPDATE jugador_estado SET escudo_hasta=? WHERE id=1", (manana,))
        msg = "¡Escudo de Racha activado! Tus rachas y corazones están protegidos."
    elif efecto == "xp_boost":
        db.execute("UPDATE jugador_estado SET xp_boost_hasta=? WHERE id=1", (manana,))
        msg = "¡Aura de Sabiduría activada! +25% XP en tus próximas misiones."
    elif efecto == "cofre":
        bonus_coins = 40 + secrets.randbelow(90)
        bonus_xp = 25 + secrets.randbelow(50)
        db.execute(
            "UPDATE jugador_estado SET xp_bonus=xp_bonus+?, monedas_bonus=monedas_bonus+? WHERE id=1",
            (bonus_xp, bonus_coins),
        )
        msg = f"¡Cofre abierto! Encontraste +{bonus_coins} monedas y +{bonus_xp} XP."

    if item["cantidad"] > 1:
        db.execute("UPDATE inventario SET cantidad=cantidad-1 WHERE id=?", (inv_id,))
    else:
        db.execute("DELETE FROM inventario WHERE id=?", (inv_id,))
    return msg


def planificar(db, hoy):
    """Encuentra el primer hueco libre del día y propone una tarea pendiente."""
    b = bloques_dia(db, hoy)
    now = datetime.now()
    minuto = now.hour * 60 + now.minute
    ocupados = [(hmin(r["inicio"]), hmin(r["fin"])) for r in b]
    lista = del_dia(db, hoy)
    ocupados += [(hmin(t["hora"]), hmin(t["hora"]) + t["minutos"]) for t in lista if t["hora"]]
    cursor = minuto
    tarea = next((t for t in lista if pendiente(t) and not vencida(t) and not t["hora"]), None)
    if not tarea:
        tarea = next((t for t in lista if pendiente(t) and not vencida(t)), None)
    dur = tarea["minutos"] if tarea else 25
    for inicio, fin in sorted(ocupados):
        if inicio >= cursor + dur:
            break
        if fin > cursor:
            cursor = fin
    desc = tarea["nombre"] if tarea else "ordenar tus pendientes"
    valido = cursor + dur <= 1440 and (not tarea or not tarea["plazo"] or cursor + dur <= hmin(tarea["plazo"]))
    plan = (
        f"Puedes dedicar {dur} min a {desc} a las {cursor // 60:02}:{cursor % 60:02}, según los bloques que registraste."
        if valido
        else "Hoy no encontré un hueco suficiente. Revisa la agenda de mañana."
    )
    siguiente = next((r for r in b if hmin(r["fin"]) > minuto), None)
    if siguiente:
        plan += f' Tu clase {siguiente["nombre"]} va de {siguiente["inicio"]} a {siguiente["fin"]} en {siguiente["lugar"] or "lugar por definir"}.'
    return plan, tarea, f"{cursor // 60:02}:{cursor % 60:02}" if valido else ""


# =====================================================================
# MOTOR DE EJECUCIÓN POR TAREA (TEMPORIZADOR, CHECKPOINTS, BITÁCORA, WISHLIST, IA)
# =====================================================================

def load_env_file():
    """Lee variables de entorno desde .env si existe junto al proyecto."""
    env_vars = dict(os.environ)
    for base in (Path(__file__).resolve().parent.parent, Path.cwd()):
        env_path = base / ".env"
        if env_path.is_file():
            for line in env_path.read_text(encoding="utf-8", errors="ignore").splitlines():
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                k, v = line.split("=", 1)
                env_vars.setdefault(k.strip(), v.strip().strip('"').strip("'"))
    return env_vars


def compute_checkpoints(minutos):
    """Divide la duración total en sub-bloques analíticos iguales (2 a 6 checkpoints)."""
    m = max(1, int(minutos))
    if m % 15 == 0 and 3 <= m // 15 <= 6:
        count = m // 15
    elif m % 10 == 0 and 3 <= m // 10 <= 5:
        count = m // 10
    elif m % 5 == 0 and 2 <= m // 5 <= 4:
        count = m // 5
    elif m >= 40:
        count = 4
    elif m >= 20:
        count = 3
    else:
        count = 2

    total_sec = m * 60
    blocks = []
    for i in range(count):
        end_sec = round((i + 1) * total_sec / count)
        start_sec = round(i * total_sec / count)
        dur_min = max(1, round((end_sec - start_sec) / 60))
        blocks.append(
            {
                "idx": i,
                "label": f"Hito {i + 1}",
                "dur_min": dur_min,
                "unlock_elapsed_sec": end_sec,
            }
        )
    return blocks


def default_wishlist_for_task(area, titulo):
    """Genera sugerencias iniciales contextuales si la tarea aún no tiene upgrades."""
    t_low = titulo.lower()
    if "matem" in t_low or "ecuacion" in t_low or area == "Académico":
        return [
            ("Libro de Álgebra / Cálculo de referencia", "Alta", 120),
            ("Tableta gráfica o cuaderno cuadriculado pro", "Media", 280),
            ("Auriculares con cancelación de ruido", "Alta", 320),
        ]
    if "gimnasio" in t_low or area == "Salud":
        return [
            ("Botella térmica deportiva 1L", "Alta", 65),
            ("Bandas de resistencia / Guantes", "Media", 95),
        ]
    if area == "Bienestar":
        return [
            ("Cojín ergonómico de meditación", "Media", 110),
            ("Lámpara de luz cálida sin parpadeo", "Baja", 140),
        ]
    return [
        ("Temporizador físico Pomodoro", "Media", 85),
        ("Kit de notas y organizador de escritorio", "Baja", 90),
    ]


def get_task_execution_bundle(db, t, hoy):
    """Obtiene sesión de temporizador, checkpoints, bitácora, wishlist y evidencia IA."""
    mid = t["id"]
    dur_seg = max(60, int(t["minutos"]) * 60)
    ses = db.execute("SELECT * FROM tarea_sesion WHERE mision_id=? AND fecha=?", (mid, hoy)).fetchone()
    if not ses:
        ses_dict = {
            "duracion_seg": dur_seg,
            "restante_seg": dur_seg,
            "estado": "pausado",
            "inicio_ts": 0,
            "checkpoints": [],
            "finalizada": bool(t["hecha"]) and not t["varias"],
        }
    else:
        rest = ses["restante_seg"]
        if ses["estado"] == "corriendo" and ses["inicio_ts"]:
            elapsed_since = max(0, int(time.time()) - int(ses["inicio_ts"]))
            rest = max(0, rest - elapsed_since)
        ses_dict = {
            "duracion_seg": ses["duracion_seg"],
            "restante_seg": rest,
            "estado": ses["estado"],
            "inicio_ts": ses["inicio_ts"],
            "checkpoints": json.loads(ses["checkpoints_json"] or "[]"),
            "finalizada": bool(ses["finalizada"]) or (bool(t["hecha"]) and not t["varias"]),
        }

    bit = db.execute("SELECT * FROM tarea_bitacora WHERE mision_id=? AND fecha=?", (mid, hoy)).fetchone()
    bit_dict = (
        {
            "experiencia": bit["experiencia"],
            "mejorar": bit["mejorar"],
            "recursos_tags": json.loads(bit["recursos_tags"] or "[]"),
            "recursos_texto": bit["recursos_texto"],
        }
        if bit
        else {"experiencia": "", "mejorar": "", "recursos_tags": [], "recursos_texto": ""}
    )

    wish = [
        dict(r)
        for r in db.execute(
            "SELECT * FROM tarea_wishlist WHERE mision_id=? ORDER BY adquirido ASC, rowid DESC",
            (mid,),
        ).fetchall()
    ]
    if not wish:
        sug = default_wishlist_for_task(t["area"], t["nombre"])
        for tit, prio, cost in sug:
            wid = str(uuid4())
            db.execute(
                "INSERT OR IGNORE INTO tarea_wishlist VALUES (?,?,?,?,?,?,?)",
                (wid, mid, tit, prio, cost, 0, "Sistema"),
            )
            wish.append(
                {
                    "id": wid,
                    "mision_id": mid,
                    "titulo": tit,
                    "prioridad": prio,
                    "coste_monedas": cost,
                    "adquirido": 0,
                    "origen": "Sistema",
                }
            )

    ev = db.execute("SELECT * FROM tarea_evidencia WHERE mision_id=? AND fecha=?", (mid, hoy)).fetchone()
    ev_dict = (
        {
            "texto_evidencia": ev["texto_evidencia"],
            "enlace": ev["enlace"],
            "imagen_b64": ev["imagen_b64"],
            "ai_estado": ev["ai_estado"],
            "ai_evaluacion": ev["ai_evaluacion"],
            "ai_mejoras": json.loads(ev["ai_mejoras_json"] or "[]"),
            "bono_otorgado": bool(ev["bono_otorgado"]),
        }
        if ev
        else {
            "texto_evidencia": "",
            "enlace": "",
            "imagen_b64": "",
            "ai_estado": "",
            "ai_evaluacion": "",
            "ai_mejoras": [],
            "bono_otorgado": False,
        }
    )

    return {
        "sesion": ses_dict,
        "checkpoints_meta": compute_checkpoints(t["minutos"]),
        "bitacora": bit_dict,
        "wishlist": wish,
        "evidencia": ev_dict,
    }


def save_task_timer(db, mision_id, duracion_seg, restante_seg, estado, hoy):
    dur = numero(duracion_seg, 60, 86400)
    rest = numero(restante_seg, 0, dur)
    est = elegir(estado, ("corriendo", "pausado", "reiniciado"))
    now_ts = int(time.time()) if est == "corriendo" else 0
    if est == "reiniciado":
        rest = dur
        est = "pausado"
    prev = db.execute("SELECT checkpoints_json, finalizada FROM tarea_sesion WHERE mision_id=? AND fecha=?", (mision_id, hoy)).fetchone()
    cp_json = prev["checkpoints_json"] if prev else "[]"
    fin = prev["finalizada"] if prev else 0
    db.execute(
        "INSERT OR REPLACE INTO tarea_sesion VALUES (?,?,?,?,?,?,?,?)",
        (mision_id, hoy, dur, rest, est, now_ts, cp_json, fin),
    )
    return {"ok": True, "restante_seg": rest, "estado": est, "inicio_ts": now_ts}


def claim_checkpoint(db, mision_id, cp_idx, elapsed_seg, hoy):
    t = db.execute("SELECT * FROM misiones WHERE id=?", (mision_id,)).fetchone()
    if not t:
        raise ValueError("Misión no encontrada.")
    cps = compute_checkpoints(t["minutos"])
    idx = numero(cp_idx, 0, len(cps) - 1)
    elapsed = numero(elapsed_seg, 0, 86400)
    req_sec = cps[idx]["unlock_elapsed_sec"]
    if elapsed < req_sec:
        raise ValueError("Este hito aún está bloqueado; espera a que el temporizador alcance su marca.")

    dur_seg = max(60, int(t["minutos"]) * 60)
    rest = max(0, dur_seg - elapsed)
    ses = db.execute("SELECT checkpoints_json, finalizada, estado FROM tarea_sesion WHERE mision_id=? AND fecha=?", (mision_id, hoy)).fetchone()
    marked = json.loads(ses["checkpoints_json"]) if ses else []
    if idx in marked:
        return {"ok": True, "repetido": True, "checkpoints": marked, "mensaje": "Checkpoint ya reclamado."}

    marked.append(idx)
    marked = sorted(set(marked))
    fin = ses["finalizada"] if ses else 0
    est = ses["estado"] if ses else "pausado"
    now_ts = int(time.time()) if est == "corriendo" else 0
    db.execute(
        "INSERT OR REPLACE INTO tarea_sesion VALUES (?,?,?,?,?,?,?,?)",
        (mision_id, hoy, dur_seg, rest, est, now_ts, json.dumps(marked), fin),
    )

    # Micro-recompensa de enfoque (+2 XP, +2 Monedas)
    db.execute("UPDATE jugador_estado SET xp_bonus=xp_bonus+2, monedas_bonus=monedas_bonus+2 WHERE id=1")
    st = get_player_state(db, hoy)
    return {
        "ok": True,
        "checkpoints": marked,
        "xp_ganado": 2,
        "monedas_ganadas": 2,
        "estado_actual": {
            "xp_actual": st["xp_actual"],
            "xp_siguiente": st["xp_siguiente"],
            "nivel": st["nivel"],
            "monedas": st["monedas"],
            "monedas_fmt": st["monedas_fmt"],
            "vida": st["vida"],
            "energia": st["energia"],
        },
        "mensaje": f"✓ {cps[idx]['label']} completado (+2 XP · +2 Monedas)",
    }


def save_task_bitacora(db, mision_id, experiencia, mejorar, tags_json, recursos_texto, hoy):
    exp = texto_limpio(experiencia, 2000)
    mej = texto_limpio(mejorar, 2000)
    rec = texto_limpio(recursos_texto, 500)
    tags = json.loads(tags_json or "[]")
    if not isinstance(tags, list):
        tags = []
    tags_clean = [texto_limpio(str(x), 40) for x in tags[:15] if str(x).strip()]
    db.execute(
        "INSERT OR REPLACE INTO tarea_bitacora VALUES (?,?,?,?,?,?,?)",
        (mision_id, hoy, exp, mej, json.dumps(tags_clean, ensure_ascii=False), rec, datetime.now().isoformat(timespec="seconds")),
    )
    return {"ok": True, "mensaje": "Bitácora de retrospectiva guardada."}


def add_wishlist_item(db, mision_id, titulo, prioridad, coste):
    tit = nombre_corto(titulo)
    prio = elegir(prioridad, ("Alta", "Media", "Baja"))
    c = numero(coste, 1, 99999)
    wid = str(uuid4())
    db.execute(
        "INSERT INTO tarea_wishlist VALUES (?,?,?,?,?,?,?)",
        (wid, mision_id, tit, prio, c, 0, "Usuario"),
    )
    return {"ok": True, "item": {"id": wid, "titulo": tit, "prioridad": prio, "coste_monedas": c, "adquirido": 0}}


def send_wishlist_to_shop(db, wish_id):
    w = db.execute("SELECT * FROM tarea_wishlist WHERE id=?", (wish_id,)).fetchone()
    if not w:
        raise ValueError("Recurso no encontrado.")
    pid = str(uuid4())
    db.execute("INSERT OR IGNORE INTO premios VALUES (?,?,?)", (pid, w["titulo"][:64], w["coste_monedas"]))
    db.execute(
        "INSERT OR IGNORE INTO premios_rpg VALUES (?,?,?,?,?,?)",
        (pid, "Recompensas", "cofre", f"Upgrade de productividad (Prioridad {w['prioridad']}).", "recompensa", 0),
    )
    db.execute("UPDATE tarea_wishlist SET adquirido=1 WHERE id=?", (wish_id,))
    return {"ok": True, "mensaje": f"'{w['titulo']}' enviado a tu Tienda RPG."}


def _simulated_ai_review(titulo, texto_ev, enlace, has_img):
    """Evaluador inteligente contextual cuando no hay API Key configurada."""
    contenido_len = len(texto_ev.strip()) + (40 if enlace.strip() else 0) + (80 if has_img else 0)
    if contenido_len < 15:
        return {
            "estado": "❌ Requiere corrección",
            "evaluacion": f"La evidencia para '{titulo}' es demasiado breve o está vacía. Sube una foto de tus apuntes/resultados o detalla qué resolviste.",
            "mejoras": [
                "Adjunta una captura o fotografía legible del trabajo realizado.",
                "Describe brevemente al menos 2 conceptos o ejercicios practicados.",
                "Incluye un enlace o notas con las dudas que surgieron.",
            ],
        }
    if contenido_len < 60 and not has_img:
        return {
            "estado": "⚠️ Parcial",
            "evaluacion": f"Se registra avance inicial en '{titulo}', pero la evidencia textual es corta para validar profundidad completa.",
            "mejoras": [
                "Añade una foto de tus ejercicios paso a paso para verificar procedimientos.",
                "Anota el resultado final o conclusión clave del bloque de estudio.",
                "Registra en tu bitácora qué punto te tomó más tiempo.",
            ],
        }
    return {
        "estado": "✅ Aprobado",
        "evaluacion": (
            f"¡Excelente trabajo en '{titulo}'! La evidencia {'visual y textual ' if has_img else 'documentada '}"
            f"demuestra ejecución consistente, enfoque en el bloque programado y claridad en los avances presentados."
        ),
        "mejoras": [
            "Realiza un repaso activo de 5 minutos dentro de 24 horas para consolidar la retención.",
            "Documenta en tu bitácora el error más común que detectaste para no repetirlo.",
            "Aumenta ligeramente la dificultad de los ejercicios en tu próxima sesión.",
        ],
    }


def _call_multimodal_ai(titulo, texto_ev, enlace, img_b64, env_vars):
    """Llama a Gemini o OpenAI si hay clave configurada en .env o entorno."""

    prompt = (
        f"Eres un Tutor Académico y Coach RPG exigente pero motivador. "
        f"Analiza la evidencia subida para la tarea: '{titulo}'. "
        f"Texto del estudiante: '{texto_ev}'. Enlace: '{enlace}'. "
        f"Responde EXCLUSIVAMENTE en JSON válido con esta estructura exacta: "
        f'{{"estado": "✅ Aprobado" | "⚠️ Parcial" | "❌ Requiere corrección", '
        f'"evaluacion": "retroalimentación directa de qué tal está en 2-3 frases", '
        f'"mejoras": ["consejo específico 1", "consejo específico 2", "consejo específico 3"]}}.'
    )

    gemini_key = env_vars.get("GEMINI_API_KEY", "").strip()
    openai_key = (CLAVE_SESION or env_vars.get("OPENAI_API_KEY", "")).strip()

    if gemini_key:
        parts = [{"text": prompt}]
        if img_b64:
            parts.append({"inline_data": {"mime_type": "image/jpeg", "data": img_b64}})
        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={gemini_key}"
        req = Request(
            url,
            json.dumps({"contents": [{"parts": parts}]}).encode(),
            {"Content-Type": "application/json"},
        )
        with urlopen(req, timeout=30) as res:
            data = json.load(res)
        raw_txt = data["candidates"][0]["content"]["parts"][0]["text"]
        clean = raw_txt.strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()
        return json.loads(clean)

    if openai_key:
        content = [{"type": "input_text", "text": prompt}]
        if img_b64:
            content.append({"type": "input_image", "image_url": "data:image/jpeg;base64," + img_b64})
        payload = {
            "model": env_vars.get("MI_RITMO_MODELO", "gpt-4.1-mini"),
            "store": False,
            "max_output_tokens": 800,
            "input": [{"role": "user", "content": content}],
        }
        req = Request(
            "https://api.openai.com/v1/responses",
            json.dumps(payload).encode(),
            {"Authorization": "Bearer " + openai_key, "Content-Type": "application/json"},
        )
        with urlopen(req, timeout=30) as res:
            obj = json.load(res)
        out = "\n".join(
            v.get("text", "")
            for item in obj.get("output", [])
            for v in item.get("content", [])
            if v.get("type") == "output_text"
        ).strip()
        clean = out.removeprefix("```json").removeprefix("```").removesuffix("```").strip()
        return json.loads(clean)

    return None


def verify_task_evidence_ai(db, mision_id, texto_ev, enlace, img_b64, hoy):
    """Guarda evidencia y ejecuta verificación con Tutor IA multimodal o modo simulado."""
    t = db.execute("SELECT * FROM misiones WHERE id=?", (mision_id,)).fetchone()
    if not t:
        raise ValueError("Tarea no encontrada.")
    txt = texto_limpio(texto_ev, 3000)
    link = texto_limpio(enlace, 500)
    b64 = img_b64.strip()
    if b64:
        raw = base64.b64decode(b64, validate=True)
        if len(raw) > 3 * 1024 * 1024:
            raise ValueError("La imagen supera los 3 MB.")

    prev = db.execute("SELECT bono_otorgado FROM tarea_evidencia WHERE mision_id=? AND fecha=?", (mision_id, hoy)).fetchone()
    bono_ya = bool(prev and prev["bono_otorgado"])

    ai_res = None
    modo = "Tutor IA en vivo"
    try:
        ai_res = _call_multimodal_ai(t["nombre"], txt, link, b64, load_env_file())
    except (URLError, TimeoutError, OSError, KeyError, ValueError, json.JSONDecodeError):
        ai_res = None

    if not ai_res:
        modo = "Tutor IA (Análisis local)"
        ai_res = _simulated_ai_review(t["nombre"], txt, link, bool(b64))

    estado = ai_res.get("estado", "⚠️ Parcial")
    if estado not in ("✅ Aprobado", "⚠️ Parcial", "❌ Requiere corrección"):
        estado = "⚠️ Parcial"
    evaluacion = str(ai_res.get("evaluacion", ""))[:1200]
    mejoras = [str(x)[:250] for x in ai_res.get("mejoras", [])[:3]]

    bono_nuevo = False
    if estado == "✅ Aprobado" and not bono_ya:
        bono_nuevo = True
        bono_ya = True
        db.execute("UPDATE jugador_estado SET xp_bonus=xp_bonus+15, monedas_bonus=monedas_bonus+10 WHERE id=1")

    db.execute(
        "INSERT OR REPLACE INTO tarea_evidencia VALUES (?,?,?,?,?,?,?,?,?)",
        (mision_id, hoy, txt, link, b64, estado, evaluacion, json.dumps(mejoras, ensure_ascii=False), 1 if bono_ya else 0),
    )
    st = get_player_state(db, hoy)
    return {
        "ok": True,
        "modo": modo,
        "ai_estado": estado,
        "ai_evaluacion": evaluacion,
        "ai_mejoras": mejoras,
        "bono_otorgado": bono_nuevo,
        "estado_actual": {
            "xp_actual": st["xp_actual"],
            "xp_siguiente": st["xp_siguiente"],
            "nivel": st["nivel"],
            "monedas": st["monedas"],
            "monedas_fmt": st["monedas_fmt"],
            "vida": st["vida"],
            "energia": st["energia"],
        },
    }

# === layout.py ===
"""Shell principal, barra superior, navegación inferior de 5 pestañas y modales globales."""

from html import escape
import json



def e(val):
    return escape(str(val), quote=True)


def form_html(ruta, campos, boton, cls="btn-primary", extra=""):
    return (
        f'<form method="post" action="{ruta}" {extra}>'
        f'<input type="hidden" name="token" value="{TOKEN}">'
        f'{campos}<button class="{cls}">{boton}</button></form>'
    )


def rpg_bar(label, current, maximum, bar_cls="xp", icon_name=None):
    pct = 0 if maximum <= 0 else min(100, round(100 * current / maximum))
    icon = pixel_svg(icon_name, 16) if icon_name else ""
    return (
        f'<div class="rpg-bar-wrap">'
        f'<div class="rpg-bar-head"><span class="rpg-bar-label">{icon}{e(label)}</span>'
        f'<span>{current} / {maximum}</span></div>'
        f'<div class="rpg-track"><div class="rpg-fill {bar_cls}" style="width:{pct}%"></div></div>'
        f'</div>'
    )


def destino_modal_html(db):
    """Modal de La Tarea del Destino: marco de madera y gemas RPG con cuadrícula 3x3."""
    items = [dict(r) for r in db.execute("SELECT * FROM destino_tareas LIMIT 9").fetchall()]
    cells = []
    for i, it in enumerate(items):
        cells.append(
            f'<div class="fate-cell" data-idx="{i}" data-id="{e(it["id"])}" '
            f'data-title="{e(it["titulo"])}" data-skill="{e(it["habilidad"])}" '
            f'data-xp="{it["xp"]}" data-coins="{it["monedas"]}" data-dur="{it["duracion"]}">'
            f'{pixel_svg(it["pixel_icon"], 28)}'
            f'<span>{e(it["titulo"])}</span>'
            f'<small style="color:#FDE68A">+{it["monedas"]+15} {pixel_svg("moneda", 12)}</small>'
            f'</div>'
        )
    return f"""
<div class="modal-backdrop" id="fateModal" role="dialog" aria-modal="true" aria-labelledby="fateTitle">
  <div class="modal-box rpg-wood-frame" style="padding:24px;max-width:520px">
    <span class="rpg-gem tl"></span><span class="rpg-gem tr"></span>
    <span class="rpg-gem bl"></span><span class="rpg-gem br"></span>
    <button type="button" class="close-x" onclick="closeModal('fateModal')" aria-label="Cerrar">✕</button>
    <div style="text-align:center;margin-bottom:8px">
      <div style="display:inline-flex;align-items:center;gap:8px;font-size:1.25rem;font-weight:900;color:#FDE68A" id="fateTitle">
        {pixel_svg("dado", 26)} La Tarea del Destino
      </div>
      <p style="font-size:0.84rem;color:#FDE68A;opacity:0.9;margin:4px 0 0">
        Vence la parálisis por análisis: la ruleta elige 1 misión al azar y otorga +15 monedas extra.
      </p>
    </div>
    <div class="fate-grid" id="fateGrid">{"".join(cells)}</div>
    <div id="fateResult" style="display:none;background:rgba(0,0,0,0.35);border:1px solid #FACC15;border-radius:14px;padding:12px;margin-bottom:12px;text-align:center">
      <div style="font-weight:800;color:#FACC15;font-size:1rem" id="fateChosenName"></div>
      <div style="font-size:0.82rem;color:#FEF3C7;margin-top:3px" id="fateChosenInfo"></div>
    </div>
    <div style="display:flex;gap:10px;justify-content:center;flex-wrap:wrap">
      <button type="button" class="btn" id="spinFateBtn" onclick="spinFate()" style="background:#FACC15;color:#2A180B">
        {pixel_svg("dado", 18)} ¡Girar Destino!
      </button>
      <button type="button" class="btn" id="completeFateBtn" style="display:none;background:#4ADE80;color:#062114" onclick="completeFateChosen('{TOKEN}')">
        ✓ Completar (+Bono Monedas)
      </button>
    </div>
  </div>
</div>"""


def settings_modal_html(tema_actual):
    """Modal de Ajustes con selector dinámico de los 4 temas y accesos a módulos."""
    cards = []
    for nombre, info in TEMAS.items():
        dots = "".join(f'<span style="background:{c}"></span>' for c in info["preview"])
        active = "active" if nombre == tema_actual else ""
        cards.append(
            f'<button type="button" class="theme-option {active}" data-theme-pick="{e(nombre)}" '
            f'onclick="setThemeLive(\'{e(nombre)}\', \'{TOKEN}\')">'
            f'<div class="theme-dots">{dots}</div>'
            f'<strong>{e(nombre)}</strong><br><small>{e(info["desc"])}</small>'
            f'</button>'
        )
    return f"""
<div class="modal-backdrop" id="settingsModal" role="dialog" aria-modal="true" aria-labelledby="settingsTitle">
  <div class="modal-box">
    <button type="button" class="close-x" onclick="closeModal('settingsModal')" aria-label="Cerrar">✕</button>
    <h2 id="settingsTitle">⚙ Ajustes y Temas</h2>
    <p class="hint">Selecciona el tema visual global de Mi Ritmo RPG:</p>
    <div class="theme-grid">{"".join(cards)}</div>
    <hr style="border:0;border-top:1px solid var(--line);margin:16px 0">
    <h3>🔔 Notificaciones y Alertas RPG</h3>
    <p class="hint">Recibe avisos en tu PC o celular cuando empiece una misión, termine tu temporizador o se acerque una clase.</p>
    <div class="chips" style="margin-top:8px">
      <button type="button" class="btn btn-primary btn-sm" onclick="enableRpgNotifications()">🔔 Activar notificaciones</button>
      <button type="button" class="btn soft btn-sm" onclick="testRpgNotification()">🔊 Probar alerta</button>
    </div>
    <hr style="border:0;border-top:1px solid var(--line);margin:16px 0">
    <h3>📱 Instalar en Android / iPhone y Descargar</h3>
    <p class="hint"><strong>Android (Chrome):</strong> menú ⋮ → <em>Instalar aplicación</em>.<br>
    <strong>iPhone (Safari):</strong> botón Compartir ⬆️ → <em>Añadir a pantalla de inicio</em>.</p>
    <div class="chips" style="margin-top:8px">
      <a class="btn soft btn-sm" href="/descargar-py">⬇ Descargar mi_ritmo.py</a>
    </div>
    <hr style="border:0;border-top:1px solid var(--line);margin:16px 0">
    <h3>Herramientas y Módulos del Universo</h3>
    <div class="chips" style="margin-top:8px">
      <a class="chip" href="/operaciones">💰 Finanzas</a>
      <a class="chip" href="/diario">📖 Diario</a>
      <a class="chip" href="/ahorro">🐷 Ahorro</a>
      <a class="chip" href="/descanso">🌙 Sueño</a>
      <a class="chip" href="/cuidados">📷 Rutinas</a>
      <a class="chip" href="/horario">🗓️ Horario</a>
      <a class="chip" href="/tutor">✦ Tutor IA</a>
      <a class="chip" href="/mes">📊 Mi Mes</a>
      <a class="chip" href="/copias">💾 Copias JSON</a>
    </div>
  </div>
</div>"""


def level_up_modal_html():
    return f"""
<div class="modal-backdrop" id="levelUpModal" role="dialog" aria-modal="true">
  <div class="modal-box levelup-box">
    <button type="button" class="close-x" onclick="closeModal('levelUpModal')" aria-label="Cerrar">✕</button>
    <div style="margin:6px auto">{pixel_svg("corona", 54)}</div>
    <div class="levelup-title">LEVEL UP!</div>
    <p id="levelUpText" style="font-size:1.05rem;font-weight:700;margin:8px 0 14px"></p>
    <button type="button" class="btn" onclick="closeModal('levelUpModal')">¡Seguir avanzando!</button>
  </div>
</div>"""


GLOBAL_JS = r"""
<script>
function openModal(id){ const m=document.getElementById(id); if(m) m.classList.add('open'); }
function closeModal(id){ const m=document.getElementById(id); if(m) m.classList.remove('open'); }
document.addEventListener('click', ev => {
  if(ev.target.classList && ev.target.classList.contains('modal-backdrop')) ev.target.classList.remove('open');
});

function showRpgToast(html){
  const layer = document.getElementById('toastLayer');
  if(!layer) return;
  const el = document.createElement('div');
  el.className = 'rpg-toast';
  el.innerHTML = html;
  layer.appendChild(el);
  setTimeout(()=>{ el.style.opacity='0'; el.style.transform='translateY(-8px)'; el.style.transition='all .28s'; }, 2700);
  setTimeout(()=>el.remove(), 3050);
}

async function setThemeLive(themeName, token){
  document.documentElement.setAttribute('data-theme', themeName);
  document.body.setAttribute('data-theme', themeName);
  try { localStorage.setItem('mi_ritmo_theme', themeName); } catch {}
  document.querySelectorAll('[data-theme-pick]').forEach(btn => {
    btn.classList.toggle('active', btn.dataset.themePick === themeName);
  });
  const body = new URLSearchParams({token, tema: themeName});
  try {
    await fetch('/api/tema', {method:'POST', body});
    showRpgToast('Tema cambiado a <strong>'+themeName+'</strong>');
  } catch {}
}

function updateTopHud(est){
  if(!est) return;
  const c = document.getElementById('hudCoins'); if(c) c.textContent = est.monedas_fmt;
  const l = document.getElementById('hudLevel'); if(l) l.textContent = 'Nv.'+est.nivel;
  const hp = document.getElementById('hudHp'); if(hp) hp.textContent = est.vida;
  const en = document.getElementById('hudEn'); if(en) en.textContent = est.energia;
  const xpTxt = document.getElementById('dashXpText');
  if(xpTxt) xpTxt.textContent = est.xp_actual + ' / ' + est.xp_siguiente;
  const xpBar = document.getElementById('dashXpBar');
  if(xpBar) xpBar.style.width = Math.min(100, Math.round(100*est.xp_actual/est.xp_siguiente))+'%';
  const hpTxt = document.getElementById('dashHpText'); if(hpTxt) hpTxt.textContent = est.vida + ' / 100';
  const hpBar = document.getElementById('dashHpBar'); if(hpBar) hpBar.style.width = est.vida+'%';
  const enTxt = document.getElementById('dashEnText'); if(enTxt) enTxt.textContent = est.energia + ' / 100';
  const enBar = document.getElementById('dashEnBar'); if(enBar) enBar.style.width = est.energia+'%';
  const dlvl = document.getElementById('dashLevel'); if(dlvl) dlvl.textContent = 'Nivel '+est.nivel;
}

function celebrateLevelUp(lvl, extraText){
  const txt = document.getElementById('levelUpText');
  if(txt) txt.textContent = '¡Alcanzaste el Nivel ' + lvl + '!' + (extraText ? ' ' + extraText : '');
  openModal('levelUpModal');
}

async function completeTaskAjax(btn, misionId, hoy, token){
  btn.disabled = true;
  const accionId = (crypto.randomUUID ? crypto.randomUUID() : String(Date.now())+'-0000-4000-8000-000000000000');
  const body = new URLSearchParams({token, id: accionId, mision: misionId, fecha: hoy, estado: 'Hecha'});
  try {
    const res = await fetch('/api/resolver', {method:'POST', body});
    const data = await res.json();
    if(!res.ok || !data.ok){
      showRpgToast(data.mensaje || 'No se pudo completar');
      btn.disabled = false;
      return;
    }
    const card = btn.closest('.task-card');
    if(card){
      btn.classList.add('checked');
      btn.textContent = '✓';
      if(card.dataset.varias !== '1') card.classList.add('done');
      else btn.disabled = false;
    }
    let parts = [];
    if(data.critico) parts.push('<span class="crit-badge">¡CRÍTICO! x1.5</span>');
    parts.push('<span>+'+data.xp_ganado+' XP</span>');
    if(data.monedas_ganadas) parts.push('<span style="color:var(--gold)">+'+data.monedas_ganadas+' Monedas</span>');
    if(data.delta_vida) parts.push('<span style="color:var(--hp-bar)">'+(data.delta_vida>0?'+':'')+data.delta_vida+' HP</span>');
    if(data.delta_energia) parts.push('<span style="color:var(--en-bar)">'+(data.delta_energia>0?'+':'')+data.delta_energia+' ⚡</span>');
    showRpgToast(parts.join(' · '));
    updateTopHud(data.estado_actual);
    if(data.level_up){
      celebrateLevelUp(data.nuevo_nivel, data.skill_level_up ? data.skill_nombre+' subió a Nivel '+data.skill_nuevo_nivel+'.' : '');
    } else if(data.skill_level_up){
      showRpgToast('⭐ ¡<strong>'+data.skill_nombre+'</strong> alcanzó el Nivel '+data.skill_nuevo_nivel+'!');
    }
  } catch {
    btn.disabled = false;
  }
}

async function checkinSurvivalAjax(btn, token){
  btn.disabled = true;
  try {
    const res = await fetch('/api/supervivencia', {method:'POST', body: new URLSearchParams({token})});
    const data = await res.json();
    if(data.ok){
      btn.textContent = '✓ Reto de hoy superado';
      showRpgToast('🔥 ' + data.mensaje);
      if(data.level_up) celebrateLevelUp(data.nuevo_nivel, '');
    } else {
      btn.disabled = false;
    }
  } catch { btn.disabled = false; }
}

let chosenFateId = null;
function spinFate(){
  const cells = [...document.querySelectorAll('#fateGrid .fate-cell')];
  if(!cells.length) return;
  const spinBtn = document.getElementById('spinFateBtn');
  const compBtn = document.getElementById('completeFateBtn');
  const resBox = document.getElementById('fateResult');
  spinBtn.disabled = true;
  compBtn.style.display = 'none';
  resBox.style.display = 'none';
  let steps = 16 + Math.floor(Math.random()*9);
  let cur = 0;
  const target = Math.floor(Math.random()*cells.length);
  function tick(){
    cells.forEach(c => c.classList.remove('active'));
    const idx = steps > 1 ? (cur % cells.length) : target;
    cells[idx].classList.add('active');
    cur++;
    steps--;
    if(steps > 0){
      setTimeout(tick, 65 + (24 - Math.min(24, steps))*8);
    } else {
      const pick = cells[target];
      chosenFateId = pick.dataset.id;
      document.getElementById('fateChosenName').textContent = '⚔️ ' + pick.dataset.title;
      document.getElementById('fateChosenInfo').textContent =
        pick.dataset.skill + ' · ' + pick.dataset.dur + ' min · +' + pick.dataset.xp + ' XP · +' + (Number(pick.dataset.coins)+15) + ' Monedas (con bono)';
      resBox.style.display = 'block';
      compBtn.style.display = 'inline-flex';
      spinBtn.disabled = false;
    }
  }
  tick();
}

async function completeFateChosen(token){
  if(!chosenFateId) return;
  const btn = document.getElementById('completeFateBtn');
  btn.disabled = true;
  try {
    const res = await fetch('/api/destino', {method:'POST', body: new URLSearchParams({token, destino_id: chosenFateId})});
    const data = await res.json();
    if(data.ok){
      closeModal('fateModal');
      let badge = data.critico ? '<span class="crit-badge">¡CRÍTICO! x1.5</span> ' : '';
      showRpgToast(badge + data.mensaje);
      updateTopHud(data.estado_actual);
      if(data.level_up) celebrateLevelUp(data.nuevo_nivel, '');
    }
  } finally { btn.disabled = false; }
}

function playRpgChime(){
  try {
    const ctx = new (window.AudioContext || window.webkitAudioContext)();
    [523.25, 659.25, 783.99].forEach((freq, i) => {
      const osc = ctx.createOscillator(), g = ctx.createGain();
      osc.type = 'square'; osc.frequency.value = freq;
      g.gain.setValueAtTime(0.05, ctx.currentTime + i*0.09);
      g.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + i*0.09 + 0.16);
      osc.connect(g); g.connect(ctx.destination);
      osc.start(ctx.currentTime + i*0.09); osc.stop(ctx.currentTime + i*0.09 + 0.17);
    });
  } catch {}
}

async function enableRpgNotifications(){
  if(!('Notification' in window)){
    showRpgToast('Tu navegador no soporta notificaciones nativas.');
    return;
  }
  const perm = await Notification.requestPermission();
  if(perm === 'granted'){
    localStorage.setItem('mr_notif', '1');
    sendRpgNotification('⚔️ Mi Ritmo RPG', 'Notificaciones activadas. ¡Listo para tus misiones!');
    showRpgToast('🔔 Notificaciones activadas');
  } else {
    showRpgToast('Permiso de notificaciones denegado en el navegador.');
  }
}

function sendRpgNotification(title, body){
  playRpgChime();
  showRpgToast('🔔 <strong>'+title+'</strong> · '+body);
  if('Notification' in window && Notification.permission === 'granted'){
    try { new Notification(title, { body, icon: '/icon-192.png' }); } catch {}
  }
}

function testRpgNotification(){
  if('Notification' in window && Notification.permission === 'default'){
    enableRpgNotifications();
  } else {
    sendRpgNotification('🛡️ Recordatorio de Misión', 'Es momento de avanzar un bloque de enfoque en Mi Ritmo RPG.');
  }
}

async function pollAvisos(){
  try {
    const r = await fetch('/avisos.json');
    if(!r.ok) return;
    for(const a of await r.json()){
      const k = 'mr-aviso-' + a.id;
      if(sessionStorage.getItem(k)) continue;
      sessionStorage.setItem(k, '1');
      sendRpgNotification('⏰ Recordatorio · Mi Ritmo', a.texto);
    }
  } catch {}
}
pollAvisos();
setInterval(pollAvisos, 30000);

if('serviceWorker' in navigator){
  navigator.serviceWorker.register('/sw.js').catch(()=>{});
}
</script>
"""


def render_page(ruta, titulo, cuerpo, state, avatar_cfg, db, aviso="", extra_js=""):
    tema = avatar_cfg.get("tema", "Bosque Oscuro")
    # 5 pestañas fijas obligatorias en Bottom Navigation Bar
    nav_items = [
        ("/", "estrella", "Tareas"),
        ("/habilidades", "espada", "Habilidades"),
        ("/tienda", "cofre", "Tienda"),
        ("/planificador", "reloj", "Planificador"),
        ("/perfil", "corona", "Perfil"),
    ]
    grupo = {
        "/": "/",
        "/misiones": "/",
        "/habilidades": "/habilidades",
        "/progreso": "/habilidades",
        "/tienda": "/tienda",
        "/planificador": "/planificador",
        "/agenda": "/planificador",
        "/horario": "/planificador",
        "/perfil": "/perfil",
        "/avatar": "/perfil",
    }
    current_tab = grupo.get(ruta, "")
    nav_html = "".join(
        f'<a href="{url}" {"aria-current=\"page\"" if current_tab == url else ""}>'
        f'{pixel_svg(icon, 22)}<span>{label}</span></a>'
        for url, icon, label in nav_items
    )

    aviso_html = f'<div class="notice" role="status">{e(aviso)}</div>' if aviso else ""

    return f"""<!doctype html>
<html lang="es" data-theme="{e(tema)}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#0D1F17">
  <meta name="apple-mobile-web-app-capable" content="yes">
  <meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
  <meta name="apple-mobile-web-app-title" content="Mi Ritmo RPG">
  <link rel="manifest" href="/manifest.json">
  <link rel="apple-touch-icon" href="/icon-192.png">
  <title>{e(titulo)} · Mi Ritmo RPG</title>
  <style>{THEME_CSS}</style>
</head>
<body data-theme="{e(tema)}">
  <header class="topbar">
    <div class="topbar-inner">
      <a class="brand" href="/">
        <span class="brand-badge">M</span>
        <span>MI RITMO <small style="font-weight:700;color:var(--accent)">RPG</small></span>
      </a>
      <div class="top-actions">
        <span class="pill-stat" title="Nivel general">
          <strong id="hudLevel" style="color:var(--accent)">Nv.{state["nivel"]}</strong>
        </span>
        <span class="pill-stat" title="Mis monedas">
          {pixel_svg("moneda", 18)} <span id="hudCoins">{e(state["monedas_fmt"])}</span>
        </span>
        <span class="pill-stat hide-sm" title="Salud">
          {pixel_svg("corazon", 16)} <span id="hudHp">{state["vida"]}</span>
        </span>
        <span class="pill-stat hide-sm" title="Energía">
          {pixel_svg("rayo", 16)} <span id="hudEn">{state["energia"]}</span>
        </span>
        <button type="button" class="icon-btn" onclick="openModal('fateModal')" title="La Tarea del Destino">
          {pixel_svg("dado", 18)} <span class="hide-sm">Destino</span>
        </button>
        <button type="button" class="icon-btn" onclick="enableRpgNotifications()" title="Activar notificaciones">
          🔔
        </button>
        <button type="button" class="icon-btn" onclick="openModal('settingsModal')" title="Ajustes y Temas">
          ⚙
        </button>
        <a class="icon-btn" href="/menu" title="Más módulos">☰</a>
      </div>
    </div>
  </header>

  <main class="app-main">
    {aviso_html}
    {cuerpo}
  </main>

  <nav class="bottom-nav" aria-label="Navegación principal">
    <div class="bottom-nav-inner">{nav_html}</div>
  </nav>

  <div class="toast-layer" id="toastLayer" aria-live="polite"></div>
  {destino_modal_html(db)}
  {settings_modal_html(tema)}
  {level_up_modal_html()}
  {GLOBAL_JS}
  {extra_js}
</body>
</html>"""

# === tasks.py ===
"""Vista 1: Tareas / Hoy (Checklist diario + Tarjetas Interactivas con Temporizador, Checkpoints, Bitácora, Wishlist y Tutor IA)."""

from collections import OrderedDict
from datetime import datetime
import json
import time
from uuid import uuid4


RESOURCE_TAGS = (
    "Cuaderno",
    "YouTube",
    "Libro PDF",
    "Calculadora",
    "ChatGPT",
    "Cronómetro",
    "Flashcards",
    "Apuntes",
)


def _fmt_mmss(sec):
    s = max(0, int(sec))
    m, r = divmod(s, 60)
    h, m = divmod(m, 60)
    if h:
        return f"{h:02d}:{m:02d}:{r:02d}"
    return f"{m:02d}:{r:02d}"


def _calc_schedule_times(hora_str, minutos):
    if hora_str:
        ini_m = hmin(hora_str)
    else:
        now = datetime.now()
        ini_m = now.hour * 60 + now.minute
    fin_m = (ini_m + int(minutos)) % 1440
    return f"{ini_m // 60:02d}:{ini_m % 60:02d}", f"{fin_m // 60:02d}:{fin_m % 60:02d}"


def dashboard_widgets_html(db, state, avatar_cfg, tareas, hoy):
    """Widgets compactos de resumen: Progreso/Timer, Reto de Supervivencia y Estado RPG."""

    focus = db.execute("SELECT nombre, termina FROM enfoque WHERE id=1").fetchone()
    now_ts = int(time.time())
    if focus and focus["termina"] > now_ts:
        timer_html = (
            f'<div style="font-weight:700;color:var(--accent)">{e(focus["nombre"])}</div>'
            f'<div id="dashFocusTimer" data-fin="{focus["termina"]}" '
            f'style="font-size:1.45rem;font-weight:900;color:var(--ink)">--:--</div>'
        )
    else:
        timer_html = '<div class="hint">Sin sesión activa · Abre una tarea abajo o ve al <a href="/planificador">Planificador →</a></div>'

    proximas = [t for t in tareas if t["hora"] and pendiente(t)][:2]
    prox_html = "".join(
        f'<div style="display:flex;justify-content:space-between;font-size:0.83rem;padding:4px 0;border-top:1px solid var(--line)">'
        f'<span><strong>{e(t["hora"])}</strong> · {e(t["nombre"])}</span>'
        f'<span class="hint">{t["minutos"]}m</span></div>'
        for t in proximas
    ) or '<div class="hint" style="font-size:0.82rem">No hay próximas tareas con hora hoy.</div>'

    w_estudio = (
        f'<section class="widget-card">'
        f'<div class="widget-title"><span>⏳ Estudio &amp; Próximas</span>'
        f'<span class="freq-badge">{sum(bool(t["hecha"]) for t in tareas)}/{len(tareas)} hoy</span></div>'
        f'{timer_html}'
        f'<div>{prox_html}</div>'
        f'</section>'
    )

    hearts = "".join(
        f'<span class="{"heart-dead" if i >= state["corazones"] else ""}">{pixel_svg("corazon", 20)}</span>'
        for i in range(3)
    )
    checkin_btn = (
        '<button type="button" class="btn soft btn-sm" disabled>✓ Reto de hoy superado</button>'
        if state["checkin_hoy"]
        else f'<button type="button" class="btn btn-primary btn-sm" onclick="checkinSurvivalAjax(this, \'{TOKEN}\')">'
             f'🔥 Superar reto (+25 monedas)</button>'
    )
    w_reto = (
        f'<section class="widget-card">'
        f'<div class="widget-title"><span>🛡️ Reto Diario</span>'
        f'<span class="survival-hearts" title="Vidas de supervivencia">{hearts}</span></div>'
        f'<div><strong style="font-size:1.05rem">Racha: {state["racha_supervivencia"]} días</strong>'
        f'<div class="hint">Cierra en: <strong id="survivalCountdown" style="color:var(--accent)">--:--:--</strong></div></div>'
        f'{checkin_btn}'
        f'</section>'
    )

    w_stats = (
        f'<section class="widget-card">'
        f'<div class="widget-title"><span id="dashLevel">Nivel {state["nivel"]}</span>'
        f'<a href="/perfil" style="font-size:0.78rem">Perfil →</a></div>'
        f'<div style="display:flex;align-items:center;gap:10px">'
        f'<div class="avatar-frame" style="width:46px;height:46px;border-width:2px">{avatar_svg(avatar_cfg, 42)}</div>'
        f'<div style="flex:1;min-width:0">'
        f'<div class="rpg-bar-head" style="margin-bottom:2px"><span>XP</span><span id="dashXpText">{state["xp_actual"]} / {state["xp_siguiente"]}</span></div>'
        f'<div class="rpg-track" style="height:8px"><div id="dashXpBar" class="rpg-fill xp" style="width:{min(100, round(100*state["xp_actual"]/state["xp_siguiente"]))}%"></div></div>'
        f'</div></div>'
        f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:8px">'
        f'<div><div class="rpg-bar-head" style="font-size:0.76rem"><span>{pixel_svg("corazon",13)} Vida</span><span id="dashHpText">{state["vida"]} / 100</span></div>'
        f'<div class="rpg-track" style="height:7px"><div id="dashHpBar" class="rpg-fill hp" style="width:{state["vida"]}%"></div></div></div>'
        f'<div><div class="rpg-bar-head" style="font-size:0.76rem"><span>{pixel_svg("rayo",13)} Energía</span><span id="dashEnText">{state["energia"]} / 100</span></div>'
        f'<div class="rpg-track" style="height:7px"><div id="dashEnBar" class="rpg-fill en" style="width:{state["energia"]}%"></div></div></div>'
        f'</div>'
        f'</section>'
    )

    return f'<div class="dashboard-grid">{w_estudio}{w_reto}{w_stats}</div>'


def _execution_panel_html(db, t, hoy, token):
    """Genera el panel interactivo expandible con las 6 mecánicas obligatorias."""
    mid = t["id"]
    bundle = get_task_execution_bundle(db, t, hoy)
    ses = bundle["sesion"]
    cps = bundle["checkpoints_meta"]
    bit = bundle["bitacora"]
    wish = bundle["wishlist"]
    ev = bundle["evidencia"]

    dur_seg = ses["duracion_seg"]
    rest_seg = ses["restante_seg"]
    elapsed = max(0, dur_seg - rest_seg)
    pct = min(100, round(100 * elapsed / dur_seg)) if dur_seg else 0
    ini_h, fin_h = _calc_schedule_times(t["hora"], t["minutos"])

    # 1 & 2: Checkpoints analíticos
    marked_set = set(ses["checkpoints"])
    cp_boxes = []
    for cp in cps:
        idx = cp["idx"]
        is_done = idx in marked_set
        is_unlocked = (elapsed >= cp["unlock_elapsed_sec"]) and not is_done
        c_cls = "cp-box done" if is_done else ("cp-box unlocked" if is_unlocked else "cp-box")
        icon_st = "✓" if is_done else ("🔓" if is_unlocked else "🔒")
        dis = "" if is_unlocked else "disabled"
        cp_boxes.append(
            f'<button type="button" class="{c_cls}" id="cp-{mid}-{idx}" '
            f'data-unlock="{cp["unlock_elapsed_sec"]}" {dis} '
            f'onclick="claimCheckpoint(\'{mid}\', {idx}, \'{hoy}\', \'{token}\')">'
            f'<span>{icon_st} {e(cp["label"])}</span>'
            f'<small style="font-size:0.7rem">{cp["dur_min"]} min</small>'
            f'</button>'
        )

    final_done = ses["finalizada"]
    final_btn_txt = "✓ Tarea Finalizada (Recompensa otorgada)" if final_done else f"✓ Marcar Tarea Finalizada (+{t['xp']} XP · +{t['monedas']} Monedas)"
    final_dis = "disabled" if final_done else ""

    # 3: Bitácora tags
    active_tags = set(bit["recursos_tags"])
    tag_btns = "".join(
        f'<button type="button" class="tag-pill {"active" if tg in active_tags else ""}" '
        f'onclick="toggleTag(this)">{e(tg)}</button>'
        for tg in RESOURCE_TAGS
    )

    # 4: Wishlist items
    wish_rows = []
    for w in wish:
        shop_btn = (
            '<span class="freq-badge">En Tienda ✓</span>'
            if w["adquirido"]
            else f'<button type="button" class="btn soft btn-sm" onclick="sendWishlistShop(\'{e(w["id"])}\', this, \'{token}\')">🛒 A Tienda ({w["coste_monedas"]})</button>'
        )
        wish_rows.append(
            f'<div class="wish-item">'
            f'<div><span class="prio-{e(w["prioridad"])}">[{e(w["prioridad"])}]</span> {e(w["titulo"])}</div>'
            f'{shop_btn}'
            f'</div>'
        )

    # 5: Evidencia & Tutor IA card
    img_prev_style = "display:block" if ev["imagen_b64"] else "display:none"
    img_src = f"data:image/jpeg;base64,{ev['imagen_b64']}" if ev["imagen_b64"] else ""
    ai_card_html = ""
    if ev["ai_estado"]:
        b_cls = "ok" if "Aprobado" in ev["ai_estado"] else ("warn" if "Parcial" in ev["ai_estado"] else "err")
        mejoras_li = "".join(f"<li>{e(m)}</li>" for m in ev["ai_mejoras"])
        bono_tag = '<span class="freq-badge">+15 XP Bono IA ✓</span>' if ev["bono_otorgado"] else ""
        ai_card_html = (
            f'<div class="ai-tutor-card" id="aiCard-{mid}">'
            f'<div class="row"><span class="ai-badge {b_cls}">{e(ev["ai_estado"])}</span>{bono_tag}</div>'
            f'<p style="font-size:0.86rem"><strong>Qué tal está:</strong> {e(ev["ai_evaluacion"])}</p>'
            f'<div style="font-size:0.84rem"><strong>Qué cosas puedo mejorar:</strong><ul style="margin:4px 0 0 18px;padding:0">{mejoras_li}</ul></div>'
            f'</div>'
        )
    else:
        ai_card_html = f'<div id="aiCard-{mid}"></div>'

    return f"""
<div class="task-panel" id="panel-{mid}"
     data-mision="{mid}"
     data-dur="{dur_seg}"
     data-rest="{rest_seg}"
     data-estado="{ses['estado']}"
     data-iniciots="{ses['inicio_ts']}"
     data-finalizada="{1 if final_done else 0}">
  <div class="panel-grid">
    <!-- 1 & 2: Temporizador Sincronizado + Checkpoints Analíticos + Check Único -->
    <div class="panel-box">
      <h4><span>⏱️ Temporizador &amp; Checkpoints</span><span class="freq-badge">{t['minutos']} min</span></h4>
      <div class="timer-meta">
        <span>Inicio: <strong>{ini_h}</strong></span>
        <span>Fin estimado: <strong>{fin_h}</strong></span>
      </div>
      <div class="timer-display" id="timerDisp-{mid}">{_fmt_mmss(rest_seg)}</div>
      <div class="rpg-track"><div class="rpg-fill xp" id="timerBar-{mid}" style="width:{pct}%"></div></div>
      <div class="timer-controls">
        <button type="button" class="btn btn-primary btn-sm" onclick="timerAction('{mid}','corriendo','{hoy}','{token}')">▶ Iniciar</button>
        <button type="button" class="btn soft btn-sm" onclick="timerAction('{mid}','pausado','{hoy}','{token}')">⏸ Pausar</button>
        <button type="button" class="btn soft btn-sm" onclick="timerAction('{mid}','reiniciado','{hoy}','{token}')">↺ Reiniciar</button>
      </div>
      <div style="margin-top:12px">
        <small><strong>Hitos analíticos ({len(cps)} bloques de {cps[0]['dur_min']} min):</strong> se desbloquean al avanzar el reloj (+2 XP c/u)</small>
        <div class="checkpoints-row" id="cpRow-{mid}">{"".join(cp_boxes)}</div>
      </div>
      <button type="button" class="final-check-btn" id="finalBtn-{mid}" {final_dis}
              onclick="completeUniqueTask('{mid}', '{hoy}', '{token}')">
        {final_btn_txt}
      </button>
    </div>

    <!-- 3: Bitácora de Retrospectiva y Recursos Utilizados -->
    <div class="panel-box">
      <h4><span>📓 Bitácora de Retrospectiva</span></h4>
      <label style="margin-top:4px">Experiencia de la tarea
        <textarea rows="2" id="bitExp-{mid}" placeholder="¿Cómo te sentiste, qué aprendiste o qué dificultad tuviste?">{e(bit['experiencia'])}</textarea>
      </label>
      <label>Qué cosas mejorar
        <textarea rows="2" id="bitMej-{mid}" placeholder="Puntos de mejora para la próxima sesión...">{e(bit['mejorar'])}</textarea>
      </label>
      <label>Recursos utilizados</label>
      <div class="tag-cloud" id="bitTags-{mid}">{tag_btns}</div>
      <input type="text" id="bitRec-{mid}" value="{e(bit['recursos_texto'])}" placeholder="Otros recursos (ej. Calculadora científica, Geogebra...)">
      <div style="margin-top:10px">
        <button type="button" class="btn btn-primary btn-sm" onclick="saveBitacora('{mid}', '{hoy}', '{token}')">💾 Guardar Bitácora</button>
      </div>
    </div>

    <!-- 4: Optimización y Recursos Recomendados (Wishlist / Upgrades) -->
    <div class="panel-box">
      <h4><span>🚀 Optimización y Recursos Recomendados</span></h4>
      <div id="wishList-{mid}">{"".join(wish_rows)}</div>
      <div style="margin-top:10px;border-top:1px solid var(--line);padding-top:10px">
        <div class="form-grid">
          <input type="text" id="wishTitle-{mid}" placeholder="Nuevo recurso (ej. Baldor, Tableta)">
          <div style="display:flex;gap:6px">
            <select id="wishPrio-{mid}" style="margin-top:5px"><option value="Alta">Alta</option><option value="Media" selected>Media</option><option value="Baja">Baja</option></select>
            <input type="number" id="wishCost-{mid}" value="100" min="1" max="99999" title="Coste monedas" style="width:88px">
          </div>
        </div>
        <button type="button" class="btn soft btn-sm" style="margin-top:8px" onclick="addWishlistItem('{mid}', '{token}')">＋ Añadir a Wishlist</button>
      </div>
    </div>

    <!-- 5: Subida de Evidencia y Tutor de IA Verificador -->
    <div class="panel-box">
      <h4><span>🤖 Evidencia y Tutor IA Verificador</span></h4>
      <div class="dropzone" id="drop-{mid}"
           ondragover="event.preventDefault();this.classList.add('dragover')"
           ondragleave="this.classList.remove('dragover')"
           ondrop="handleEvidenceDrop(event, '{mid}')"
           onclick="document.getElementById('evFile-{mid}').click()">
        <input type="file" id="evFile-{mid}" accept="image/*" style="display:none" onchange="handleEvidenceFile(this.files[0], '{mid}')">
        <div style="font-size:0.84rem;font-weight:700">📷 Arrastra una foto/captura aquí o haz clic</div>
        <small>Apuntes, ejercicios resueltos, código o entrenamiento</small>
        <img id="evImg-{mid}" class="evid-preview" src="{img_src}" style="{img_prev_style}" alt="Vista previa de evidencia">
      </div>
      <input type="hidden" id="evB64-{mid}" value="{e(ev['imagen_b64'])}">
      <label>Resumen o notas de tu evidencia
        <textarea rows="2" id="evTxt-{mid}" placeholder="Ej. Resolví 12 ecuaciones cuadráticas y 5 inecuaciones lineales...">{e(ev['texto_evidencia'])}</textarea>
      </label>
      <label>Enlace opcional (Drive, GitHub, foto)
        <input type="url" id="evLink-{mid}" value="{e(ev['enlace'])}" placeholder="https://...">
      </label>
      <div style="margin-top:10px">
        <button type="button" class="btn btn-primary btn-sm" id="aiBtn-{mid}" onclick="verifyWithAI('{mid}', '{hoy}', '{token}')">🤖 Verificar con Tutor IA</button>
      </div>
      {ai_card_html}
    </div>
  </div>
</div>
"""


def task_card_html(db, t, hoy, token, highlight=False):
    is_done = bool(t["hecha"]) and not t["varias"]
    wrap_cls = "task-wrapper"
    if highlight:
        wrap_cls += " fate-highlight"

    card_cls = "task-card" + (" done" if is_done else "")
    icon_html = pixel_svg(t.get("pixel_icon") or "estrella", 28)

    impacts = []
    if t.get("animo_impacto"):
        impacts.append(e(t["animo_impacto"]))
    if t["energia"]:
        impacts.append(f'{t["energia"]:+d} ⚡ Energía')
    if t["vida"]:
        impacts.append(f'{t["vida"]:+d} ♥ Vida')
    impact_str = " · ".join(impacts) if impacts else "Sin desgaste"

    hora_str = f' · 🕒 {e(t["hora"])} ({t["minutos"]}m)' if t["hora"] else f' · ⏱️ {t["minutos"]}m'
    freq_badge = f'<span class="freq-badge">{e(t["frecuencia"])}</span>'

    if pendiente(t) and not vencida(t):
        check_btn = (
            f'<button type="button" class="task-check" id="chkBtn-{e(t["id"])}" title="Completar misión" '
            f'onclick="event.stopPropagation(); completeUniqueTask(\'{e(t["id"])}\', \'{hoy}\', \'{token}\')">✓</button>'
        )
    elif is_done:
        check_btn = f'<button type="button" class="task-check checked" id="chkBtn-{e(t["id"])}" disabled title="Completada">✓</button>'
    else:
        check_btn = f'<button type="button" class="task-check" id="chkBtn-{e(t["id"])}" disabled title="Cerrada">—</button>'

    panel_html = _execution_panel_html(db, t, hoy, token)

    return (
        f'<div class="{wrap_cls}" id="wrap-{e(t["id"])}">'
        f'<article class="{card_cls}" id="task-{e(t["id"])}" data-varias="{t["varias"]}" '
        f'onclick="toggleTaskPanel(\'{e(t["id"])}\')">'
        f'<div class="task-icon-box">{icon_html}</div>'
        f'<div class="task-body">'
        f'<div class="task-top-row"><span class="task-title">{e(t["nombre"])}</span>{freq_badge}<span class="task-chevron">▾</span></div>'
        f'<div class="task-rewards">'
        f'<span class="rw-xp">+{t["xp"]} XP</span>'
        f'<span>★ {e(t["habilidad"])}</span>'
        f'<span class="rw-coin">+{t["monedas"]} Monedas</span>'
        f'<span class="rw-impact">{impact_str}{hora_str}</span>'
        f'</div>'
        f'</div>'
        f'{check_btn}'
        f'</article>'
        f'{panel_html}'
        f'</div>'
    )


def create_task_modal_html(db, hoy):
    skills = [r[0] for r in db.execute("SELECT nombre FROM habilidades ORDER BY nombre").fetchall()]
    skill_opts = "".join(f'<option value="{e(s)}">{e(s)}</option>' for s in skills)
    area_opts = "".join(f'<option value="{e(a)}">{e(a)}</option>' for a in AREAS)
    freq_opts = "".join(f'<option value="{e(f)}">{e(f)}</option>' for f in FRECUENCIAS)
    dif_opts = "".join(f'<option value="{e(d)}">{e(d)}</option>' for d in DIFICULTADES)
    icon_opts = "".join(f'<option value="{k}">{em} {lbl}</option>' for k, lbl, em in PIXEL_ICONS)
    days_chk = "".join(
        f'<label style="display:inline-flex;align-items:center;gap:4px;margin:0 8px 0 0">'
        f'<input type="checkbox" name="dia{i}" value="1">{dia}</label>'
        for i, dia in enumerate(DIAS)
    )

    campos = f"""
      <input type="hidden" name="id" value="{uuid4()}">
      <input type="hidden" name="inicio" value="{hoy}">
      <input type="hidden" name="fin" value="">
      <input type="hidden" name="plazo" value="">
      <label>Título de la tarea
        <input type="text" name="nombre" required maxlength="64" placeholder="Ej. Estudiar algoritmos 45 min">
      </label>
      <div class="form-grid">
        <label>Categoría<select name="area">{area_opts}</select></label>
        <label>Habilidad vinculada<select name="habilidad">{skill_opts}</select></label>
        <label>Frecuencia<select name="frecuencia">{freq_opts}</select></label>
        <label>Ícono Pixel Art<select name="pixel_icon">{icon_opts}</select></label>
        <label>Hora programada (opcional)<input type="time" name="hora"></label>
        <label>Duración (min)<input type="number" name="minutos" value="60" min="1" max="1440" required></label>
        <label>XP que otorga<input type="number" name="xp" value="20" min="1" max="200" required></label>
        <label>Monedas<input type="number" name="monedas" value="15" min="0" max="200" required></label>
        <label>Impacto Energía<input type="number" name="energia" value="-5" min="-100" max="100" required></label>
        <label>Impacto Salud (HP)<input type="number" name="vida" value="5" min="-100" max="100" required></label>
      </div>
      <div class="form-grid">
        <label>Dificultad<select name="dificultad">{dif_opts}</select></label>
        <label>Etiqueta de ánimo<input type="text" name="animo_impacto" maxlength="40" value="+Enfoque"></label>
      </div>
      <div style="margin-top:10px;font-size:0.84rem">
        <strong>Días (si es Personalizada):</strong><div style="margin-top:5px">{days_chk}</div>
      </div>
      <label style="display:flex;align-items:center;gap:8px;margin-top:10px">
        <input type="checkbox" name="varias" value="1"> Permitir repetir varias veces hoy
      </label>
      <div style="margin-top:14px"></div>
    """

    return f"""
<div class="modal-backdrop" id="newTaskModal" role="dialog" aria-modal="true" aria-labelledby="newTaskTitle">
  <div class="modal-box">
    <button type="button" class="close-x" onclick="closeModal('newTaskModal')" aria-label="Cerrar">✕</button>
    <h2 id="newTaskTitle">＋ Nueva Tarea RPG</h2>
    {form_html("/crear-mision", campos, "Guardar tarea en mi lista")}
  </div>
</div>"""


def render_tasks_view(db, q, hoy, state, avatar_cfg):

    tareas = del_dia(db, hoy)
    cat = q.get("cat", "Todo")
    filtradas = [t for t in tareas if cat == "Todo" or t["area"] == cat]

    cats = ("Todo",) + AREAS
    chips = "".join(
        f'<a class="chip {"chosen" if c == cat else ""}" href="/?cat={e(c)}">{e(c)}</a>'
        for c in cats
    )
    dice_btn = (
        f'<button type="button" class="chip-btn" onclick="pickRandomTask()" title="Elegir tarea al azar">'
        f'{pixel_svg("dado", 18)} Dado</button>'
        f'<button type="button" class="chip-btn" onclick="openModal(\'fateModal\')" title="La Tarea del Destino 3x3">'
        f'✨ Destino 3×3</button>'
    )

    grouped = OrderedDict()
    for t in filtradas:
        grouped.setdefault(t["area"], []).append(t)

    groups_html = []
    for area_name, items in grouped.items():
        col = AREA_COLORS.get(area_name, "#4ADE80")
        cards = "".join(task_card_html(db, t, hoy, TOKEN) for t in items)
        groups_html.append(
            f'<section class="cat-group">'
            f'<div class="cat-group-title"><span class="cat-dot" style="background:{col}"></span>'
            f'{e(area_name)} ({len(items)})</div>'
            f'{cards}</section>'
        )

    lista_html = "".join(groups_html) or (
        '<div class="card"><p class="hint">No hay tareas pendientes en esta categoría. Pulsa <strong>+</strong> para crear una.</p></div>'
    )

    body = (
        f'<div class="row" style="margin-bottom:12px">'
        f'<div><h1>Hoy · <em>Checklist RPG</em></h1><small>Toca cualquier tarea para abrir su temporizador, hitos analíticos, bitácora y Tutor IA.</small></div>'
        f'</div>'
        + dashboard_widgets_html(db, state, avatar_cfg, tareas, hoy)
        + f'<div class="chips">{chips}{dice_btn}</div>'
        + lista_html
        + f'<button type="button" class="fab" onclick="openModal(\'newTaskModal\')" aria-label="Crear nueva tarea">＋</button>'
        + create_task_modal_html(db, hoy)
    )

    extra_js = r"""
<script>
const TASK_TIMERS = {};

function fmtSec(sec){
  sec = Math.max(0, Math.floor(sec));
  const h = Math.floor(sec/3600), m = Math.floor((sec%3600)/60), s = sec%60;
  return h ? String(h).padStart(2,'0')+':'+String(m).padStart(2,'0')+':'+String(s).padStart(2,'0')
           : String(m).padStart(2,'0')+':'+String(s).padStart(2,'0');
}

function toggleTaskPanel(mid){
  const wrap = document.getElementById('wrap-'+mid);
  if(wrap) wrap.classList.toggle('expanded');
}

function initTaskTimers(){
  document.querySelectorAll('.task-panel').forEach(p => {
    const mid = p.dataset.mision;
    const dur = Number(p.dataset.dur);
    let rest = Number(p.dataset.rest);
    const est = p.dataset.estado;
    const ini = Number(p.dataset.iniciots);
    if(est === 'corriendo' && ini){
      rest = Math.max(0, rest - Math.max(0, Math.floor(Date.now()/1000) - ini));
    }
    TASK_TIMERS[mid] = { dur, rest, estado: est, timerId: null };
    updateTimerUI(mid);
    if(est === 'corriendo' && rest > 0) startLocalTick(mid);
  });
}

function updateTimerUI(mid){
  const st = TASK_TIMERS[mid];
  if(!st) return;
  const disp = document.getElementById('timerDisp-'+mid);
  const bar = document.getElementById('timerBar-'+mid);
  const elapsed = Math.max(0, st.dur - st.rest);
  if(disp) disp.textContent = fmtSec(st.rest);
  if(bar) bar.style.width = Math.min(100, Math.round(100*elapsed/st.dur)) + '%';

  // Sincronización automática de checkpoints analíticos
  document.querySelectorAll('#cpRow-'+mid+' .cp-box').forEach(box => {
    if(box.classList.contains('done')) return;
    const req = Number(box.dataset.unlock);
    if(elapsed >= req && !box.classList.contains('unlocked')){
      box.classList.add('unlocked');
      box.disabled = false;
      const sp = box.querySelector('span');
      if(sp) sp.textContent = sp.textContent.replace('🔒', '🔓');
    } else if(elapsed < req){
      box.classList.remove('unlocked');
      box.disabled = true;
      const sp = box.querySelector('span');
      if(sp) sp.textContent = sp.textContent.replace('🔓', '🔒');
    }
  });

  try { localStorage.setItem('mr_timer_'+mid, JSON.stringify({rest: st.rest, estado: st.estado, ts: Date.now()})); } catch {}
}

function startLocalTick(mid){
  const st = TASK_TIMERS[mid];
  if(!st || st.timerId) return;
  st.timerId = setInterval(() => {
    if(st.rest > 0){
      st.rest--;
      updateTimerUI(mid);
      if(st.rest === 0){
        clearInterval(st.timerId); st.timerId = null; st.estado = 'pausado';
        sendRpgNotification('⏱️ ¡Bloque terminado!', 'Tu temporizador de misión llegó a 00:00. ¡Marca tu hito final!');
      }
    }
  }, 1000);
}

async function timerAction(mid, accion, hoy, token){
  const st = TASK_TIMERS[mid];
  if(!st) return;
  if(accion === 'corriendo'){
    st.estado = 'corriendo';
    startLocalTick(mid);
  } else if(accion === 'pausado'){
    st.estado = 'pausado';
    if(st.timerId){ clearInterval(st.timerId); st.timerId = null; }
  } else if(accion === 'reiniciado'){
    st.estado = 'pausado';
    st.rest = st.dur;
    if(st.timerId){ clearInterval(st.timerId); st.timerId = null; }
  }
  updateTimerUI(mid);
  try {
    await fetch('/api/timer', {
      method: 'POST',
      body: new URLSearchParams({token, mision: mid, duracion_seg: st.dur, restante_seg: st.rest, estado: accion})
    });
  } catch {}
}

async function claimCheckpoint(mid, idx, hoy, token){
  const st = TASK_TIMERS[mid];
  const elapsed = st ? Math.max(0, st.dur - st.rest) : 0;
  const box = document.getElementById('cp-'+mid+'-'+idx);
  if(box) box.disabled = true;
  try {
    const res = await fetch('/api/checkpoint', {
      method: 'POST',
      body: new URLSearchParams({token, mision: mid, cp_idx: idx, elapsed_seg: elapsed})
    });
    const data = await res.json();
    if(data.ok){
      if(box){
        box.classList.remove('unlocked');
        box.classList.add('done');
        const sp = box.querySelector('span');
        if(sp) sp.textContent = sp.textContent.replace('🔓','✓').replace('🔒','✓');
      }
      if(!data.repetido){
        showRpgToast('🎯 ' + data.mensaje);
        updateTopHud(data.estado_actual);
      }
    } else if(box){
      box.disabled = false;
      showRpgToast(data.mensaje || 'Hito bloqueado');
    }
  } catch { if(box) box.disabled = false; }
}

async function completeUniqueTask(mid, hoy, token){
  const card = document.getElementById('task-'+mid);
  const chkBtn = document.getElementById('chkBtn-'+mid);
  const finBtn = document.getElementById('finalBtn-'+mid);
  const isVarias = card && card.dataset.varias === '1';
  if(finBtn && finBtn.disabled && !isVarias) return;

  if(chkBtn) chkBtn.disabled = true;
  if(finBtn) finBtn.disabled = true;
  const accionId = (crypto.randomUUID ? crypto.randomUUID() : String(Date.now())+'-0000-4000-8000-000000000000');
  try {
    const res = await fetch('/api/resolver', {
      method: 'POST',
      body: new URLSearchParams({token, id: accionId, mision: mid, fecha: hoy, estado: 'Hecha'})
    });
    const data = await res.json();
    if(!res.ok || !data.ok){
      showRpgToast(data.mensaje || 'No se pudo completar');
      if(chkBtn) chkBtn.disabled = false;
      if(finBtn) finBtn.disabled = false;
      return;
    }
    if(!isVarias){
      if(card) card.classList.add('done');
      if(chkBtn){ chkBtn.classList.add('checked'); chkBtn.textContent = '✓'; }
      if(finBtn){ finBtn.textContent = '✓ Tarea Finalizada (Recompensa otorgada)'; finBtn.disabled = true; }
    } else {
      if(chkBtn) chkBtn.disabled = false;
      if(finBtn) finBtn.disabled = false;
    }
    let parts = [];
    if(data.critico) parts.push('<span class="crit-badge">¡CRÍTICO! x1.5</span>');
    parts.push('<span>+'+data.xp_ganado+' XP</span>');
    if(data.monedas_ganadas) parts.push('<span style="color:var(--gold)">+'+data.monedas_ganadas+' Monedas</span>');
    if(data.delta_vida) parts.push('<span style="color:var(--hp-bar)">'+(data.delta_vida>0?'+':'')+data.delta_vida+' HP</span>');
    if(data.delta_energia) parts.push('<span style="color:var(--en-bar)">'+(data.delta_energia>0?'+':'')+data.delta_energia+' ⚡</span>');
    showRpgToast(parts.join(' · '));
    updateTopHud(data.estado_actual);
    if(data.level_up){
      celebrateLevelUp(data.nuevo_nivel, data.skill_level_up ? data.skill_nombre+' subió a Nivel '+data.skill_nuevo_nivel+'.' : '');
    } else if(data.skill_level_up){
      showRpgToast('⭐ ¡<strong>'+data.skill_nombre+'</strong> alcanzó el Nivel '+data.skill_nuevo_nivel+'!');
    }
  } catch {
    if(chkBtn) chkBtn.disabled = false;
    if(finBtn) finBtn.disabled = false;
  }
}

function toggleTag(btn){ btn.classList.toggle('active'); }

async function saveBitacora(mid, hoy, token){
  const exp = document.getElementById('bitExp-'+mid).value;
  const mej = document.getElementById('bitMej-'+mid).value;
  const rec = document.getElementById('bitRec-'+mid).value;
  const tags = [...document.querySelectorAll('#bitTags-'+mid+' .tag-pill.active')].map(b => b.textContent.trim());
  try { localStorage.setItem('mr_bit_'+mid, JSON.stringify({exp, mej, rec, tags})); } catch {}
  const res = await fetch('/api/bitacora', {
    method: 'POST',
    body: new URLSearchParams({token, mision: mid, experiencia: exp, mejorar: mej, tags_json: JSON.stringify(tags), recursos_texto: rec})
  });
  const data = await res.json();
  showRpgToast('📓 ' + (data.mensaje || 'Bitácora guardada'));
}

async function addWishlistItem(mid, token){
  const titEl = document.getElementById('wishTitle-'+mid);
  const prio = document.getElementById('wishPrio-'+mid).value;
  const cost = document.getElementById('wishCost-'+mid).value;
  const tit = titEl.value.trim();
  if(!tit){ showRpgToast('Escribe el nombre del recurso'); return; }
  const res = await fetch('/api/wishlist', {
    method: 'POST',
    body: new URLSearchParams({token, mision: mid, titulo: tit, prioridad: prio, coste: cost})
  });
  const data = await res.json();
  if(data.ok){
    titEl.value = '';
    const box = document.getElementById('wishList-'+mid);
    const it = data.item;
    const row = document.createElement('div');
    row.className = 'wish-item';
    row.innerHTML = `<div><span class="prio-${it.prioridad}">[${it.prioridad}]</span> ${it.titulo}</div>` +
      `<button type="button" class="btn soft btn-sm" onclick="sendWishlistShop('${it.id}', this, '${token}')">🛒 A Tienda (${it.coste_monedas})</button>`;
    box.prepend(row);
    showRpgToast('🚀 Recurso añadido a tu Wishlist');
  }
}

async function sendWishlistShop(wid, btn, token){
  btn.disabled = true;
  const res = await fetch('/api/wishlist-shop', {
    method: 'POST',
    body: new URLSearchParams({token, wish_id: wid})
  });
  const data = await res.json();
  if(data.ok){
    const badge = document.createElement('span');
    badge.className = 'freq-badge';
    badge.textContent = 'En Tienda ✓';
    btn.replaceWith(badge);
    showRpgToast('🛒 ' + data.mensaje);
  } else { btn.disabled = false; }
}

function handleEvidenceDrop(ev, mid){
  ev.preventDefault();
  ev.currentTarget.classList.remove('dragover');
  if(ev.dataTransfer.files && ev.dataTransfer.files[0]){
    handleEvidenceFile(ev.dataTransfer.files[0], mid);
  }
}

async function handleEvidenceFile(file, mid){
  if(!file) return;
  try {
    const url = URL.createObjectURL(file);
    const img = new Image();
    img.src = url;
    await img.decode();
    const scale = Math.min(1, 1024 / Math.max(img.width, img.height));
    const c = document.createElement('canvas');
    c.width = Math.max(1, Math.round(img.width * scale));
    c.height = Math.max(1, Math.round(img.height * scale));
    c.getContext('2d').drawImage(img, 0, 0, c.width, c.height);
    URL.revokeObjectURL(url);
    const dataUrl = c.toDataURL('image/jpeg', 0.78);
    document.getElementById('evB64-'+mid).value = dataUrl.split(',')[1];
    const prev = document.getElementById('evImg-'+mid);
    prev.src = dataUrl;
    prev.style.display = 'block';
    showRpgToast('📷 Imagen lista para verificar con Tutor IA');
  } catch {
    showRpgToast('No se pudo procesar la imagen');
  }
}

async function verifyWithAI(mid, hoy, token){
  const btn = document.getElementById('aiBtn-'+mid);
  const txt = document.getElementById('evTxt-'+mid).value;
  const link = document.getElementById('evLink-'+mid).value;
  const b64 = document.getElementById('evB64-'+mid).value;
  btn.disabled = true;
  btn.textContent = '🤖 Analizando evidencia...';
  try {
    const res = await fetch('/api/evidencia-ia', {
      method: 'POST',
      body: new URLSearchParams({token, mision: mid, texto_evidencia: txt, enlace: link, imagen_b64: b64})
    });
    const data = await res.json();
    if(data.ok){
      const card = document.getElementById('aiCard-'+mid);
      const cls = data.ai_estado.includes('Aprobado') ? 'ok' : (data.ai_estado.includes('Parcial') ? 'warn' : 'err');
      const bono = data.bono_otorgado ? '<span class="freq-badge">+15 XP · +10 Monedas Bono IA ✓</span>' : '';
      const lis = (data.ai_mejoras || []).map(x => '<li>'+x+'</li>').join('');
      card.outerHTML = `<div class="ai-tutor-card" id="aiCard-${mid}">` +
        `<div class="row"><span class="ai-badge ${cls}">${data.ai_estado}</span><small>${data.modo}</small>${bono}</div>` +
        `<p style="font-size:0.86rem"><strong>Qué tal está:</strong> ${data.ai_evaluacion}</p>` +
        `<div style="font-size:0.84rem"><strong>Qué cosas puedo mejorar:</strong><ul style="margin:4px 0 0 18px;padding:0">${lis}</ul></div>` +
        `</div>`;
      updateTopHud(data.estado_actual);
      showRpgToast('🤖 Revisión del Tutor IA completada' + (data.bono_otorgado ? ' (+15 XP bono!)' : ''));
    } else {
      showRpgToast(data.mensaje || 'Error al verificar');
    }
  } finally {
    btn.disabled = false;
    btn.textContent = '🤖 Verificar con Tutor IA';
  }
}

function updateCountdowns(){
  const now = new Date();
  const end = new Date(now); end.setHours(23,59,59,999);
  const diff = Math.max(0, Math.floor((end - now)/1000));
  const h = String(Math.floor(diff/3600)).padStart(2,'0');
  const m = String(Math.floor((diff%3600)/60)).padStart(2,'0');
  const s = String(diff%60).padStart(2,'0');
  const el = document.getElementById('survivalCountdown');
  if(el) el.textContent = h+':'+m+':'+s;

  const ft = document.getElementById('dashFocusTimer');
  if(ft){
    const rem = Math.max(0, Number(ft.dataset.fin) - Math.floor(Date.now()/1000));
    ft.textContent = rem ? Math.floor(rem/60)+'m '+String(rem%60).padStart(2,'0')+'s' : '¡Completada!';
  }
}

function pickRandomTask(){
  const pending = [...document.querySelectorAll('.task-card:not(.done)')];
  if(!pending.length){ openModal('fateModal'); return; }
  document.querySelectorAll('.task-wrapper').forEach(w => w.classList.remove('fate-highlight'));
  const chosen = pending[Math.floor(Math.random()*pending.length)];
  const wrap = chosen.closest('.task-wrapper');
  if(wrap){
    wrap.classList.add('fate-highlight', 'expanded');
    wrap.scrollIntoView({behavior:'smooth', block:'center'});
  }
  const title = chosen.querySelector('.task-title')?.textContent || 'Misión';
  showRpgToast('🎲 El dado eligió: <strong>'+title+'</strong>');
}

initTaskTimers();
updateCountdowns();
setInterval(updateCountdowns, 1000);
</script>
"""
    return body, extra_js

# === skills.py ===
"""Vista 2: Habilidades (Skills) con medallas de rango, rachas y creador pixel art."""



def render_skills_view(db, state):
    cards = []
    for s in state["skills"]:
        icon = pixel_svg(s["pixel_icon"], 40)
        medal_svg = pixel_svg("medalla", 18)
        flame_svg = pixel_svg("fuego", 16)
        cards.append(
            f'<article class="skill-card">'
            f'<div class="skill-head">'
            f'<div class="task-icon-box" style="border-color:{e(s["color"])}">{icon}</div>'
            f'<div style="flex:1;min-width:0">'
            f'<h3 style="margin:0">{e(s["nombre"])}</h3>'
            f'<div style="font-size:0.86rem;font-weight:800;color:var(--accent)">Nivel {s["nivel"]}</div>'
            f'</div>'
            f'<span class="medal-pill" style="color:{e(s["medalla_color"])}">{medal_svg} {e(s["medalla"])}</span>'
            f'</div>'
            f'<div class="skill-badges">'
            f'<span class="streak-pill">{flame_svg} {s["racha"]} días</span>'
            f'<small>Total: {s["xp_total"]} XP</small>'
            f'</div>'
            f'{rpg_bar("Siguiente nivel", s["xp_actual"], s["xp_siguiente"], "xp")}'
            f'</article>'
        )

    # Selector visual de íconos pixel art para crear habilidad
    icon_picks = []
    for idx, (key, lbl, _) in enumerate(PIXEL_ICONS):
        chk = "checked" if idx == 0 else ""
        icon_picks.append(
            f'<label style="display:inline-flex;flex-direction:column;align-items:center;gap:4px;'
            f'padding:8px;border:1px solid var(--line);border-radius:12px;cursor:pointer;margin:0;background:var(--surface)">'
            f'<input type="radio" name="pixel_icon" value="{key}" {chk}>'
            f'{pixel_svg(key, 26)}'
            f'<small style="font-size:0.72rem">{e(lbl)}</small>'
            f'</label>'
        )

    modal_campos = f"""
      <label>Nombre de la habilidad
        <input type="text" name="nombre" required maxlength="64" placeholder="Ej. Oratoria, Finanzas, Guitarra">
      </label>
      <label>Color de acento
        <input type="color" name="color" value="#4ADE80" style="height:42px;padding:4px">
      </label>
      <div style="margin-top:12px">
        <strong style="font-size:0.88rem">Elige un ícono Pixel Art (16-bit):</strong>
        <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-top:8px">
          {"".join(icon_picks)}
        </div>
      </div>
      <div style="margin-top:14px"></div>
    """

    modal = f"""
<div class="modal-backdrop" id="newSkillModal" role="dialog" aria-modal="true" aria-labelledby="newSkillTitle">
  <div class="modal-box">
    <button type="button" class="close-x" onclick="closeModal('newSkillModal')" aria-label="Cerrar">✕</button>
    <h2 id="newSkillTitle">⚔️ Crear Nueva Habilidad</h2>
    {form_html("/habilidad", modal_campos, "Crear habilidad")}
  </div>
</div>"""

    body = (
        f'<div class="row" style="margin-bottom:14px">'
        f'<div><h1>Mis <em>Habilidades</em></h1>'
        f'<small>Sube tus atributos completando misiones diarias y mantén tus rachas vivas.</small></div>'
        f'<button type="button" class="btn btn-primary" onclick="openModal(\'newSkillModal\')">＋ Nueva habilidad</button>'
        f'</div>'
        f'<div class="skills-grid">{"".join(cards)}</div>'
        + modal
    )
    return body, ""

# === shop.py ===
"""Vista 3: Tienda y Recompensas + Mi Inventario."""

from uuid import uuid4



SUBTABS = ("Recompensas", "Recompensas del poder", "Consumibles")


def render_shop_view(db, q, state):
    view_tab = "inventario" if q.get("ver") == "inventario" else "tienda"
    subtab = q.get("sub", "Recompensas")
    if subtab not in SUBTABS:
        subtab = "Recompensas"

    header = (
        f'<div class="shop-hero">'
        f'<div class="coin-counter">{pixel_svg("moneda", 38)}'
        f'<div><small>Mis monedas</small><br><strong>{e(state["monedas_fmt"])}</strong></div></div>'
        f'<div class="tab-bar" style="border:0;margin:0;padding:0">'
        f'<a class="tab-btn {"active" if view_tab == "tienda" else ""}" href="/tienda">🏪 Tienda</a>'
        f'<a class="tab-btn {"active" if view_tab == "inventario" else ""}" href="/tienda?ver=inventario">🎒 Mi inventario</a>'
        f'</div>'
        f'</div>'
    )

    if view_tab == "inventario":
        inv_rows = db.execute("SELECT * FROM inventario ORDER BY adquirido_fecha DESC, rowid DESC").fetchall()
        inv_cards = []
        for item in inv_rows:
            btn = form_html(
                "/usar-item",
                f'<input type="hidden" name="inv_id" value="{e(item["id"])}">',
                "✨ Usar ahora" if item["efecto_tipo"] != "recompensa" else "✓ Disfrutar",
            )
            inv_cards.append(
                f'<article class="shop-card">'
                f'<div style="display:flex;align-items:center;gap:12px">'
                f'<div class="task-icon-box">{pixel_svg(item["pixel_icon"], 30)}</div>'
                f'<div><h3 style="margin:0">{e(item["nombre"])}</h3>'
                f'<small>{e(item["tipo"])} · Cantidad: <strong>×{item["cantidad"]}</strong></small></div>'
                f'</div>'
                f'{btn}</article>'
            )

        hist_rows = db.execute(
            """SELECT p.nombre, c.fecha, p.coste
               FROM canjes c JOIN premios p ON p.id=c.premio
               ORDER BY c.rowid DESC LIMIT 20"""
        ).fetchall()
        hist_html = "".join(
            f'<div class="entry"><div class="row"><strong>{e(r["nombre"])}</strong>'
            f'<span class="price-tag">{pixel_svg("moneda", 14)} {r["coste"]}</span></div>'
            f'<small>Canjeado el {e(r["fecha"])}</small></div>'
            for r in hist_rows
        ) or '<p class="hint">Aún no has realizado canjes.</p>'

        content = (
            f'<section style="margin-bottom:18px"><h2>🎒 Mi inventario ({len(inv_rows)})</h2>'
            f'<div class="shop-grid">{"".join(inv_cards) or "<div class=card><p class=hint>Tu inventario está vacío. Visita la Tienda para adquirir pociones, poderes o recompensas.</p></div>"}</div></section>'
            f'<section class="card"><h2>📜 Historial de canjes</h2>{hist_html}</section>'
        )
    else:
        sub_html = "".join(
            f'<a class="tab-btn {"active" if st == subtab else ""}" href="/tienda?sub={e(st)}">{e(st)}</a>'
            for st in SUBTABS
        )

        items = db.execute(
            """SELECT p.*, COALESCE(pg.tipo, 'Recompensas') AS tipo,
                      COALESCE(pg.pixel_icon, 'cofre') AS pixel_icon,
                      COALESCE(pg.descripcion, '') AS descripcion
               FROM premios p
               LEFT JOIN premios_rpg pg ON pg.premio_id = p.id
               WHERE COALESCE(pg.tipo, 'Recompensas') = ?
               ORDER BY p.coste, p.nombre""",
            (subtab,),
        ).fetchall()

        cards = []
        if subtab == "Recompensas":
            cards.append(
                f'<button type="button" class="shop-card add-reward-card" onclick="openModal(\'newRewardModal\')">'
                f'<div style="font-size:2rem;color:var(--accent)">＋</div>'
                f'<strong>Añadir nueva recompensa</strong>'
                f'<small>Crea premios personalizados con su precio en monedas</small>'
                f'</button>'
            )

        for r in items:
            can_buy = state["monedas"] >= r["coste"]
            if can_buy:
                action = form_html(
                    "/canjear",
                    f'<input type="hidden" name="premio" value="{e(r["id"])}">'
                    f'<input type="hidden" name="id" value="{uuid4()}">',
                    f'Comprar · {r["coste"]}',
                )
            else:
                action = f'<small>Te faltan {r["coste"] - state["monedas"]} monedas</small>'

            cards.append(
                f'<article class="shop-card">'
                f'<div style="display:flex;align-items:center;gap:12px">'
                f'<div class="task-icon-box">{pixel_svg(r["pixel_icon"], 30)}</div>'
                f'<div><h3 style="margin:0">{e(r["nombre"])}</h3>'
                f'<span class="price-tag">{pixel_svg("moneda", 15)} {r["coste"]} monedas</span></div>'
                f'</div>'
                f'<small>{e(r["descripcion"] or "Premio personalizado")}</small>'
                f'{action}</article>'
            )

        content = (
            f'<div class="tab-bar">{sub_html}</div>'
            f'<div class="shop-grid">{"".join(cards)}</div>'
        )

    icon_opts = "".join(f'<option value="{k}">{em} {lbl}</option>' for k, lbl, em in PIXEL_ICONS)
    modal_campos = f"""
      <input type="hidden" name="id" value="{uuid4()}">
      <label>Nombre de la recompensa
        <input type="text" name="nombre" required maxlength="64" placeholder="Ej. Tarde de cine, Postre favorito">
      </label>
      <div class="form-grid">
        <label>Coste en monedas
          <input type="number" name="coste" value="50" min="1" max="99999" required>
        </label>
        <label>Categoría de tienda
          <select name="tipo">
            <option value="Recompensas">Recompensas</option>
            <option value="Recompensas del poder">Recompensas del poder</option>
            <option value="Consumibles">Consumibles</option>
          </select>
        </label>
      </div>
      <label>Ícono Pixel Art<select name="pixel_icon">{icon_opts}</select></label>
      <label>Descripción breve
        <input type="text" name="descripcion" maxlength="140" placeholder="Disfrutar un momento libre sin culpa">
      </label>
      <div style="margin-top:14px"></div>
    """
    modal = f"""
<div class="modal-backdrop" id="newRewardModal" role="dialog" aria-modal="true" aria-labelledby="newRewardTitle">
  <div class="modal-box">
    <button type="button" class="close-x" onclick="closeModal('newRewardModal')" aria-label="Cerrar">✕</button>
    <h2 id="newRewardTitle">🧰 Añadir Nueva Recompensa</h2>
    {form_html("/premio", modal_campos, "Guardar en la tienda")}
  </div>
</div>"""

    return f'<h1>Tienda &amp; <em>Recompensas</em></h1>{header}{content}{modal}', ""

# === planner.py ===
"""Vista 4: Planificador Circular de Tiempo (Time Blocking 24h) + Temporizador de Enfoque."""

from datetime import date, datetime, timedelta
import json
import math
import time
from uuid import uuid4


MESES_ES = (
    "enero", "febrero", "marzo", "abril", "mayo", "junio",
    "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre",
)


def fmt_fecha_es(f_str):
    d = date.fromisoformat(f_str)
    return f"{d.day} de {MESES_ES[d.month - 1]} de {d.year}"


def fmt_12h(min_total):
    min_mod = min_total % 1440
    h24, m = divmod(min_mod, 60)
    suf = "a. m." if h24 < 12 else "p. m."
    h12 = h24 % 12 or 12
    extra = " (+1)" if min_total >= 1440 else ""
    return f"{h12:02d}:{m:02d} {suf}{extra}"


def _arc_path(cx, cy, r, start_deg, end_deg):
    """Genera un arco SVG desde las 12 en punto (0 deg = 00:00)."""
    # Evitar arco degenerado de 360 grados exactos
    span = min(359.5, max(1.5, end_deg - start_deg))
    a1 = math.radians(start_deg - 90)
    a2 = math.radians(start_deg + span - 90)
    x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
    x2, y2 = cx + r * math.cos(a2), cy + r * math.sin(a2)
    large = 1 if span > 180 else 0
    return f"M {x1:.2f} {y1:.2f} A {r} {r} 0 {large} 1 {x2:.2f} {y2:.2f}"


def render_planner_view(db, q, hoy, state):

    f = fecha_valida(q.get("fecha", hoy))
    d_obj = date.fromisoformat(f)
    prev_d = (d_obj - timedelta(days=1)).isoformat()
    next_d = (d_obj + timedelta(days=1)).isoformat()

    tareas = del_dia(db, f)
    clases = bloques_dia(db, f)

    # Unificar bloques programados para la rueda de 24h
    blocks = []
    for t in tareas:
        if t["hora"]:
            ini = hmin(t["hora"])
            dur = t["minutos"]
            blocks.append(
                {
                    "id": t["id"],
                    "kind": "mission",
                    "titulo": t["nombre"],
                    "categoria": t["area"],
                    "habilidad": t["habilidad"],
                    "color": AREA_COLORS.get(t["area"], "#4ADE80"),
                    "icon": t.get("pixel_icon", "estrella"),
                    "inicio_min": ini,
                    "fin_min": ini + dur,
                    "duracion": dur,
                    "rango_12h": f"{fmt_12h(ini)} - {fmt_12h(ini + dur)}",
                    "rango_24h": f"{t['hora']} – {(ini + dur) // 60 % 24:02d}:{(ini + dur) % 60:02d}",
                    "pendiente": pendiente(t) and not vencida(t),
                }
            )
    for b in clases:
        ini = hmin(b["inicio"])
        fin = hmin(b["fin"])
        dur = max(15, fin - ini)
        blocks.append(
            {
                "id": b["id"],
                "kind": "class",
                "titulo": f"{b['nombre']} ({b['lugar'] or 'Clase'})",
                "categoria": "Académico",
                "habilidad": "Conocimiento",
                "color": "#38BDF8",
                "icon": "libro",
                "inicio_min": ini,
                "fin_min": fin,
                "duracion": dur,
                "rango_12h": f"{fmt_12h(ini)} - {fmt_12h(fin)}",
                "rango_24h": f"{b['inicio']} – {b['fin']}",
                "pendiente": False,
            }
        )
    blocks.sort(key=lambda x: x["inicio_min"])

    # Elegir actividad destacada (siguiente o actual según la hora del día)
    now = datetime.now()
    now_min = now.hour * 60 + now.minute
    active_blk = next((b for b in blocks if b["fin_min"] > now_min), blocks[0] if blocks else None)

    # Construir SVG del reloj de 24 horas
    cx = cy = 140
    ring_r = 112
    ticks = []
    for hr in range(24):
        ang = math.radians(hr * 15 - 90)
        x1, y1 = cx + 92 * math.cos(ang), cy + 92 * math.sin(ang)
        x2, y2 = cx + 98 * math.cos(ang), cy + 98 * math.sin(ang)
        ticks.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="var(--line)" stroke-width="1.5"/>')
        if hr % 3 == 0:
            lx, ly = cx + 132 * math.cos(ang), cy + 132 * math.sin(ang) + 4
            ticks.append(
                f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="middle" fill="var(--mute)" font-size="10" font-weight="700">{hr:02d}</text>'
            )

    arcs = []
    for idx, b in enumerate(blocks):
        s_deg = b["inicio_min"] / 4.0
        e_deg = min(360.0, b["fin_min"] / 4.0)
        path_d = _arc_path(cx, cy, ring_r, s_deg, e_deg)
        arcs.append(
            f'<path class="clock-arc" d="{path_d}" fill="none" stroke="{b["color"]}" '
            f'stroke-width="22" stroke-linecap="butt" data-blk-idx="{idx}" '
            f'onclick="selectBlock({idx})"><title>{e(b["titulo"])} ({e(b["rango_24h"])})</title></path>'
        )

    # Manecilla de hora actual
    now_ang = math.radians((now_min / 4.0) - 90)
    nx, ny = cx + 124 * math.cos(now_ang), cy + 124 * math.sin(now_ang)
    now_hand = f'<line x1="{cx}" y1="{cy}" x2="{nx:.1f}" y2="{ny:.1f}" stroke="var(--gold)" stroke-width="2" stroke-dasharray="3 2"/>'

    center_range = active_blk["rango_12h"] if active_blk else f"{fmt_12h(now_min)} - {fmt_12h(now_min + 1440)}"
    center_sub = active_blk["titulo"] if active_blk else "Día libre disponible"

    # Selector de fecha superior
    date_bar = (
        f'<div class="card" style="display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:10px">'
        f'<div style="display:flex;align-items:center;gap:8px">'
        f'<a class="icon-btn" href="/planificador?fecha={prev_d}" title="Día anterior">◀</a>'
        f'<strong style="font-size:1.05rem">{e(fmt_fecha_es(f))}</strong>'
        f'<a class="icon-btn" href="/planificador?fecha={next_d}" title="Día siguiente">▶</a>'
        f'</div>'
        f'<form method="get" action="/planificador" style="display:flex;gap:8px;align-items:center">'
        f'<input type="date" name="fecha" value="{f}" style="margin:0;width:auto;padding:7px 10px">'
        f'<button class="btn soft btn-sm">Ir</button>'
        f'<a class="btn soft btn-sm" href="/planificador?fecha={hoy}">Hoy</a>'
        f'</form>'
        f'</div>'
    )

    # Temporizador activo
    focus = db.execute("SELECT nombre, termina FROM enfoque WHERE id=1").fetchone()
    now_ts = int(time.time())
    focus_banner = ""
    if focus and focus["termina"] > now_ts:
        focus_banner = (
            f'<div class="notice" style="display:flex;justify-content:space-between;align-items:center">'
            f'<span>⏳ Enfoque activo: <strong>{e(focus["nombre"])}</strong></span>'
            f'<strong id="plannerFocusTimer" data-fin="{focus["termina"]}" style="font-size:1.15rem">--:--</strong>'
            f'</div>'
        )

    # Tarjeta destacada debajo del reloj + botones ▶ Empezar ahora, ✨ Magia, +
    _, magic_task, magic_hora = planificar(db, f)
    magic_btn = (
        form_html(
            "/agendar",
            f'<input type="hidden" name="mision" value="{e(magic_task["id"])}">'
            f'<input type="hidden" name="fecha" value="{f}">',
            "✨ Magia",
            cls="btn soft",
        )
        if magic_task and magic_hora and f == hoy
        else '<button type="button" class="btn soft" onclick="openModal(\'fateModal\')">✨ Magia</button>'
    )

    if active_blk:
        start_btn = (
            form_html(
                "/enfocar",
                f'<input type="hidden" name="mision" value="{e(active_blk["id"])}">',
                "▶ Empezar ahora",
                cls="btn btn-primary",
            )
            if active_blk["kind"] == "mission" and active_blk["pendiente"] and f == hoy
            else '<a class="btn btn-primary" href="/?cat=Todo">▶ Ir a checklist</a>'
        )
        active_card = (
            f'<div class="card" id="activeBlockCard" style="border-left:4px solid {active_blk["color"]}">'
            f'<div style="display:flex;align-items:center;gap:12px">'
            f'<div class="task-icon-box" id="activeBlkIcon">{pixel_svg(active_blk["icon"], 28)}</div>'
            f'<div style="flex:1;min-width:0">'
            f'<small id="activeBlkCat">{e(active_blk["categoria"])} · {e(active_blk["rango_24h"])}</small>'
            f'<h3 id="activeBlkTitle" style="margin:2px 0">{e(active_blk["titulo"])}</h3>'
            f'<small id="activeBlkDur">Duración: {horas_fmt(active_blk["duracion"])}</small>'
            f'</div></div>'
            f'<div style="display:flex;gap:8px;flex-wrap:wrap;margin-top:14px">'
            f'{start_btn}{magic_btn}'
            f'<button type="button" class="btn soft" onclick="openModal(\'newBlockModal\')">＋ Bloque</button>'
            f'</div></div>'
        )
    else:
        active_card = (
            f'<div class="card"><h3>Sin bloques con hora para este día</h3>'
            f'<p class="hint">Usa Magia para acomodar una misión automáticamente o pulsa ＋ para agendar un bloque.</p>'
            f'<div style="display:flex;gap:8px;flex-wrap:wrap;margin-top:10px">'
            f'{magic_btn}<button type="button" class="btn btn-primary" onclick="openModal(\'newBlockModal\')">＋ Añadir bloque</button>'
            f'</div></div>'
        )

    clock_col = (
        f'<div class="clock-card">'
        f'<h2>Reloj Visual 24 Horas</h2>'
        f'<div class="clock-wrap">'
        f'<svg class="clock-svg" viewBox="0 0 280 280">'
        f'<circle cx="{cx}" cy="{cy}" r="{ring_r}" fill="none" stroke="var(--surface)" stroke-width="22"/>'
        f'{"".join(ticks)}{"".join(arcs)}{now_hand}'
        f'</svg>'
        f'<div class="clock-center">'
        f'<div class="clock-range" id="clockCenterRange">{e(center_range)}</div>'
        f'<div class="clock-sub" id="clockCenterSub">{e(center_sub[:38])}</div>'
        f'</div>'
        f'</div>'
        f'<small>Toca un bloque de color en el reloj para inspeccionarlo</small>'
        f'</div>'
    )

    timeline_rows = "".join(
        f'<div class="entry" style="display:flex;align-items:center;gap:10px;cursor:pointer" onclick="selectBlock({idx})">'
        f'<span class="cat-dot" style="background:{b["color"]}"></span>'
        f'<div style="flex:1"><strong>{e(b["rango_24h"])}</strong> · {e(b["titulo"])}'
        f'<br><small>{e(b["categoria"])} · {horas_fmt(b["duracion"])}</small></div>'
        f'</div>'
        for idx, b in enumerate(blocks)
    ) or '<p class="hint">No hay actividades programadas con hora para esta fecha.</p>'

    sin_hora = [t for t in tareas if not t["hora"]]
    sin_hora_html = "".join(
        f'<div class="entry"><strong>{e(t["nombre"])}</strong> <small>· {t["minutos"]} min · {e(t["area"])}</small></div>'
        for t in sin_hora
    )

    right_col = (
        active_card
        + f'<section class="card"><h2>Bloques del día ({len(blocks)})</h2>{timeline_rows}</section>'
        + (f'<section class="card"><h3>Tareas flexibles (sin hora fija)</h3>{sin_hora_html}</section>' if sin_hora else "")
        + f'<section class="card"><div class="row"><div><strong>Calendario &amp; Horario escolar</strong>'
          f'<br><small>Importa tus próximos 30 días o gestiona tu horario semanal.</small></div>'
          f'<div style="display:flex;gap:8px;flex-wrap:wrap">'
          f'<a class="btn soft btn-sm" href="/agenda.ics">⬇ Exportar .ics</a>'
          f'<a class="btn soft btn-sm" href="/horario">🗓️ Horario</a>'
          f'</div></div></section>'
    )

    # Modal rápido para añadir bloque de tiempo
    skills = [r[0] for r in db.execute("SELECT nombre FROM habilidades ORDER BY nombre").fetchall()]
    skill_opts = "".join(f'<option value="{e(s)}">{e(s)}</option>' for s in skills)
    area_opts = "".join(f'<option value="{e(a)}">{e(a)}</option>' for a in AREAS)
    icon_opts = "".join(f'<option value="{k}">{em} {lbl}</option>' for k, lbl, em in PIXEL_ICONS)
    modal_campos = f"""
      <input type="hidden" name="id" value="{uuid4()}">
      <input type="hidden" name="inicio" value="{f}">
      <input type="hidden" name="fin" value="">
      <input type="hidden" name="frecuencia" value="Una vez">
      <input type="hidden" name="dificultad" value="Media">
      <input type="hidden" name="xp" value="20">
      <input type="hidden" name="monedas" value="15">
      <input type="hidden" name="energia" value="-10">
      <input type="hidden" name="vida" value="5">
      <input type="hidden" name="plazo" value="">
      <label>Actividad programada
        <input type="text" name="nombre" required maxlength="64" placeholder="Ej. Gimnasio, Lectura técnica">
      </label>
      <div class="form-grid">
        <label>Categoría<select name="area">{area_opts}</select></label>
        <label>Habilidad<select name="habilidad">{skill_opts}</select></label>
        <label>Hora de inicio<input type="time" name="hora" value="09:35" required></label>
        <label>Duración (minutos)<input type="number" name="minutos" value="60" min="5" max="720" required></label>
      </div>
      <label>Ícono Pixel Art<select name="pixel_icon">{icon_opts}</select></label>
      <div style="margin-top:14px"></div>
    """
    modal = f"""
<div class="modal-backdrop" id="newBlockModal" role="dialog" aria-modal="true" aria-labelledby="newBlockTitle">
  <div class="modal-box">
    <button type="button" class="close-x" onclick="closeModal('newBlockModal')" aria-label="Cerrar">✕</button>
    <h2 id="newBlockTitle">◷ Nuevo Bloque en el Planificador</h2>
    {form_html("/crear-mision", modal_campos, "Añadir al reloj de 24h")}
  </div>
</div>"""

    extra_js = f"""
<script>
const PLANNER_BLOCKS = {json.dumps(blocks, ensure_ascii=False)};
function selectBlock(idx){{
  const b = PLANNER_BLOCKS[idx];
  if(!b) return;
  const r = document.getElementById('clockCenterRange'); if(r) r.textContent = b.rango_12h;
  const s = document.getElementById('clockCenterSub'); if(s) s.textContent = b.titulo.slice(0,38);
  const t = document.getElementById('activeBlkTitle'); if(t) t.textContent = b.titulo;
  const c = document.getElementById('activeBlkCat'); if(c) c.textContent = b.categoria + ' · ' + b.rango_24h;
  const d = document.getElementById('activeBlkDur'); if(d) d.textContent = 'Duración: ' + Math.floor(b.duracion/60) + ' h ' + String(b.duracion%60).padStart(2,'0') + ' min';
  const card = document.getElementById('activeBlockCard'); if(card) card.style.borderLeftColor = b.color;
}}
const pt = document.getElementById('plannerFocusTimer');
if(pt){{
  const upd = ()=>{{
    const rem = Math.max(0, Number(pt.dataset.fin) - Math.floor(Date.now()/1000));
    pt.textContent = rem ? Math.floor(rem/60)+'m '+String(rem%60).padStart(2,'0')+'s' : '¡Sesión terminada!';
  }};
  upd(); setInterval(upd, 1000);
}}
</script>
"""
    body = (
        f'<h1>Planificador <em>24 Horas</em></h1>'
        + date_bar
        + focus_banner
        + f'<div class="planner-layout">{clock_col}<div>{right_col}</div></div>'
        + modal
    )
    return body, extra_js

# === profile.py ===
"""Vista 5: Perfil de Usuario RPG + Galería y Editor Modular de Avatar (Mujer, Hombre y Neutro)."""

import json



def render_profile_view(db, state, avatar_cfg):
    top_cards = []
    for s in state["top_skills"]:
        top_cards.append(
            f'<article class="skill-card" style="padding:14px">'
            f'<span class="rank-badge-num">{s["rank_pos"]}</span>'
            f'<div style="display:flex;align-items:center;gap:10px">'
            f'<div class="task-icon-box" style="width:42px;height:42px">{pixel_svg(s["pixel_icon"], 28)}</div>'
            f'<div><h3 style="margin:0">{e(s["nombre"])}</h3>'
            f'<small style="color:var(--accent);font-weight:800">Nivel {s["nivel"]}</small></div>'
            f'</div>'
            f'<div class="skill-badges" style="margin-top:4px">'
            f'<span class="medal-pill" style="color:{e(s["medalla_color"])}">{pixel_svg("medalla", 15)} {e(s["medalla"])}</span>'
            f'<span class="streak-pill">{pixel_svg("fuego", 14)} {s["racha"]} días</span>'
            f'</div>'
            f'</article>'
        )

    buffs = []
    if state["escudo_activo"]:
        buffs.append('<span class="freq-badge">🛡️ Escudo de Racha activo</span>')
    if state["critico_activo"]:
        buffs.append('<span class="freq-badge" style="background:rgba(245,158,11,0.2);color:var(--gold)">🔥 Amuleto Crítico activo</span>')
    if state["xp_boost_activo"]:
        buffs.append('<span class="freq-badge">📚 Aura +25% XP activa</span>')
    buffs_html = f'<div class="chips" style="margin:8px 0 0">{"".join(buffs)}</div>' if buffs else ""

    hero = (
        f'<section class="profile-hero">'
        f'<div class="avatar-frame">{avatar_svg(avatar_cfg, 100)}</div>'
        f'<div style="min-width:0">'
        f'<div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap">'
        f'<h1 style="margin:0;font-size:1.6rem">{e(avatar_cfg["nombre"])}</h1>'
        f'<span class="freq-badge">{e(avatar_cfg.get("rango", "Aventurero"))}</span>'
        f'<span class="freq-badge">{e(avatar_cfg.get("genero", "Mujer"))}</span>'
        f'</div>'
        f'<small>Tema activo: <strong>{e(avatar_cfg["tema"])}</strong> · '
        f'{pixel_svg("moneda", 14)} <strong>{e(state["monedas_fmt"])} monedas</strong></small>'
        f'{buffs_html}'
        f'</div>'
        f'<div style="display:flex;gap:8px;flex-wrap:wrap">'
        f'<a class="btn btn-primary" href="/avatar">🎨 Editor de Avatar</a>'
        f'<button type="button" class="btn soft" onclick="openModal(\'settingsModal\')" title="Ajustes">⚙ Ajustes</button>'
        f'</div>'
        f'</section>'
    )

    bars_card = (
        f'<section class="card">'
        f'<div class="card-header"><h2 style="margin:0">Estadísticas RPG</h2>'
        f'<span class="freq-badge">Nivel {state["nivel"]}</span></div>'
        + rpg_bar(f"Nivel {state['nivel']} · Experiencia", state["xp_actual"], state["xp_siguiente"], "xp", "estrella")
        + rpg_bar("Salud / Vida", state["vida"], 100, "hp", "corazon")
        + rpg_bar("Energía", state["energia"], 100, "en", "rayo")
        + '</section>'
    )

    top_section = (
        f'<section class="card">'
        f'<div class="card-header"><h2 style="margin:0">🏆 Habilidades Principales (Top 3)</h2>'
        f'<a href="/habilidades">Ver todas →</a></div>'
        f'<div class="top-skills-row">{"".join(top_cards)}</div>'
        f'</section>'
    )

    return f'{hero}{bars_card}{top_section}', ""


EDITOR_TABS = (
    ("vello_facial", "vello_color", "Vello facial / Maquillaje"),
    ("ropa", "ropa_color", "Ropa"),
    ("piercings", "piercing_color", "Piercings"),
    ("extras", "extras_color", "Extras"),
    ("sombreros", "sombrero_color", "Sombreros"),
    ("piel", "piel_color", "Piel"),
    ("pelo", "pelo_color", "Cabello"),
)


def render_avatar_editor_view(db, q, avatar_cfg):
    active_tab = q.get("tab", "vello_facial")
    valid_keys = {t[0] for t in EDITOR_TABS}
    if active_tab not in valid_keys:
        active_tab = "vello_facial"

    # Galería rápida de presets (Mujer, Hombre y Neutro)
    preset_cards = []
    for idx, pr in enumerate(AVATAR_PRESETS):
        preset_cards.append(
            f'<button type="button" class="chip-btn" style="flex-direction:column;padding:10px;border-radius:16px;min-width:118px" '
            f'onclick="applyAvatarPreset({idx})">'
            f'{avatar_svg(pr, 54)}'
            f'<strong style="font-size:0.78rem;color:var(--ink)">{e(pr["etiqueta"])}</strong>'
            f'<span class="freq-badge" style="font-size:0.68rem">{e(pr["genero"])}</span>'
            f'</button>'
        )

    gender_btns = "".join(
        f'<button type="button" class="chip-btn {"chosen" if avatar_cfg.get("genero", "Mujer") == g else ""}" '
        f'data-gender="{e(g)}" onclick="setAvatarGender(\'{e(g)}\', this)">{e(g)}</button>'
        for g in AVATAR_OPTIONS["genero"]
    )

    tabs_html = "".join(
        f'<button type="button" class="tab-btn {"active" if key == active_tab else ""}" '
        f'data-ed-tab="{key}" onclick="switchAvatarTab(\'{key}\')">{e(label)}</button>'
        for key, _, label in EDITOR_TABS
    )

    panels_html = []
    for opt_key, col_key, label in EDITOR_TABS:
        display = "block" if opt_key == active_tab else "none"
        opts = "".join(
            f'<button type="button" class="chip-btn {"chosen" if avatar_cfg.get(opt_key) == opt else ""}" '
            f'data-field="{opt_key}" data-val="{e(opt)}" '
            f'onclick="setAvatarProp(\'{opt_key}\', \'{e(opt)}\', this)">{e(opt)}</button>'
            for opt in AVATAR_OPTIONS[opt_key]
        )
        swatches = "".join(
            f'<button type="button" class="swatch {"active" if avatar_cfg.get(col_key) == col else ""}" '
            f'style="background:{col}" data-field="{col_key}" data-val="{col}" '
            f'onclick="setAvatarColor(\'{col_key}\', \'{col}\', this)" aria-label="Color {col}"></button>'
            for col in AVATAR_PALETTES[opt_key]
        )
        panels_html.append(
            f'<div class="ed-panel" id="panel-{opt_key}" style="display:{display}">'
            f'<h3>Estilo de {e(label)}</h3>'
            f'<div class="chips" style="margin-top:8px">{opts}</div>'
            f'<h3 style="margin-top:12px">Paleta de colores</h3>'
            f'<div class="swatch-row">{swatches}</div>'
            f'</div>'
        )

    hidden_inputs = "".join(
        f'<input type="hidden" name="{k}" id="inp_{k}" value="{e(avatar_cfg.get(k, ""))}">'
        for k in (
            "genero", "piel", "piel_color", "pelo", "pelo_color",
            "vello_facial", "vello_color", "ropa", "ropa_color",
            "piercings", "piercing_color", "extras", "extras_color",
            "sombreros", "sombrero_color",
        )
    )
    tema_opts = "".join(
        f'<option value="{e(t)}" {"selected" if t == avatar_cfg["tema"] else ""}>{e(t)}</option>'
        for t in TEMAS
    )

    form_fields = f"""
      {hidden_inputs}
      <div class="form-grid">
        <label>Nombre del jugador
          <input type="text" name="nombre" required maxlength="64" value="{e(avatar_cfg["nombre"])}">
        </label>
        <label>Título / Rango
          <input type="text" name="rango" required maxlength="40" value="{e(avatar_cfg.get("rango", "Aventurero"))}">
        </label>
      </div>
      <label>Tema visual<select name="tema">{tema_opts}</select></label>
      <div style="margin-top:14px"></div>
    """

    body = (
        f'<div class="row" style="margin-bottom:14px">'
        f'<div><h1>Editor de <em>Avatar Pixel Art</em></h1>'
        f'<small>Elige estilos para Mujer, Hombre o Neutro y personaliza cada capa en 16-bit.</small></div>'
        f'<a class="btn soft" href="/perfil">← Volver al Perfil</a>'
        f'</div>'
        f'<section class="card">'
        f'<h2>🎭 Galería de Avatares (Mujer, Hombre y Todo Estilo)</h2>'
        f'<div class="chips" style="flex-wrap:nowrap;overflow-x:auto;padding-bottom:6px">{"".join(preset_cards)}</div>'
        f'</section>'
        f'<div class="avatar-editor-grid">'
        f'<section class="card" style="text-align:center">'
        f'<div class="avatar-frame" id="avatarPreviewBox" style="width:164px;height:164px;margin:0 auto 12px">'
        f'{avatar_svg(avatar_cfg, 152, "avatar-svg")}'
        f'</div>'
        f'<strong>{e(avatar_cfg["nombre"])}</strong><br>'
        f'<small>{e(avatar_cfg.get("rango", ""))}</small>'
        f'<div style="margin-top:12px"><small style="display:block;margin-bottom:6px">Estilo de rostro / silueta</small>'
        f'<div class="chips" style="justify-content:center;margin:0">{gender_btns}</div></div>'
        f'</section>'
        f'<section class="card">'
        f'<div class="tab-bar">{tabs_html}</div>'
        f'{"".join(panels_html)}'
        f'<hr style="border:0;border-top:1px solid var(--line);margin:16px 0">'
        f'{form_html("/guardar-avatar", form_fields, "💾 Guardar Avatar y Perfil")}'
        f'</section>'
        f'</div>'
    )

    extra_js = f"""
<script>
const AVATAR_CFG = {json.dumps(avatar_cfg, ensure_ascii=False)};
const AVATAR_PRESETS = {json.dumps(AVATAR_PRESETS, ensure_ascii=False)};

function switchAvatarTab(tab){{
  document.querySelectorAll('[data-ed-tab]').forEach(b => b.classList.toggle('active', b.dataset.edTab === tab));
  document.querySelectorAll('.ed-panel').forEach(p => p.style.display = (p.id === 'panel-'+tab) ? 'block' : 'none');
}}

function setAvatarGender(g, btn){{
  AVATAR_CFG.genero = g;
  const inp = document.getElementById('inp_genero'); if(inp) inp.value = g;
  document.querySelectorAll('[data-gender]').forEach(b => b.classList.toggle('chosen', b.dataset.gender === g));
  renderLiveAvatar();
}}

function applyAvatarPreset(idx){{
  const p = AVATAR_PRESETS[idx];
  if(!p) return;
  const keys = ['genero','piel','piel_color','pelo','pelo_color','vello_facial','vello_color','ropa','ropa_color','piercings','piercing_color','extras','extras_color','sombreros','sombrero_color'];
  keys.forEach(k => {{
    AVATAR_CFG[k] = p[k];
    const inp = document.getElementById('inp_'+k); if(inp) inp.value = p[k];
  }});
  document.querySelectorAll('[data-gender]').forEach(b => b.classList.toggle('chosen', b.dataset.gender === p.genero));
  document.querySelectorAll('[data-field]').forEach(b => {{
    const f = b.dataset.field, v = b.dataset.val;
    if(b.classList.contains('chip-btn')) b.classList.toggle('chosen', AVATAR_CFG[f] === v);
    if(b.classList.contains('swatch')) b.classList.toggle('active', AVATAR_CFG[f] === v);
  }});
  renderLiveAvatar();
  showRpgToast('🎭 Estilo aplicado: <strong>'+p.etiqueta+'</strong>');
}}

function setAvatarProp(field, val, btn){{
  AVATAR_CFG[field] = val;
  const inp = document.getElementById('inp_'+field); if(inp) inp.value = val;
  btn.parentElement.querySelectorAll('.chip-btn').forEach(b => b.classList.remove('chosen'));
  btn.classList.add('chosen');
  renderLiveAvatar();
}}

function setAvatarColor(field, val, btn){{
  AVATAR_CFG[field] = val;
  const inp = document.getElementById('inp_'+field); if(inp) inp.value = val;
  btn.parentElement.querySelectorAll('.swatch').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
  renderLiveAvatar();
}}

function renderLiveAvatar(){{
  const px = {{}};
  function rect(x0,y0,w,h,col){{
    for(let y=y0;y<y0+h;y++) for(let x=x0;x<x0+w;x++) if(x>=0&&x<24&&y>=0&&y<24) px[x+','+y]=col;
  }}
  const gen = AVATAR_CFG.genero || 'Mujer';
  const skin = AVATAR_CFG.piel_color, hair = AVATAR_CFG.pelo_color, fc = AVATAR_CFG.vello_color;
  const cc = AVATAR_CFG.ropa_color, pc = AVATAR_CFG.piercing_color, ec = AVATAR_CFG.extras_color, hc = AVATAR_CFG.sombrero_color;

  rect(7,5,10,10,skin);
  if(gen === 'Mujer'){{ delete px['7,14']; delete px['16,14']; }}
  rect(6,7,1,5,skin); rect(17,7,1,5,skin); rect(10,15,4,2,skin);
  rect(8,9,2,2,'#111827'); rect(14,9,2,2,'#111827'); px['8,9']='#FFFFFF'; px['14,9']='#FFFFFF';
  if(gen === 'Mujer' || gen === 'Neutro'){{ px['7,9']='#111827'; px['16,9']='#111827'; }}
  rect(11,13,2,1, gen === 'Mujer' ? '#D97777' : '#9A4E4E');

  const pl = AVATAR_CFG.pelo;
  if(pl !== 'Rapado'){{
    rect(7,4,10,2,hair); rect(6,5,2,3,hair); rect(16,5,2,3,hair);
    if(pl==='Ondulado'){{ rect(6,3,12,2,hair); rect(5,6,2,6,hair); rect(17,6,2,6,hair); }}
    else if(pl==='Despeinado'){{ rect(7,3,3,2,hair); rect(11,2,3,3,hair); rect(15,3,2,2,hair); }}
    else if(pl==='Largo'||pl==='Melena larga'){{ rect(5,5,2,12,hair); rect(17,5,2,12,hair); rect(7,3,10,2,hair); }}
    else if(pl==='Coleta alta'){{ rect(7,3,10,2,hair); rect(10,1,4,2,hair); rect(17,4,3,4,hair); rect(18,8,2,5,hair); }}
    else if(pl==='Moño doble'){{ rect(7,4,10,2,hair); rect(4,2,3,3,hair); rect(17,2,3,3,hair); rect(5,6,2,5,hair); rect(17,6,2,5,hair); }}
    else if(pl==='Bob elegante'){{ rect(6,3,12,2,hair); rect(5,5,2,8,hair); rect(17,5,2,8,hair); rect(8,5,5,1,hair); }}
    else if(pl==='Trenzas'){{ rect(6,3,12,2,hair); rect(5,5,2,12,hair); rect(17,5,2,12,hair); px['5,10']='#FBBF24'; px['18,10']='#FBBF24'; }}
  }}
  const vf = AVATAR_CFG.vello_facial;
  if(vf==='Rubor suave'){{ rect(7,11,2,1,fc); rect(15,11,2,1,fc); }}
  else if(vf==='Labial coral') rect(10,13,4,1,fc);
  else if(vf==='Delineado + Rubor'){{ rect(7,11,2,1,fc); rect(15,11,2,1,fc); px['7,8']='#111827'; px['16,8']='#111827'; rect(11,13,2,1,fc); }}
  else if(vf==='Bigote retro') rect(9,12,6,1,fc);
  else if(vf==='Candado'){{ rect(9,12,6,1,fc); rect(10,14,4,2,fc); }}
  else if(vf==='Barba corta'){{ rect(7,13,10,2,fc); rect(9,14,6,2,fc); }}
  else if(vf==='Barba completa'){{ rect(6,11,1,3,fc); rect(17,11,1,3,fc); rect(7,12,10,4,fc); rect(9,15,6,2,fc); }}

  const rp = AVATAR_CFG.ropa;
  if(gen==='Mujer'){{ rect(6,17,12,7,cc); rect(5,18,1,4,cc); rect(18,18,1,4,cc); }}
  else {{ rect(5,17,14,7,cc); rect(4,18,1,5,cc); rect(19,18,1,5,cc); }}

  if(rp==='Vestido Aventurera'){{ rect(10,17,4,2,'#FEF08A'); rect(6,20,12,1,'#78350F'); rect(11,20,2,1,'#FBBF24'); rect(5,22,14,2,cc); }}
  else if(rp==='Falda Escolar RPG'){{ rect(7,17,10,3,'#F8FAFC'); rect(11,18,2,2,cc); rect(6,20,12,4,cc); }}
  else if(rp==='Armadura Valquiria'){{ rect(5,17,3,2,'#E2E8F0'); rect(16,17,3,2,'#E2E8F0'); rect(9,18,6,4,'#F8FAFC'); rect(11,19,2,2,'#FBBF24'); }}
  else if(rp==='Kimono Místico'){{ rect(8,17,8,7,cc); rect(10,17,4,2,'#F8FAFC'); rect(6,20,12,2,'#FACC15'); }}
  else if(rp==='Túnica Aventurero'){{ rect(11,17,2,7,'#FEF08A'); rect(5,20,14,1,'#78350F'); rect(11,20,2,1,'#FBBF24'); }}
  else if(rp==='Sudadera Gamer'){{ rect(8,17,8,2,'#1E293B'); rect(10,19,4,3,'#FFFFFF'); }}
  else if(rp==='Armadura Ligera'){{ rect(5,17,4,3,'#94A3B8'); rect(15,17,4,3,'#94A3B8'); rect(9,18,6,4,'#CBD5E1'); }}
  else if(rp==='Chaqueta Urbana'){{ rect(10,17,4,7,'#0F172A'); rect(11,17,2,7,'#E2E8F0'); }}
  else if(rp==='Capa Mística'){{ rect(4,17,3,7,'#4C1D95'); rect(17,17,3,7,'#4C1D95'); rect(10,17,4,2,'#FACC15'); }}

  const pr = AVATAR_CFG.piercings;
  if(pr==='Aro dorado') px['6,11']=pc;
  else if(pr==='Doble aro'){{ px['6,11']=pc; px['17,11']=pc; }}
  else if(pr==='Aretes estrella'){{ rect(5,11,2,2,pc); rect(17,11,2,2,pc); }}
  else if(pr==='Piercing ceja') px['15,8']=pc;
  else if(pr==='Nostril') px['12,11']=pc;

  const ex = AVATAR_CFG.extras;
  if(ex==='Lazo pixel'){{ rect(6,3,3,2,ec); px['7,4']='#FEF08A'; }}
  else if(ex==='Gafas neón'){{ rect(7,9,4,2,ec); rect(13,9,4,2,ec); rect(11,9,2,1,'#111827'); }}
  else if(ex==='Gafas redondas'){{ rect(7,8,4,3,'#0F172A'); rect(13,8,4,3,'#0F172A'); rect(8,9,2,1,ec); rect(14,9,2,1,ec); rect(11,9,2,1,'#94A3B8'); }}
  else if(ex==='Auriculares'){{ rect(5,7,1,5,ec); rect(18,7,1,5,ec); rect(6,3,12,1,ec); }}
  else if(ex==='Cicatriz épica'){{ px['14,8']=ec; px['15,9']=ec; px['15,11']=ec; px['16,12']=ec; }}
  else if(ex==='Bufanda RPG'){{ rect(6,15,12,2,ec); rect(14,17,3,4,ec); }}

  const ht = AVATAR_CFG.sombreros;
  if(ht==='Tiara estelar'){{ rect(8,3,8,1,hc); rect(11,2,2,2,hc); px['11,2']='#FEF08A'; }}
  else if(ht==='Diadema orejas'){{ rect(7,3,10,1,hc); rect(6,1,2,2,hc); rect(16,1,2,2,hc); }}
  else if(ht==='Boina artista'){{ rect(6,2,11,3,hc); rect(11,1,2,1,hc); }}
  else if(ht==='Gorra pixel'){{ rect(6,3,12,3,hc); rect(15,5,5,1,hc); }}
  else if(ht==='Sombrero mago'){{ rect(4,5,16,1,hc); rect(7,3,10,2,hc); rect(9,1,6,2,hc); rect(7,4,10,1,'#FACC15'); }}
  else if(ht==='Corona dorada'){{ rect(7,3,10,2,hc); rect(7,2,2,1,hc); rect(11,1,2,2,hc); rect(15,2,2,1,hc); px['11,3']='#EF4444'; }}
  else if(ht==='Capucha bosque'){{ rect(5,2,14,3,hc); rect(5,4,2,6,hc); rect(17,4,2,6,hc); }}

  const rects = Object.entries(px).map(([k,c])=>{{
    const [x,y] = k.split(',');
    return `<rect x="${{x}}" y="${{y}}" width="1" height="1" fill="${{c}}"/>`;
  }}).join('');
  const box = document.getElementById('avatarPreviewBox');
  if(box) box.innerHTML = `<svg class="avatar-svg" width="152" height="152" viewBox="0 0 24 24" shape-rendering="crispEdges">${{rects}}</svg>`;
}}
</script>
"""
    return body, extra_js

# === more.py ===
"""Módulos base preservados y estilizados: Finanzas, Diario, Ahorro, Sueño, Rutinas, Horario, Tutor IA, Copias."""

from datetime import date
import re
from urllib.parse import urlencode
from uuid import uuid4



def _seleccion(valores, actual):
    return "".join(f'<option{" selected" if v == actual else ""}>{e(v)}</option>' for v in valores)


def _datefield(f, titulo="Fecha"):
    return f'<label>{e(titulo)}<input required type="date" name="fecha" value="{e(f)}"></label>'


def _monto(titulo, placeholder):
    return f'<label>{e(titulo)} (S/)<input required inputmode="decimal" name="monto" placeholder="{placeholder}"></label>'


def _campo(k, titulo, tipo="text", valor="", extra=""):
    return f'<label>{e(titulo)}<input type="{tipo}" name="{k}" value="{e(valor)}" {extra}></label>'


def _select(k, titulo, opciones, actual=""):
    return f'<label>{e(titulo)}<select name="{k}">{_seleccion(opciones, actual)}</select></label>'


def _oculto(k, v):
    return f'<input type="hidden" name="{k}" value="{e(v)}">'


def _lector_archivo(k, imagen=False):
    return (
        f'<label>{"Foto de la tarea" if imagen else "Archivo de horario"}'
        f'<input type="file" data-archivo="{k}" {"accept=\"image/*\" " if imagen else ""}required></label>'
        + _oculto("datos", "")
        + _oculto("archivo_nombre", "")
        + (
            '<label style="display:flex;align-items:center;gap:8px"><input type="checkbox" name="autoia" value="1"> '
            'Enviar esta foto a OpenAI y pedir al tutor que la revise al guardar</label>'
            if imagen
            else ""
        )
        + '<small>'
        + (
            "La imagen se reduce en el dispositivo."
            if imagen
            else "Hasta 8 MB por archivo. Puedes revisar las filas antes de crear avisos."
        )
        + "</small>"
    )


JS_ARCHIVOS = r"""<script>
for(const input of document.querySelectorAll('[data-archivo]')){
 const form=input.form,btn=form.querySelector('button');
 input.onchange=async()=>{
  const f=input.files[0];form.elements.datos.value='';if(!f)return;btn.disabled=true;
  try{let b=f;if(input.accept==='image/*'){
   const u=URL.createObjectURL(f),im=new Image();try{im.src=u;await im.decode();let s=Math.min(1,1100/Math.max(im.width,im.height));
   const c=document.createElement('canvas');c.width=Math.max(1,Math.round(im.width*s));c.height=Math.max(1,Math.round(im.height*s));c.getContext('2d').drawImage(im,0,0,c.width,c.height);
   b=await new Promise(r=>c.toBlob(r,'image/jpeg',.76));}finally{URL.revokeObjectURL(u)}
  }if(!b||b.size>8*1024*1024)throw Error('Elige un archivo de hasta 8 MB.');
  const s=await new Promise((r,j)=>{const rd=new FileReader();rd.onload=()=>r(rd.result);rd.onerror=j;rd.readAsDataURL(b)});
  form.elements.datos.value=s.split(',')[1];form.elements.archivo_nombre.value=f.name;
  }catch(err){alert(err.message||'No se pudo leer el archivo.')}finally{btn.disabled=false}
 };form.addEventListener('submit',ev=>{if(!form.elements.datos.value){ev.preventDefault();alert('Selecciona un archivo legible.')}})
}</script>"""


def render_menu_view():
    grupos = [
        ("Finanzas y Metas", "💰", [("/operaciones", "Anotar gasto / ingreso"), ("/registros", "Historial de movimientos"), ("/ahorro", "Ahorro y metas"), ("/mes", "Balance del mes")]),
        ("Bienestar y Rutinas", "🌿", [("/diario", "Mi diario personal"), ("/descanso", "Registro de sueño"), ("/cuidados", "Rutinas y evidencias")]),
        ("Organización y Extras", "🗓️", [("/horario", "Horario semanal y avisos"), ("/tutor", "Tutor IA en vivo"), ("/copias", "Copias de seguridad JSON/SQLite")]),
        ("Atajos RPG", "⚔️", [("/", "Tareas de hoy"), ("/habilidades", "Habilidades"), ("/tienda", "Tienda y recompensas"), ("/planificador", "Planificador 24h"), ("/perfil", "Perfil y Avatar")]),
    ]
    cards = []
    for title, icon, links in grupos:
        items = "".join(
            f'<div class="entry"><a class="row" href="{url}"><strong>{e(lbl)}</strong><span>↗</span></a></div>'
            for url, lbl in links
        )
        cards.append(f'<section class="card"><h2>{icon} {e(title)}</h2>{items}</section>')
    return f'<h1>Explorar <em>Módulos</em></h1><div class="skills-grid">{"".join(cards)}</div>', ""


def render_operaciones_view(db, q, hoy):
    total = db.execute("SELECT COALESCE(SUM(CASE WHEN tipo='Ingreso' THEN centimos ELSE -centimos END),0) FROM movimientos WHERE fecha<=?", (hoy,)).fetchone()[0]
    gasto = db.execute("SELECT COALESCE(SUM(centimos),0) FROM movimientos WHERE fecha=? AND tipo='Gasto'", (hoy,)).fetchone()[0]
    limite = db.execute("SELECT centimos FROM limites WHERE fecha<=? ORDER BY fecha DESC LIMIT 1", (hoy,)).fetchone()
    pres_txt = f"Presupuesto diario: {soles(limite[0])} · Gastado hoy: {soles(gasto)}" if limite else f"Gastado hoy: {soles(gasto)}"

    tipo = "Ingreso" if q.get("tipo") == "Ingreso" else "Gasto"
    chips = "".join(f'<a class="chip {"chosen" if v == tipo else ""}" href="/operaciones?tipo={v}">{v}</a>' for v in ("Gasto", "Ingreso"))
    campos = (
        f'<input type="hidden" name="tipo" value="{tipo}"><input type="hidden" name="id" value="{uuid4()}">'
        + _monto("Importe", "7,00")
        + _datefield(hoy)
        + _select("categoria", "Categoría", GASTOS if tipo == "Gasto" else INGRESOS, "")
        + _campo("nota", "Detalle opcional", valor="", extra='maxlength="200" placeholder="Por ejemplo, almuerzo en el comedor"')
        + '<div style="margin-top:12px"></div>'
    )
    presupuesto = _monto("Límite diario", "10,00") + _datefield(hoy, "Aplicar desde") + '<div style="margin-top:12px"></div>'
    body = (
        f'<div class="row"><h1>Finanzas <em>personales</em></h1><a class="btn soft" href="/registros">Ver registros →</a></div>'
        f'<div class="card"><div class="row"><div><small>Saldo registrado</small><br><strong style="font-size:1.5rem;color:var(--accent)">{soles(total)}</strong></div>'
        f'<small>{pres_txt}</small></div></div>'
        f'<section class="card"><div class="chips">{chips}</div>{form_html("/movimiento", campos, "Guardar " + tipo.lower())}</section>'
        f'<section class="card" id="presupuesto"><h2>Presupuesto diario</h2><p class="hint">Este límite se aplica cada día desde la fecha elegida hasta que fijes otro.</p>'
        f'{form_html("/limite", presupuesto, "Guardar presupuesto")}</section>'
    )
    return body, ""


def render_registros_view(db, q, hoy):
    mes = q.get("mes", hoy[:7])
    if not re.fullmatch(r"[0-9]{4}-(?:0[1-9]|1[0-2])", mes):
        mes = hoy[:7]
    tipo = q.get("tipo", "Todos")
    if tipo not in ("Gasto", "Ingreso"):
        tipo = "Todos"
    filas = list(
        db.execute(
            "SELECT * FROM movimientos WHERE substr(fecha,1,7)=? AND (?='Todos' OR tipo=?) ORDER BY fecha DESC,rowid DESC",
            (mes, tipo, tipo),
        )
    )
    resumen = sum(r["centimos"] if r["tipo"] == "Ingreso" else -r["centimos"] for r in filas)
    categorias = [t + " · " + cat for t, lista in (("Ingreso", INGRESOS), ("Gasto", GASTOS)) for cat in lista]
    entradas = []
    for r in filas:
        ingreso = r["tipo"] == "Ingreso"
        valor = soles(r["centimos"] if ingreso else -r["centimos"])
        ed_campos = (
            _oculto("id", r["id"])
            + _select("clase", "Tipo y categoría", categorias, r["tipo"] + " · " + r["categoria"])
            + _campo("monto", "Importe (S/)", valor=f'{r["centimos"] // 100}.{r["centimos"] % 100:02}', extra='required inputmode="decimal"')
            + _datefield(r["fecha"])
            + _campo("nota", "Detalle", valor=r["nota"], extra='maxlength="200"')
            + '<div style="margin-top:10px"></div>'
        )
        entradas.append(
            f'<div class="entry"><div class="row"><b>{e(r["categoria"])}</b>'
            f'<strong style="color:{"var(--accent)" if ingreso else "var(--ink)"}">{valor}</strong></div>'
            f'<small>{e(r["fecha"])} · {r["tipo"]}</small><div>{e(r["nota"])}</div>'
            f'<details><summary style="cursor:pointer;font-size:0.84rem;color:var(--accent)">✎ Editar</summary>'
            f'{form_html("/editar-movimiento", ed_campos, "Guardar cambios")}</details></div>'
        )
    body = (
        f'<div class="row"><h1>Mis <em>movimientos</em></h1><a class="btn soft" href="/operaciones">+ Anotar</a></div>'
        f'<section class="card"><form method="get" action="/registros">'
        f'<div class="form-grid"><label>Mes<input required type="month" name="mes" value="{mes}"></label>'
        f'<label>Tipo<select name="tipo">{_seleccion(("Todos", "Gasto", "Ingreso"), tipo)}</select></label></div>'
        f'<div style="margin-top:12px"><button class="btn-primary">Filtrar</button></div></form></section>'
        f'<section class="card"><h2>Movimientos del mes</h2><p class="hint">{len(filas)} registros · Balance: {soles(resumen)}</p>'
        f'{"".join(entradas) or "<p class=hint>Todavía no hay movimientos en este periodo.</p>"}</section>'
    )
    return body, ""


def render_diario_view(db, q, hoy):
    f = fecha_valida(q.get("fecha", hoy))
    r = db.execute("SELECT * FROM diario WHERE fecha=?", (f,)).fetchone()
    campos = (
        f'<input type="hidden" name="fecha" value="{f}">'
        f'<label>¿Cómo te sientes?<select required name="animo"><option value="">Elige una opción</option>'
        f'{_seleccion(ANIMOS, r["animo"] if r else "")}</select></label>'
        f'<label>¿Cómo te fue?<textarea name="texto" rows="5" maxlength="4000" placeholder="Hoy me pasó…">'
        f'{e(r["texto"] if r else "")}</textarea></label><div style="margin-top:12px"></div>'
    )
    historial = "".join(
        f'<div class="entry"><a href="/diario?fecha={row["fecha"]}">{row["fecha"]}</a> · {e(row["animo"])}</div>'
        for row in db.execute("SELECT fecha, animo FROM diario ORDER BY fecha DESC")
    )
    body = (
        f'<h1>Mi <em>diario personal</em></h1>'
        f'<section class="card"><form method="get" action="/diario">{_datefield(f, "Elegir día")}'
        f'<div style="margin-top:10px"><button class="btn soft">Abrir ese día</button></div></form></section>'
        f'<section class="card"><h2>Mi espacio · {f}</h2>'
        + (f'<p style="color:var(--accent)">{ANIMOS[r["animo"]]}</p>' if r else "")
        + form_html("/nota", campos, "Guardar mi día")
        + '</section><section class="card"><h2>Días guardados</h2>'
        + (historial or '<p class="hint">Tu primera entrada aparecerá aquí.</p>')
        + "</section>"
    )
    return body, ""


def render_ahorro_view(db, hoy):
    balance = dato(db, "SELECT COALESCE(SUM(CASE WHEN tipo='Ingreso' THEN centimos ELSE -centimos END),0) FROM movimientos WHERE fecha<=?", (hoy,))
    reservado = dato(db, "SELECT COALESCE(sum(valor),0) FROM aportes WHERE fecha<=?", (hoy,))
    res_card = (
        f'<section class="card"><h2>Mi dinero disponible</h2>'
        f'<div class="dashboard-grid" style="margin-bottom:8px">'
        f'<div class="widget-card"><small>Saldo registrado</small><strong>{soles(balance)}</strong></div>'
        f'<div class="widget-card"><small>Ya separado</small><strong>{soles(reservado)}</strong></div>'
        f'<div class="widget-card"><small>Sin asignar</small><strong style="color:var(--accent)">{soles(balance - reservado)}</strong></div>'
        f'</div></section>'
    )
    cards = ""
    for r, falta, _ in metas_estado(db, hoy):
        aportado = r["hoy_aportado"]
        dias = max(1, (date.fromisoformat(r["fin"]) - date.fromisoformat(hoy)).days + 1)
        objetivo = r["diaria"] or (falta + aportado + dias - 1) // dias
        pendiente_hoy = min(falta, max(0, objetivo - aportado))
        estado_txt = "Meta total alcanzada" if not falta else ("Meta diaria cumplida" if not pendiente_hoy else "Faltan " + soles(pendiente_hoy) + " para hoy")
        pct = min(100, round(100 * r["reunido"] / r["objetivo"])) if r["objetivo"] else 0
        cards += (
            f'<section class="card"><h2>{e(r["nombre"])}</h2>'
            f'<strong style="font-size:1.4rem;color:var(--accent)">{soles(r["reunido"])}</strong> <small>de {soles(r["objetivo"])} · hasta {r["fin"]}</small>'
            f'<div class="rpg-track" style="margin:8px 0"><div class="rpg-fill xp" style="width:{pct}%"></div></div>'
            f'<p>Meta diaria: <b>{soles(objetivo)}</b> · Ahorrado hoy: {soles(aportado)} · {estado_txt}</p>'
            f'{form_html("/aporte", _oculto("id", str(uuid4())) + _oculto("meta", r["id"]) + _monto("Aporte realizado", "5,00") + _datefield(hoy) + "<div style=margin-top:10px></div>", "Registrar ahorro")}'
            f'</section>'
        )
    nueva_campos = (
        _oculto("id", str(uuid4()))
        + _campo("nombre", "¿Para qué ahorras?", extra='required maxlength="64"')
        + _monto("Meta total", "200,00")
        + _campo("diaria", "Mi meta diaria opcional (S/)", extra='inputmode="decimal"')
        + _datefield(hoy, "Fecha objetivo")
        + '<div style="margin-top:12px"></div>'
    )
    body = f'<h1>Mi <em>ahorro</em></h1>{res_card}{cards}<section class="card"><h2>Nueva meta</h2>{form_html("/meta", nueva_campos, "Crear meta")}</section>'
    return body, ""


def render_descanso_view(db, hoy):
    filas = "".join(
        f'<div class="entry"><b>{r["fecha"]} · {horas_fmt(r["minutos"])}</b><br><small>{r["dormir"]} → {r["despertar"]}</small></div>'
        for r in db.execute("SELECT * FROM noches ORDER BY fecha DESC LIMIT 60")
    )
    campos = (
        _datefield(hoy, "Fecha en que despertaste")
        + _campo("dormir", "Me dormí a las", "time", extra="required")
        + _campo("despertar", "Desperté a las", "time", extra="required")
        + '<div style="margin-top:12px"></div>'
    )
    body = (
        f'<h1>Mi <em>descanso</em></h1>'
        f'<section class="card"><h2>Registrar una noche</h2>{form_html("/noche", campos, "Guardar noche")}</section>'
        f'<section class="card"><h2>Mis últimas noches</h2>{filas or "<p class=hint>Tu primera noche aparecerá aquí.</p>"}</section>'
    )
    return body, ""


def render_rutinas_view(db, hoy):
    s = resumen_mes(db, hoy[:7])
    lista = ""
    for r in db.execute("SELECT * FROM rutinas WHERE fin='' ORDER BY rowid"):
        p = db.execute("SELECT estado FROM pruebas WHERE rutina=? AND fecha=?", (r["id"], hoy)).fetchone()
        lista += (
            f'<section class="card"><h2>{e(r["nombre"])}</h2><p>{e(p[0] if p else "Pendiente de hoy")}</p>'
            + form_html("/evidencia", _oculto("rutina", r["id"]) + _datefield(hoy, "Día de la evidencia") + _lector_archivo("prueba", True) + '<div style="margin-top:10px"></div>', "Adjuntar foto")
            + '<div style="margin-top:8px"></div>'
            + form_html("/pausar", _oculto("rutina", r["id"]), "Finalizar seguimiento diario", cls="btn soft")
            + "</section>"
        )
    hist = ""
    for p in db.execute("SELECT p.*, r.nombre FROM pruebas p JOIN rutinas r ON r.id=p.rutina ORDER BY p.fecha DESC, p.rowid DESC LIMIT 50"):
        ident = _oculto("rutina", p["rutina"]) + _oculto("fecha", p["fecha"])
        img = f'<img loading="lazy" class="evid" src="/foto?{urlencode({"rutina": p["rutina"], "fecha": p["fecha"]})}" alt="Foto adjunta">' if p["foto"] else ""
        revisar = (
            form_html("/analizar-foto", ident, "Enviar foto a IA para revisión")
            + form_html("/evaluar", ident + _select("estado", "Mi revisión", ("Cumplida", "Incumplida")) + _campo("razon", "Motivo", extra='required maxlength="160"') + '<div style="margin-top:10px"></div>', "Guardar revisión personal")
            if img
            else form_html("/evidencia", ident + _lector_archivo("recuperar", True) + '<div style="margin-top:10px"></div>', "Adjuntar evidencia")
        )
        hist += f'<details style="margin-top:10px"><summary style="cursor:pointer">{e(p["nombre"])} · {p["fecha"]} · {p["estado"]}</summary>{img}<p>{e(p["nota"])}</p>{revisar}</details>'

    nueva = form_html("/rutina", _oculto("id", str(uuid4())) + _campo("nombre", "Rutina diaria", extra='required maxlength="64" placeholder="Tender mi cama, Skincare..."') + '<div style="margin-top:10px"></div>', "Activar desde hoy")
    body = (
        f'<h1>Mis <em>rutinas</em></h1>'
        f'<section class="card"><h2>Constancia: {puntos_rutina(db):+} pts</h2><p class="hint">{e(comparacion(db, hoy[:7], s))}</p></section>'
        + lista
        + f'<section class="card"><h2>Añadir rutina diaria</h2>{nueva}</section>'
        + f'<section class="card"><h2>Revisión de evidencias</h2>{hist or "<p class=hint>Tu primera foto aparecerá aquí.</p>"}</section>'
    )
    return body, JS_ARCHIVOS


def render_horario_view(db):
    muestras = "Lun;07:00;08:30;Matemática;Aula 2;10"
    edicion = lambda v, clave="": form_html(
        "/importar",
        _oculto("origen", clave) + f'<label>Día;inicio;fin;actividad;lugar;minutos de aviso<textarea name="filas" rows="4" required placeholder="{muestras}">{e(v)}</textarea></label><div style="margin-top:10px"></div>',
        "Confirmar bloques y avisos",
    )
    rows = "".join(
        f'<div class="entry"><b>{DIAS[r["dia"]]} {r["inicio"]}–{r["fin"]}</b> · {e(r["nombre"])} <small>{e(r["lugar"])}</small>'
        + form_html("/borrar-bloque", _oculto("id", r["id"]), "Quitar bloque", cls="btn soft btn-sm")
        + "</div>"
        for r in db.execute("SELECT * FROM bloques ORDER BY dia, inicio")
    )
    anexos = "".join(
        f'<details><summary>{e(r["nombre"])}</summary>'
        + form_html("/leer-ia", _oculto("id", r["id"]), "Leer horario con IA")
        + edicion(r["borrador"], r["id"])
        + "</details>"
        for r in db.execute("SELECT id, nombre, borrador FROM archivos ORDER BY rowid DESC")
    )
    body = (
        f'<div class="row"><h1>Mi <em>horario</em></h1><a class="btn soft" href="/planificador">← Planificador 24h</a></div>'
        f'<section class="card"><h2>Clases y lugares</h2>{rows or "<p class=hint>Tu semana aparecerá aquí al confirmar bloques.</p>"}</section>'
        f'<section class="card"><h2>Subir archivo de horario</h2>{form_html("/archivo", _oculto("id", str(uuid4())) + _lector_archivo("horario") + "<div style=margin-top:10px></div>", "Guardar y revisar")}{anexos}</section>'
        f'<section class="card"><h2>Escribir o pegar bloques</h2>{edicion("")}</section>'
    )
    return body, JS_ARCHIVOS


def render_tutor_view(db, hoy):
    s = resumen_mes(db, hoy[:7])
    plan_txt, tarea, hora = planificar(db, hoy)
    consejos = [plan_txt]
    if s["noches"]:
        consejos.append(f'Tus {s["noches"]} noches registradas promedian {horas_fmt(s["min_sueno"])}.')
    if s["faltas"]:
        consejos.append(comparacion(db, hoy[:7], s))
    accion = (
        form_html("/agendar", _oculto("mision", tarea["id"]) + _oculto("fecha", hoy), "Reservar este bloque en mi agenda")
        if tarea and hora
        else '<a class="btn soft" href="/">Ir a mis tareas</a>'
    )
    historial = list(db.execute("SELECT * FROM consultas ORDER BY rowid DESC LIMIT 6"))
    chat = ""
    for u in reversed(historial):
        chat += f'<div class="chat-bubble user"><div class="chat-label">Tú · {u["fecha"]}</div>{e(u["pregunta"])}</div>'
        chat += f'<div class="chat-bubble"><div class="chat-label">Tutor IA</div><div class="journal">{e(u["respuesta"])}</div></div>'

    cfg = form_html("/clave", _campo("clave", "Clave API de OpenAI (solo en esta sesión)", "password", extra='autocomplete="off" placeholder="sk-..."') + '<div style="margin-top:10px"></div>', "Guardar clave en sesión")
    preg = form_html("/preguntar", _oculto("id", str(uuid4())) + '<label>Pregunta al tutor<textarea name="pregunta" maxlength="1200" required placeholder="¿Qué quieres organizar hoy?"></textarea></label><div style="margin-top:10px"></div>', "Enviar a la IA en vivo")
    body = (
        f'<h1>Tutor <em>IA en vivo</em></h1>'
        f'<section class="card"><h2>Tu plan de hoy</h2>{"".join("<p>" + e(x) + "</p>" for x in consejos)}{accion}</section>'
        f'<section class="card"><h2>Conversar con tu tutor</h2>{preg}{chat}</section>'
        f'<section class="card"><h3>Configurar clave de IA (opcional)</h3>{cfg}</section>'
    )
    return body, ""


def render_mes_view(db, q, hoy):
    mes = q.get("mes", hoy[:7])
    s = resumen_mes(db, mes)
    items = (
        ("Ingresos", soles(s["ingresos"])),
        ("Gastos", soles(s["gastos"])),
        ("Ahorro separado", soles(s["ahorro"])),
        ("Misiones hechas", s["misiones"]),
        ("XP ganada", f'{s["xp"]} XP'),
        ("Rutinas cumplidas", s["completas"]),
        ("Sueño promedio", horas_fmt(s["min_sueno"]) if s["noches"] else "Sin registros"),
        ("Días en diario", s["diario"]),
    )
    grid = "".join(f'<div class="widget-card"><small>{k}</small><strong>{v}</strong></div>' for k, v in items)
    body = (
        f'<h1>Mi <em>mes</em></h1>'
        f'<section class="card"><form method="get" action="/mes">{_campo("mes", "Ver mes", "month", mes, "required")}<div style="margin-top:10px"><button class="btn-primary">Consultar</button></div></form></section>'
        f'<div class="dashboard-grid">{grid}</div>'
        f'<section class="card"><h2>Referencia de grupo</h2><p>{e(comparacion(db, mes, s))}</p>'
        f'{form_html("/referencia", _oculto("mes", mes) + _campo("grupo", "Grupo o fuente", extra="required maxlength=64") + _campo("porcentaje", "Cumplimiento (%)", "number", extra="required min=0 max=100") + "<div style=margin-top:10px></div>", "Guardar referencia")}</section>'
    )
    return body, ""


def render_copias_view():
    return f"""<h1>Copias <em>de seguridad</em></h1>
<section class="card">
  <h2>Guardar una copia</h2>
  <p class="hint">Incluye tus tareas RPG, habilidades, monedas, avatar, finanzas, diario, horarios y rutinas.</p>
  <div style="display:flex;gap:10px;flex-wrap:wrap">
    <a class="btn btn-primary" href="/exportar">Descargar copia JSON</a>
    <a class="btn soft" href="/completa.sqlite3">Descargar base SQLite completa</a>
  </div>
</section>
<section class="card">
  <h2>Recuperar mis datos</h2>
  <form id="importar">
    <label>Seleccionar copia JSON<input type="file" accept=".json,application/json" required></label>
    <div style="margin-top:12px"><button class="btn-primary">Restaurar copia</button></div>
  </form>
  <p id="resultado" role="status" style="margin-top:10px;font-weight:700"></p>
</section>
<script>
document.querySelector('#importar').onsubmit = async ev => {{
  ev.preventDefault();
  const out = document.querySelector('#resultado');
  const f = ev.target.querySelector('input').files[0];
  try {{
    const r = await fetch('/restaurar', {{
      method: 'POST',
      headers: {{'Content-Type': 'application/json', 'X-Mi-Ritmo': '{TOKEN}'}},
      body: f
    }});
    out.textContent = await r.text();
  }} catch {{
    out.textContent = 'No se pudo leer la copia. Vuelve a intentarlo.';
  }}
}};
</script>""", ""

# === router.py ===
"""Enrutador HTTP, endpoints JSON para feedback inmediato RPG y controlador de formularios."""

import base64
from contextlib import closing
from datetime import date, datetime
from http.server import BaseHTTPRequestHandler
import json
from pathlib import Path
import secrets
import sqlite3
import tempfile
import time
from urllib.parse import parse_qs, urlencode, urlsplit
from uuid import UUID, uuid4


TOKEN = secrets.token_urlsafe(32)


def render_route_html(ruta, db, q):
    hoy = date.today().isoformat()
    with db:
        poner_al_dia(db, hoy)
    state = get_player_state(db, hoy)
    avatar_cfg = get_avatar_config(db)

    if ruta in ("/", "/misiones"):
        body, extra_js = render_tasks_view(db, q, hoy, state, avatar_cfg)
    elif ruta in ("/habilidades", "/progreso"):
        body, extra_js = render_skills_view(db, state)
    elif ruta == "/tienda":
        body, extra_js = render_shop_view(db, q, state)
    elif ruta in ("/planificador", "/agenda"):
        body, extra_js = render_planner_view(db, q, hoy, state)
    elif ruta == "/perfil":
        body, extra_js = render_profile_view(db, state, avatar_cfg)
    elif ruta == "/avatar":
        body, extra_js = render_avatar_editor_view(db, q, avatar_cfg)
    elif ruta == "/menu":
        body, extra_js = render_menu_view()
    elif ruta == "/operaciones":
        body, extra_js = render_operaciones_view(db, q, hoy)
    elif ruta == "/registros":
        body, extra_js = render_registros_view(db, q, hoy)
    elif ruta == "/diario":
        body, extra_js = render_diario_view(db, q, hoy)
    elif ruta == "/ahorro":
        body, extra_js = render_ahorro_view(db, hoy)
    elif ruta == "/descanso":
        body, extra_js = render_descanso_view(db, hoy)
    elif ruta == "/cuidados":
        body, extra_js = render_rutinas_view(db, hoy)
    elif ruta == "/horario":
        body, extra_js = render_horario_view(db)
    elif ruta == "/tutor":
        body, extra_js = render_tutor_view(db, hoy)
    elif ruta == "/mes":
        body, extra_js = render_mes_view(db, q, hoy)
    elif ruta == "/copias":
        body, extra_js = render_copias_view()
    else:
        raise KeyError(ruta)

    return render_page(ruta, RUTAS[ruta], body, state, avatar_cfg, db, aviso=q.get("aviso", ""), extra_js=extra_js)


def handle_post_action(db, ruta, m, hoy):
    """Procesa formularios POST y devuelve (destino_redirect, mensaje)."""
    if ruta == "/crear-mision":
        m["dias"] = "".join(str(i) for i in range(7) if m.get("dia" + str(i)))
        m.setdefault("varias", 0)
        insertar_juego(db, "misiones", m)
        valid_icons = {k for k, _, _ in PIXEL_ICONS}
        p_icon = m.get("pixel_icon", "estrella")
        if p_icon not in valid_icons:
            p_icon = "estrella"
        animo = texto_limpio(m.get("animo_impacto", "+Enfoque"), 40)
        db.execute(
            "INSERT OR REPLACE INTO misiones_rpg VALUES (?,?,?,0)",
            (m["id"], animo, p_icon),
        )
        return ("/" if m.get("frecuencia") == "Diaria" else "/planificador"), "Tarea creada en tu lista RPG."

    if ruta == "/resolver":
        res = complete_mission(db, m["mision"], m["id"], m["estado"], m["fecha"], hoy)
        return "/", res["mensaje"]

    if ruta == "/habilidad":
        nom = nombre_corto(m["nombre"])
        valid_icons = {k for k, _, _ in PIXEL_ICONS}
        p_icon = m.get("pixel_icon", "estrella")
        if p_icon not in valid_icons:
            p_icon = "estrella"
        emoji = next((em for k, _, em in PIXEL_ICONS if k == p_icon), "⭐")
        color = m.get("color", "#4ADE80")
        if not color.startswith("#") or len(color) != 7:
            color = "#4ADE80"
        rowcount = db.execute("INSERT OR IGNORE INTO habilidades VALUES (?,?)", (nom, emoji)).rowcount
        if not rowcount:
            return "/habilidades", "Ya tienes esa habilidad."
        db.execute("INSERT OR IGNORE INTO habilidades_rpg VALUES (?,?,?,?,?)", (nom, p_icon, 0, 0, color))
        return "/habilidades", f"Habilidad '{nom}' creada."

    if ruta == "/premio":
        pid = str(UUID(m["id"]))
        nom = nombre_corto(m["nombre"])
        coste = numero(m["coste"], 1, 99999)
        tipo = elegir(m.get("tipo", "Recompensas"), ("Recompensas", "Recompensas del poder", "Consumibles"))
        valid_icons = {k for k, _, _ in PIXEL_ICONS}
        p_icon = m.get("pixel_icon", "cofre")
        if p_icon not in valid_icons:
            p_icon = "cofre"
        desc = texto_limpio(m.get("descripcion", ""), 140)
        ef_tipo = "heal_hp" if tipo == "Consumibles" else ("xp_boost" if tipo == "Recompensas del poder" else "recompensa")
        ef_val = 25 if ef_tipo == "heal_hp" else 1
        db.execute("INSERT OR IGNORE INTO premios VALUES (?,?,?)", (pid, nom, coste))
        db.execute("INSERT OR IGNORE INTO premios_rpg VALUES (?,?,?,?,?,?)", (pid, tipo, p_icon, desc, ef_tipo, ef_val))
        return f"/tienda?sub={tipo}", "Artículo añadido a la tienda."

    if ruta == "/canjear":
        msg = buy_shop_item(db, m["premio"], m["id"], hoy)
        return "/tienda?ver=inventario", msg

    if ruta == "/usar-item":
        msg = use_inventory_item(db, m["inv_id"], hoy)
        return "/tienda?ver=inventario", msg

    if ruta == "/guardar-avatar":
        nom = nombre_corto(m["nombre"])
        rango = nombre_corto(m.get("rango", "Aventurero"))[:40]
        tema = elegir(m["tema"], tuple(TEMAS.keys()))
        genero = elegir(m.get("genero", "Mujer"), AVATAR_OPTIONS["genero"])
        vals = {}
        for k in ("piel", "pelo", "vello_facial", "ropa", "piercings", "extras", "sombreros"):
            vals[k] = elegir(m[k], AVATAR_OPTIONS[k])
        cols = {}
        for k, ck in (
            ("piel", "piel_color"),
            ("pelo", "pelo_color"),
            ("vello_facial", "vello_color"),
            ("ropa", "ropa_color"),
            ("piercings", "piercing_color"),
            ("extras", "extras_color"),
            ("sombreros", "sombrero_color"),
        ):
            cols[ck] = elegir(m[ck], AVATAR_PALETTES[k])
        db.execute(
            """INSERT OR REPLACE INTO avatar_rpg VALUES (1,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            (
                nom,
                rango,
                tema,
                genero,
                vals["piel"],
                cols["piel_color"],
                vals["pelo"],
                cols["pelo_color"],
                vals["vello_facial"],
                cols["vello_color"],
                vals["ropa"],
                cols["ropa_color"],
                vals["piercings"],
                cols["piercing_color"],
                vals["extras"],
                cols["extras_color"],
                vals["sombreros"],
                cols["sombrero_color"],
            ),
        )
        return "/perfil", "Avatar y perfil guardados."

    if ruta == "/enfocar":
        t = next((x for x in del_dia(db, hoy) if x["id"] == m["mision"] and pendiente(x) and not vencida(x)), None)
        if not t:
            raise ValueError("Elige una tarea pendiente de hoy.")
        db.execute("INSERT OR REPLACE INTO enfoque VALUES (1,?,?)", (t["nombre"], int(time.time()) + t["minutos"] * 60))
        return "/planificador", f"Temporizador iniciado para {t['nombre']}."

    if ruta == "/agendar":
        if hoy != m["fecha"]:
            raise ValueError("Actualiza el plan para hoy.")
        if db.execute("SELECT 1 FROM plan_dia WHERE mision=? AND fecha=?", (m["mision"], hoy)).fetchone():
            return "/planificador", "El bloque ya está en tu agenda."
        _, t, hora = planificar(db, hoy)
        if not hora or not t or t["id"] != m["mision"]:
            raise ValueError("No hay hueco disponible hoy.")
        db.execute("INSERT INTO plan_dia VALUES (?,?,?)", (t["id"], hoy, hora))
        return "/planificador", f"✨ Magia: bloque asignado a las {hora}."

    # Rutas financieras y de módulos base
    if ruta == "/movimiento":
        m["centimos"] = dinero_a_centimos(m["monto"])
        db.execute("INSERT INTO movimientos VALUES (?,?,?,?,?,?) ON CONFLICT(id) DO NOTHING", validar_mov(m))
        return "/registros", "Movimiento guardado."
    if ruta == "/limite":
        db.execute("INSERT OR REPLACE INTO limites VALUES (?,?)", (fecha_valida(m["fecha"]), dinero_a_centimos(m["monto"])))
        return "/operaciones", "Presupuesto guardado."
    if ruta == "/nota":
        db.execute("INSERT OR REPLACE INTO diario VALUES (?,?,?)", validar_diario(m))
        return "/diario", "Tu día quedó guardado."
    if ruta.startswith("/editar-"):
        msg = actualizar_registro(db, ruta, m)
        return ("/registros" if ruta == "/editar-movimiento" else "/horario"), msg
    if ruta == "/clave":
        set_clave_sesion(m["clave"])
        return "/tutor", "Clave de sesión actualizada."
    if ruta in ("/meta", "/cambiar-meta"):
        uid = str(UUID(m["id"]))
        f = fecha_valida(m["fecha"])
        nombre = nombre_corto(m["nombre"])
        total = dinero_a_centimos(m["monto"])
        diaria = dinero_a_centimos(m["diaria"]) if m.get("diaria", "").strip() else None
        if ruta == "/meta":
            if f < hoy:
                raise ValueError("Elige una fecha objetivo de hoy en adelante.")
            db.execute("INSERT OR IGNORE INTO metas VALUES(?,?,?,?)", (uid, nombre, total, f))
        else:
            db.execute("UPDATE metas SET nombre=?,objetivo=?,fin=? WHERE id=?", (nombre, total, f, uid))
        if diaria:
            db.execute("INSERT OR REPLACE INTO metas_diarias VALUES(?,?)", (uid, diaria))
        else:
            db.execute("DELETE FROM metas_diarias WHERE meta=?", (uid,))
        return "/ahorro", "Meta de ahorro guardada."
    if ruta in ("/aporte", "/cambiar-aporte"):
        f = fecha_valida(m["fecha"])
        if f > hoy:
            raise ValueError("Registra solo aportes realizados.")
        valor = dinero_a_centimos(m["monto"])
        uid = str(UUID(m["id"]))
        if ruta == "/aporte":
            db.execute("INSERT OR IGNORE INTO aportes VALUES(?,?,?,?)", (uid, m["meta"], f, valor))
        else:
            db.execute("UPDATE aportes SET fecha=?,valor=? WHERE id=?", (f, valor, uid))
        return "/ahorro", "Aporte registrado."
    if ruta == "/noche":
        f = fecha_valida(m["fecha"])
        dur = (hmin(m["despertar"]) - hmin(m["dormir"])) % 1440
        if not dur or f > hoy:
            raise ValueError("Revisa las horas y la fecha.")
        db.execute("INSERT OR REPLACE INTO noches VALUES(?,?,?,?)", (f, m["dormir"], m["despertar"], dur))
        return "/descanso", "Noche de sueño registrada."
    if ruta == "/rutina":
        db.execute("INSERT OR IGNORE INTO rutinas VALUES(?,?,?,'')", (str(UUID(m["id"])), nombre_corto(m["nombre"]), hoy))
        return "/cuidados", "Rutina diaria activada."
    if ruta == "/pausar":
        db.execute("UPDATE rutinas SET fin=? WHERE id=? AND fin=''", (hoy, m["rutina"]))
        return "/cuidados", "Seguimiento finalizado."
    if ruta in ("/evidencia", "/analizar-foto", "/evaluar"):
        r = m["rutina"]
        f = fecha_valida(m["fecha"])
        p = db.execute("SELECT * FROM pruebas WHERE rutina=? AND fecha=?", (r, f)).fetchone()
        if ruta == "/evidencia":
            raw = base64.b64decode(m["datos"], validate=True)
            if not raw.startswith(b"\xff\xd8\xff") or len(raw) > 2 * 1024**2:
                raise ValueError("Elige una foto JPG legible.")
            registrar_revision(db, r, f, "Por revisar", m["datos"], "Evidencia adjunta para revisión.")
            return "/cuidados", "Evidencia guardada."
        if not p or not p["foto"]:
            raise ValueError("Primero adjunta una foto.")
        if ruta == "/evaluar":
            estado = elegir(m["estado"], ("Cumplida", "Incumplida"))
            nota = "Revisión personal · " + nombre_corto(m["razon"][:64])
        else:
            h = db.execute("SELECT nombre FROM rutinas WHERE id=?", (r,)).fetchone()
            res = consulta_ia(
                "Evalúa señales visibles de la tarea indicada. Devuelve JSON con estado (Cumplida, Incumplida o Por revisar) y nota en español.",
                [{"type": "input_text", "text": h["nombre"]}, {"type": "input_image", "image_url": "data:image/jpeg;base64," + p["foto"]}],
            )
            obj = json.loads(res.strip().removeprefix("```json").removesuffix("```").strip())
            estado = elegir(obj["estado"], ("Cumplida", "Incumplida", "Por revisar"))
            nota = "Revisión IA · " + texto_limpio(obj["nota"], 1000)
        registrar_revision(db, r, f, estado, p["foto"], nota)
        return "/cuidados", f"{estado} · {nota}"
    if ruta == "/archivo":
        raw = base64.b64decode(m["datos"], validate=True)
        nombre = texto_limpio(m["archivo_nombre"], 200)
        borrador = borrador_local(nombre, raw)
        db.execute("INSERT OR IGNORE INTO archivos VALUES(?,?,?,?)", (str(UUID(m["id"])), nombre, m["datos"], borrador))
        return "/horario", "Archivo guardado para revisión."
    if ruta == "/leer-ia":
        a = db.execute("SELECT * FROM archivos WHERE id=?", (m["id"],)).fetchone()
        if not a:
            raise ValueError("Archivo no encontrado.")
        raw = base64.b64decode(a["datos"])
        mime = mime_dato(a["nombre"], raw)
        uri = "data:" + mime + ";base64," + a["datos"]
        parte = {"type": "input_image", "image_url": uri} if mime in ("image/png", "image/webp", "image/jpeg") else {"type": "input_file", "filename": a["nombre"], "file_data": uri}
        respuesta = consulta_ia(
            "Transcribe clases semanales en formato Lun;07:00;08:00;Título;Lugar;10 sin markdown.",
            [{"type": "input_text", "text": "Extrae mi horario semanal."}, parte],
        )
        db.execute("UPDATE archivos SET borrador=? WHERE id=?", (respuesta, a["id"]))
        return "/horario", "Lectura IA disponible."
    if ruta == "/importar":
        for f in leer_lineas_horario(m["filas"]):
            db.execute("INSERT OR IGNORE INTO bloques VALUES(?,?,?,?,?,?,?)", (str(uuid4()),) + f)
        return "/horario", "Bloques importados al horario."
    if ruta == "/borrar-bloque":
        db.execute("DELETE FROM bloques WHERE id=?", (m["id"],))
        return "/horario", "Bloque eliminado."
    if ruta == "/referencia":
        db.execute("INSERT OR REPLACE INTO marcas VALUES(?,?,?)", (mensual_valido(m["mes"]), nombre_corto(m["grupo"]), numero(m["porcentaje"], 0, 100)))
        return f"/mes?mes={m['mes']}", "Referencia guardada."
    if ruta == "/preguntar":
        uid = str(UUID(m["id"]))
        pregunta = texto_limpio(m["pregunta"], 1000)
        plan_txt, _, _ = planificar(db, hoy)
        res = consulta_ia(
            "Eres un tutor de organización estudiantil. Da hasta tres pasos concretos en español.",
            [{"type": "input_text", "text": json.dumps(dict(pregunta=pregunta, plan=plan_txt, mes=resumen_mes(db, hoy[:7])), ensure_ascii=False)}],
        )
        db.execute("INSERT INTO consultas VALUES(?,?,?,?)", (uid, hoy, pregunta, res))
        return "/tutor", "Respuesta del Tutor IA guardada."

    raise KeyError(ruta)


class AppHandler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def responder(self, cuerpo, mime, estado=200, archivo=None):
        datos = cuerpo.encode() if isinstance(cuerpo, str) else cuerpo
        self.send_response(estado)
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(len(datos)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("X-Frame-Options", "DENY")
        if archivo:
            self.send_header("Content-Disposition", f'attachment; filename="{archivo}"')
        self.end_headers()
        self.wfile.write(datos)

    def responder_json(self, obj, estado=200):
        self.responder(json.dumps(obj, ensure_ascii=False), "application/json; charset=utf-8", estado)

    def copia_completa(self, db):
        with tempfile.TemporaryDirectory() as sitio:
            path = Path(sitio) / "mi_ritmo.sqlite3"
            with closing(sqlite3.connect(path)) as salida:
                db.backup(salida)
            self.send_response(200)
            self.send_header("Content-Type", "application/octet-stream")
            self.send_header("Content-Disposition", 'attachment; filename="mi_ritmo.sqlite3"')
            self.send_header("Content-Length", str(path.stat().st_size))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            with path.open("rb") as archivo:
                while bloque := archivo.read(65536):
                    self.wfile.write(bloque)

    def local(self):
        host = self.headers.get("Host", "")
        return host in (f"127.0.0.1:{self.server.server_port}", f"localhost:{self.server.server_port}")

    def do_GET(self):
        if not self.local():
            return self.send_error(403)
        u = urlsplit(self.path)
        q = {k: v[-1] for k, v in parse_qs(u.query).items()}
        with closing(conectar()) as db:
            if u.path == "/manifest.json":
                manifest = {
                    "name": "Mi Ritmo RPG",
                    "short_name": "Mi Ritmo",
                    "start_url": "/",
                    "display": "standalone",
                    "background_color": "#0D1F17",
                    "theme_color": "#0D1F17",
                    "icons": [
                        {"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"},
                        {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"},
                    ],
                }
                return self.responder_json(manifest)
            if u.path == "/sw.js":
                sw = (
                    "self.addEventListener('install', e => self.skipWaiting());\n"
                    "self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));\n"
                    "self.addEventListener('fetch', e => {});\n"
                )
                return self.responder(sw, "application/javascript; charset=utf-8")
            if u.path in ("/icon-192.png", "/icon-512.png"):
                sz = 192 if "192" in u.path else 512
                return self.responder(app_icon_png(sz), "image/png")
            if u.path == "/descargar-py":
                cand = Path(__file__).resolve().parent.parent / "mi_ritmo.py"
                if not cand.is_file():
                    cand = Path(__file__).resolve()
                return self.responder(cand.read_bytes(), "text/x-python; charset=utf-8", 200, "mi_ritmo.py")
            if u.path == "/completa.sqlite3":
                return self.copia_completa(db)
            if u.path == "/avisos.json":
                return self.responder_json(avisos(db) + avisos_llegada(db))
            if u.path == "/foto":
                fila = db.execute("SELECT foto FROM pruebas WHERE rutina=? AND fecha=?", (q.get("rutina", ""), q.get("fecha", ""))).fetchone()
                if not fila or not fila[0]:
                    return self.send_error(404)
                return self.responder(base64.b64decode(fila[0]), "image/jpeg")
            if u.path == "/widget.txt":
                hoy = date.today().isoformat()
                st = get_player_state(db, hoy)
                tareas = del_dia(db, hoy)
                completa = sum(bool(t["hecha"]) for t in tareas)
                return self.responder(
                    f"Nivel {st['nivel']} · {st['xp_actual']}/{st['xp_siguiente']} XP · {st['monedas_fmt']} monedas · Hoy {completa}/{len(tareas)}",
                    "text/plain; charset=utf-8",
                )
            if u.path == "/agenda.ics":
                return self.responder(ical(db), "text/calendar; charset=utf-8", 200, "Mi-Ritmo-calendario.ics")
            if u.path == "/exportar":
                copia = json.dumps(respaldo(db), ensure_ascii=False)
                return self.responder(copia, "application/json", 200, "Mi-Ritmo-" + datetime.now().strftime("%Y%m%d-%H%M%S") + ".json")
            if u.path not in RUTAS:
                return self.send_error(404)
            try:
                html = render_route_html(u.path, db, q)
                self.responder(html, "text/html; charset=utf-8")
            except ValueError as err:
                self.responder(f"Solicitud inválida: {err}", "text/plain; charset=utf-8", 400)

    def do_POST(self):
        if not self.local():
            return self.send_error(403)
        ruta = urlsplit(self.path).path
        try:
            largo = int(self.headers.get("Content-Length", "0"))
            if not 0 < largo <= (64 if ruta == "/restaurar" else 34) * 1024 * 1024:
                return self.send_error(413)
            datos = self.rfile.read(largo).decode()

            with closing(conectar()) as db, db:
                hoy = date.today().isoformat()
                if ruta == "/restaurar":
                    if self.headers.get("X-Mi-Ritmo") != TOKEN:
                        return self.send_error(403)
                    msg = restaurar(db, json.loads(datos))
                    return self.responder(msg, "text/plain; charset=utf-8")

                m = {k: v[-1] for k, v in parse_qs(datos, keep_blank_values=True).items()}
                if m.get("token") != TOKEN:
                    return self.send_error(403)

                # Endpoints JSON AJAX para interacción fluida RPG
                if ruta == "/api/resolver":
                    res = complete_mission(db, m["mision"], m["id"], m["estado"], m["fecha"], hoy)
                    return self.responder_json(res)
                if ruta == "/api/tema":
                    tema = elegir(m["tema"], tuple(TEMAS.keys()))
                    db.execute("UPDATE avatar_rpg SET tema=? WHERE id=1", (tema,))
                    return self.responder_json({"ok": True, "tema": tema})
                if ruta == "/api/supervivencia":
                    res = survival_checkin(db, hoy)
                    return self.responder_json(res)
                if ruta == "/api/destino":
                    res = complete_fate_task(db, m["destino_id"], hoy)
                    return self.responder_json(res)
                if ruta == "/api/timer":
                    res = save_task_timer(db, m["mision"], m["duracion_seg"], m["restante_seg"], m["estado"], hoy)
                    return self.responder_json(res)
                if ruta == "/api/checkpoint":
                    res = claim_checkpoint(db, m["mision"], m["cp_idx"], m["elapsed_seg"], hoy)
                    return self.responder_json(res)
                if ruta == "/api/bitacora":
                    res = save_task_bitacora(db, m["mision"], m["experiencia"], m["mejorar"], m["tags_json"], m["recursos_texto"], hoy)
                    return self.responder_json(res)
                if ruta == "/api/wishlist":
                    res = add_wishlist_item(db, m["mision"], m["titulo"], m["prioridad"], m["coste"])
                    return self.responder_json(res)
                if ruta == "/api/wishlist-shop":
                    res = send_wishlist_to_shop(db, m["wish_id"])
                    return self.responder_json(res)
                if ruta == "/api/evidencia-ia":
                    res = verify_task_evidence_ai(db, m["mision"], m["texto_evidencia"], m["enlace"], m["imagen_b64"], hoy)
                    return self.responder_json(res)

                destino, mensaje = handle_post_action(db, ruta, m, hoy)
                sep = "&" if "?" in destino else "?"
                self.send_response(303)
                self.send_header("Location", f"{destino}{sep}{urlencode({'aviso': mensaje})}")
                self.end_headers()
        except (ValueError, KeyError, TypeError, AttributeError, sqlite3.Error) as err:
            detalle = str(err) if type(err) is ValueError else f"Revisa el formato de los datos ({type(err).__name__})."
            if ruta.startswith("/api/"):
                return self.responder_json({"ok": False, "mensaje": detalle}, 400)
            return self.responder("No se guardaron cambios. " + detalle, "text/plain; charset=utf-8", 400)

# === main ===
def main():
    from http.server import HTTPServer
    import webbrowser

    iniciar()
    try:
        servicio = HTTPServer(("127.0.0.1", 18764), AppHandler)
    except OSError:
        servicio = HTTPServer(("127.0.0.1", 0), AppHandler)

    with servicio as servidor:
        url = f"http://127.0.0.1:{servidor.server_port}"
        print(f"Mi Ritmo RPG está listo. Abre {url} en tu navegador.\nBase de datos: {BASE_PATH}", flush=True)
        try:
            webbrowser.open(url)
        except (OSError, webbrowser.Error):
            pass
        try:
            servidor.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()

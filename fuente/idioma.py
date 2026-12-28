"""Idioma de la generación: «python build.py en» genera la versión inglesa en docs/en."""
import sys

LANG = 'en' if 'en' in sys.argv[1:] else 'es'
EN = LANG == 'en'


def t(es, en):
    """Texto en el idioma de la web."""
    return en if EN else es

"""Tek dosyalık oyunu üretir: index.src.html içindeki __MODELS__ yerine Blender paketini koyar.
Modelleri yeniden üretmek için: pip install bpy numpy && cd kaynak/blender && python build_models.py"""
from pathlib import Path
here = Path(__file__).parent
src = (here / 'index.src.html').read_text(encoding='utf-8')
(here.parent / 'index.html').write_text(src.replace('__MODELS__', (here / 'blender' / 'models.json').read_text()), encoding='utf-8')

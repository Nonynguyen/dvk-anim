"""a10_khung_nguon.py -- in khung nguon tung khung clip. blender -b <blend> -P a10_khung_nguon.py -- <ra.json>"""
import bpy, sys, json
json.dump({a.name: list(a['khung_nguon']) for a in bpy.data.actions if 'khung_nguon' in a}, open(sys.argv[-1], 'w'))

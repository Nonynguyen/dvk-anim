import sys; sys.path.insert(0,'models/giao/script'); import giao_10_painter as P
print(P.sp91.py("import substance_painter.display as d\nresult=[x for x in dir(d) if x[0]!='_']"))
print(P.sp91.py("import substance_painter.js as js\nresult=js.evaluate('JSON.stringify([Object.keys(alg.display||{}), Object.keys(alg.mapexport)])')"))

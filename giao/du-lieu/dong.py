import sys; sys.path.insert(0,'models/giao/script'); import giao_10_painter as P
b=P.sp91.busy(); print(b); assert P.dung() and not b['dirty'] and not b['busy'], 'co thay doi chua luu'
P.sp91.py('import substance_painter.project as p\np.close()'); P.L.wait(lambda: not P.sp91.busy()['open'],60); print('da dong Giao.spp')

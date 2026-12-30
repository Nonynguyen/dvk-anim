import base64,json,urllib.request,time,os
def g(p):
    b=json.dumps({'python':base64.b64encode(p.encode()).decode()}).encode(); return json.load(urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:60055/run.json',b,{'X-Giao':'1'}),timeout=90))
P="__import__('substance_painter.project',fromlist=['x'])"
print('pid',g("__import__('os').getpid()")); print('mo',g(P+'.is_open()'),g(P+'.file_path()'),'can luu',g(P+'.needs_saving()'),'ban',g(P+'.is_busy()'))
if g(P+'.needs_saving()'): print('luu',g(P+'.save()')); time.sleep(4)
nd=g(P+'.needs_saving()'); print('con can luu',nd); f='models/giao/painter/Giao.spp'; print(os.path.getsize(f),time.ctime(os.path.getmtime(f)))
if nd is False: print('thoat',g("__import__('PySide2.QtCore',fromlist=['x']).QTimer.singleShot(800,__import__('PySide2.QtWidgets',fromlist=['x']).QApplication.instance().closeAllWindows)"))

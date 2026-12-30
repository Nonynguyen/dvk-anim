import sys,json;sys.path.insert(0,'../../web_ghep');import up
def cap(now,buoc,dong):                                          # cap nhat phan clip 3 goc, giu nguyen cac dong khac
    M=json.load(open(up.J,encoding='utf-8'))['moi']; ph=[p for p in M['phan'] if p.update(ten={'Đòn đánh theo clip mới':'Bộ đòn trước (clip spear new)'}.get(p['ten'],p['ten'])) or p['ten']!='Combo giáo 4 đòn (clip 3 góc)']
    [p.update(st='drop',con='Thay bằng combo 4 đòn') for p in ph if 'spear new' in p['ten']]; up.moi(now=now,phan=[dict(ten='Combo giáo 4 đòn (clip 3 góc)',link='',**dong)]+ph,slash=[dict(title=a,st=b,text=c) for a,b,c in buoc])
if __name__=='__main__':
    cap('Combo giáo 4 đòn bản 5: lưng mềm hơn ở cả 4 đòn, chờ bạn duyệt',[
     ('Cắt clip','done','Bỏ hai đoạn mang kiếm, giữ khung 78 đến 482.'),('Khớp 3 góc','done','Cùng một combo quay 3 lần. Góc hai lệch 65 độ, góc ba lệch 136 độ so với góc đầu.'),('Đọc khớp 3D','done','216 khung thật ghép thành 133 dáng 3D.'),('Mockup bấm thử','done','Đã duyệt: 3 đòn thường, 1 đòn mạnh và đoạn thu giáo. Thay hẳn bộ đòn trước.'),('Dựng lên nhân vật','done','4 đòn, đoạn thu giáo và 4 đoạn nối về hoặc từ thủ thế.'),('Soi lỗi và video','review','Ba đòn đầu bạn thấy ổn. Đã làm lại cú giáng ở đòn 4 và cho lưng mềm hơn. Lỗi còn lại ghi bên dưới.')],dict(ban='Bản 5',st='review',con='Váy và áo choàng, giáo sượt thân vài khung ở đòn 4'))

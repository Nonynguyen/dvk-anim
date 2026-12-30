import sys;sys.path.insert(0,'../../web_ghep');import up
p=lambda ten,link,ban,st,con:dict(ten=ten,link=link,ban=ban,st=st,con=con)
s=lambda title,st,text:dict(title=title,st=st,text=text)
up.moi(now='Bản 1 của bộ đòn mới đã xong, chờ bạn duyệt',phan=[
p('Bộ đòn trước (clip spear new)','','Bản 1','review','Váy và áo choàng cứng, giáo sượt thân vài khung, hai cẳng chân chạm nhau lúc xoay đòn 1, nửa sau cú lộn khác clip'),
p('Combo cũ 3 đòn','','Bản 3','drop','Thay bằng bộ đòn mới'),
p('Đi và chạy','di_chay.html','Bản 2','review','Váy và áo choàng'),
p('Né bốn hướng','ne.html','Bản 2','review','Váy xuyên, mũi giáo lún sàn 4 khung khi lộn lui, tay vặn khi lộn tới'),
p('Thế nghỉ cắm giáo','nghi.html','Bản 1','review','Váy cứng, cán trượt qua tay khi múa nhanh, chưa có tia lửa')],steps=[
s('Cắt clip','done','Bỏ đoạn nhảy xuống, lấy từ khung 138 lúc vào thế đánh.'),
s('Đọc khớp','done','160 khung, đã sửa chỗ lẫn trái phải. 4 khung lộn người không đọc được.'),
s('Mockup bấm thử','done','Đã duyệt cách cắt. 3 đòn và đoạn múa giáo, bấm nối được ngay bên dưới.'),
s('Dựng lên nhân vật','done','Đặt điểm chạm đất trước, rồi hông, tay và giáo.'),
s('Soi lỗi và video','done','Subagent soi hai lượt. Đã sửa giáo giật, mũi giáo lơ lửng, tay xuyên đầu ở đòn 3.')])

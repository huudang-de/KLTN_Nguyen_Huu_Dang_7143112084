import wave,subprocess,math,os
from PIL import Image, ImageDraw, ImageFont
from functools import lru_cache
@lru_cache(None)
def font(s,b):return ImageFont.truetype('C:/Windows/Fonts/segoeui'+('b' if b else '')+'.ttf',s)
white='#f3f7fa';muted='#a5bbcb';gold='#ffca75';dark='#0a192b';red='#ff887d';green='#60e5be'
def txt(x,y,t,size,c=white,b=0,w=1500,a='lm'):
 while d.textlength(t,font=font(size,b))>w:size-=1
 d.text((x,y),t,font=font(size,b),fill=c,anchor=a)
def bar(x,y,w,h,c):d.rectangle((x,y,x+w,y+h),fill=c)
def wrap(t,w):
 out=['']
 for word in t.split():
  line=(out[-1]+' '+word).strip()
  if d.textlength(line,font=font(36,0))>w:out.append(word)
  else:out[-1]=line
 return out
def clock(t):return '%02d:%02d'%(int(t)//60,int(t)%60)
figs=[
[('GIÁ TRỊ KHỚP • VÍ DỤ','A    10 tỷ','B    1 tỷ','Cùng giảm 2%'),('MEDALLION','01    Dữ liệu thô','02    Chuẩn hóa','03    Phân tích'),('KIỂM TRA NẾN','Cao nhất','Đóng cửa','Thấp nhất'),('LƯỢC ĐỒ HÌNH SAO','Thời gian','Giao dịch','Mã chứng khoán'),('VÒNG XOÁY THANH KHOẢN','Giá giảm','Thiếu ký quỹ','Bán giải chấp'),('BASIS • VÍ DỤ','VN30     1.200','F1M       1.185','−15 điểm'),('NẾN 1 PHÚT','Cao nhất','Đóng cửa','Thấp nhất'),('KLR • VÍ DỤ','Báo giả     10%','Phát hiện   50%','NSR    0,20'),('TRỤC THỜI GIAN','09:59   Lịch sử','10:00   Tín hiệu','Sau đó   Gán nhãn'),('THIẾT KẾ NGHIÊN CỨU','Nguồn công khai','Dữ liệu đối soát','Kiểm định mới')],
[('BỐN TẦNG QUAN SÁT','Vĩ mô + Thị trường','8 ngành','11 mã theo phút'),('MẪU PHÂN TẦNG','3 công cụ','4 cổ phiếu','4 cổ phiếu'),('MỨC GIẢM VN-INDEX','E1     4,70%','E2     6,68%','E3     5,47%'),('DÒNG DỮ LIỆU','Tệp nguồn','Kiểm tra','8 bảng Parquet'),('QUY ĐỔI ĐƠN VỊ','46,7 nghìn','× 1.000','46.700 đồng'),('KIỂM THỬ','Tiêm lỗi','Chạy bộ lọc','So với nhãn'),('PHƯƠNG SAI • VÍ DỤ','80%','2 thành phần','20% còn lại'),('TỪ NẾN ĐẾN CHỈ BÁO','Giá và khối lượng','Lợi suất phút','Áp lực giao dịch'),('CÂU HỎI THỐNG KÊ','Tự tương quan','Hai nhóm','Nhiều nhóm'),('CỬA SỔ MỤC TIÊU','Phút t','120 phút tới','A hoặc B → 1'),('CƠ CẤU CHỈ BÁO','9    Vi cấu trúc','3    Vĩ mô','2    Ngành'),('BA TRẠNG THÁI','Xanh','Vàng','Đỏ'),('TÁCH MẪU THEO THỜI GIAN','E1   Hiệu chuẩn','Khóa tham số','E2 + E3   Kiểm tra'),('SO SÁNH MÔ HÌNH','Cơ sở','M1    Theo phút','M2    Phút + ngày')]]
def graphic(g,typ,k):
 x=1100
 txt(x,250,g[0],21,muted,1,409)
 vals={(1,0):[1,.1,0],(1,5):[1,.9875,0],(1,7):[.1,.5,0],(2,2):[.47,.668,.547],(2,10):[9/14,3/14,2/14]}
 if typ in [(1,2),(1,6)]:
  bar(x+52,315,4,293,accent);bar(x+25,388,59,139,accent)
  for j,y in enumerate([315,388,608]):
   bar(x+95,y,45,1,muted);txt(x+160,y,g[j+1],28,white,1,245)
  bar(x+95,527,45,1,muted);txt(x+160,527,"Mở cửa",28,white,1,245)
 elif typ==(2,6):
  d.arc((1115,336,1365,586),-90,270,fill='#344868',width=26);d.arc((1115,336,1365,586),-90,198,fill=accent,width=26)
  txt(1240,457,'80%',49,white,1,195,'mm');txt(1310,625,g[2],28,accent,1,350,'mm')
 else:
  for j,t in enumerate(g[1:]):
   y=329+j*117
   c=[green,gold,red][j] if typ==(2,11) else accent if j==k else muted
   if typ in vals:
    txt(x,y,t,31,c,1,395)
    v=vals[typ][j]
    if v:bar(x,y+35,398,10,'#2c425b');bar(x,y+35,int(398*v),10,c)
   else:
    if j<2:bar(x+12,y,2,117,'#415873')
    d.ellipse((x,y-12,x+25,y+13),fill=c)
    txt(x+52,y,t,31,c,1,351)
import sys
for ch in (list(map(int,sys.argv[1:])) or [1,2]):
 accent=green if ch==1 else '#86c7ff'
 lines=open(str(ch)+'.txt',encoding='utf-8-sig').read().splitlines()
 name=['','Cơ sở lý luận và tổng quan','Dữ liệu và phương pháp'][ch]
 n=len(lines)//4
 assert n==len(figs[ch-1])
 wav=wave.open(f'full{ch}.wav','wb');wav.setparams((1,2,22050,0,'NONE',''))
 frames=[];total=0;notes=[]
 for i in range(n):
  sec,title=lines[4*i].split('|')
  notes.append(clock(total/22050)+'   '+title)
  rows=[l.split('|') for l in lines[4*i+1:4*i+4]]
  for k,(_,_,script) in enumerate(rows):
   idx=i*3+k
   with wave.open(f'{ch}-{idx}.wav') as f:raw=f.readframes(f.getnframes())
   lead=11025 if k==0 else 1102
   count=lead+len(raw)//2+(18000 if k==2 else 4800)
   count=math.ceil(count/2205)*2205
   wav.writeframes(bytes(lead*2)+raw+bytes((count-lead)*2-len(raw)))
   total+=count
   im=Image.new('RGB',(1600,900),dark);d=ImageDraw.Draw(im)
   bar(0,0,1600,8,'#223952');bar(0,0,int(1600*(idx+1)/(3*n)),8,accent)
   txt(74,61,f'CHƯƠNG 0{ch}     /     '+name.upper(),24,accent,1)
   txt(1524,61,f'MỤC {sec}      •      {i+1:02d} / {n:02d}',23,muted,1,640,'rm')
   txt(70,147,title,57,white,1,1460)
   bar(72,206,1456,2,'#2c425b');bar(1040,245,2,394,'#2c425b')
   for j,(lab,val,_) in enumerate(rows):
    y=278+143*j
    if j==k:bar(74,y-28,6,100,accent)
    txt(106,y,'0'+str(j+1)+'    '+lab,27,accent if j==k else muted,1,880)
    txt(106,y+52,val,39,white if j==k else '#b2c4d4',1,886)
   graphic(figs[ch-1][i],(ch,i),k)
   bar(0,680,1600,220,'#102841')
   parts=wrap(script,1450)
   if len(parts)>3:print('long',idx,len(parts))
   for j,t in enumerate(parts):txt(800,768+(j-(len(parts)-1)/2)*47,t,36,white,0,1470,'mm')
   txt(73,867,'NGUYỄN HỮU ĐĂNG    /    7143112084',18,muted,1)
   txt(1526,867,'KHÓA LUẬN TỐT NGHIỆP     •     RỦI RO THANH KHOẢN',18,muted,1,900,'rm')
   fn=f's{ch}_{idx}.png';im.save(fn,compress_level=1)
   if idx in [7,12,25]:im.resize((800,450)).save('check'+str(ch)+'_'+str(idx)+'.png')
   frames.append(f"file '{fn}'\nduration {count/22050:.1f}\n")
   notes.append(script)
 wav.close()
 open(f'list{ch}.txt','w').write(''.join(frames)+f"file '{fn}'\n")
 open(f'../Chuong_{ch}_Loi_thuyet_minh.txt','w',encoding='utf-8-sig').write(name+'\n\n'+'\n'.join(notes))
 print(ch,total/22050,flush=True)
 subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',f'list{ch}.txt','-i',f'full{ch}.wav','-vf','fps=10,format=yuv420p','-c:v','libx264','-threads','5','-preset','veryfast','-crf','16','-g','50','-af','loudnorm=I=-16:TP=-1.5:LRA=9','-ar','44100','-c:a','aac','-b:a','112k','-movflags','+faststart',f'../Chuong_{ch}.mp4'],check=True)

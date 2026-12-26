from pathlib import Path
p=Path('build.py')
s=p.read_text(encoding='utf-8-sig').replace('[315,455,608]','[315,388,608]').replace("'Mở / Đóng'","'Đóng cửa'").replace(' elif typ==(2,6):','  bar(x+95,527,45,1,muted);txt(x+160,527,"Mở cửa",28,white,1,245)\n elif typ==(2,6):').replace("for ch in (1,2):","import sys\nfor ch in (list(map(int,sys.argv[1:])) or [1,2]):")
p.write_text(s,encoding='utf8')

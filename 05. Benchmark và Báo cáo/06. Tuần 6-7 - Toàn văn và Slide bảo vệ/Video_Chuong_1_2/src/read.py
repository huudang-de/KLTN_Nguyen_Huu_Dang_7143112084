import sys,docx
d=docx.Document(sys.argv[1])
with open("text.txt","w",encoding="utf8") as f:
 for i,p in enumerate(d.paragraphs):
  if p.text.strip():print(i,p.text,file=f)
  if p.style.name.startswith("Heading") and (i<250 or p.style.name=="Heading 1"):print(i,p.text)
 for t in d.tables:
  for row in t.rows:print(" | ".join(c.text for c in row.cells),file=f)
print(len(d.paragraphs),len(d.tables))

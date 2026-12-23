import sys,glob;from PIL import Image,ImageDraw
F=sorted(glob.glob(sys.argv[1]+'/*.jpg'));c=8;w=236;h=420;S=Image.new('RGB',(c*w,-(-len(F)//c)*h))
for i,f in enumerate(F):
    m=Image.open(f);m.draft('RGB',(540,960));m=m.resize((w-4,h-4));ImageDraw.Draw(m).text((4,4),f"{int(f[-8:-4])/30:.1f}s",fill='red');S.paste(m,(i%c*w,i//c*h))
S.save(sys.argv[2],quality=90)

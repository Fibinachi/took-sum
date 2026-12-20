import os,re
d=os.environ['MAKEFUN_INPUT_DIR'];s=os.listdir(d)[0]
open(os.environ['MAKEFUN_OUTPUT_DIR']+'/'+s[:-3]+'.out','w').write(str(sum(map(int,re.findall(r'took=(\d{1,30})ms',open(d+'/'+s).read())))))

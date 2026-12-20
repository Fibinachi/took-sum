import os,re
i=os.getenv('MAKEFUN_INPUT_DIR','/input')
o=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
s=os.listdir(i)[0]
open(o+'/'+s[:-3]+'.out','w').write(str(sum(map(int,re.findall(rb'took=(\d{1,30})ms',open(i+'/'+s,'rb').read())))))

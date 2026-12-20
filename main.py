import glob,os,re
i=os.environ.get('MAKEFUN_INPUT_DIR','/input')
s=glob.glob(i+'/*.in')[0]
open(os.environ.get('MAKEFUN_OUTPUT_DIR','/output')+'/'+s.split('/')[-1][:-3]+'.out','w').write(str(sum(map(int,re.findall(rb'took=(\d{1,30})ms',open(s,'rb').read())))))

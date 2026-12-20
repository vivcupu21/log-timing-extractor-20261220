import os,re
f,=os.listdir(d:=os.getenv('MAKEFUN_INPUT_DIR','/input'))
open(os.getenv('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w').write(str(sum(map(int,re.findall(r'took=(\d{1,30})ms',open(d+'/'+f).read())))))
o=open
from os import*
from re import*
d=getenv('MAKEFUN_INPUT_DIR','/input');f=listdir(d)[0]
o(getenv('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w').write(str(sum(map(int,findall(r'took=(\d+)ms',o(d+'/'+f).read())))))
import re,glob
f,=glob.glob('../i*/*')
open(f'../output/{f[9:-2]}out','w').write(str(sum(map(int,re.findall('took=(\d{1,30})ms',open(f).read())))))
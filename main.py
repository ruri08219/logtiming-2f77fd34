import re,glob
g,=glob.glob('/input/*')
open('/output/%s.out'%g[7:-3],'w').write('%s'%sum(map(int,re.findall('took=(\d+)ms',open(g).read()))))
import re
from opencc import OpenCC
cc=OpenCC('s2t')
s=open('src.html',encoding='utf-8').read()
s=re.sub(r'<span class="zh"([^>]*)>(.*?)</span>',lambda g:g.group(0)+f'<span class="tw"{g.group(1)}>{cc.convert(g.group(2))}</span>',s,flags=re.S)
s=re.sub(r'<small class="zh"([^>]*)>(.*?)</small>',lambda g:g.group(0)+f'<small class="tw"{g.group(1)}>{cc.convert(g.group(2))}</small>',s,flags=re.S)
s=re.sub(r'\n?<!--.*?-->','',s,flags=re.S)
open('index.html','w',encoding='utf-8').write(s)
print('built', s.count('class="tw"'),'traditional blocks')

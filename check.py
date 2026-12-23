"""ページ内のリンクと画像が全部あるか調べる"""
import re,os,glob
bad=n=0
for f in glob.glob('public/**/*.html',recursive=True):
    for u in re.findall(r'(?:src|href)="([^"]+)"',open(f).read()):
        if re.match(r'https?:|mailto:',u): continue
        n+=1; p=os.path.join(os.path.dirname(f),u.split('#')[0])
        if not os.path.isfile(p): bad+=1; print('なし',f,u)
print(n,'件を確認、切れ',bad)

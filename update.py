from collections import Counter
from urllib.request import Request,urlopen
from html import escape
import json,os,datetime,sys
def get(path):
 with urlopen(Request('https://api.github.com/'+path,headers={'Authorization':'Bearer '+os.environ['GH_TOKEN']}),timeout=30) as r:return json.load(r)
if __name__=='__main__':
 if '--sample' in sys.argv:
  stats=[('Contributions · past year',61),('Pinned projects',3),('December commits',22)]
  langs=Counter({'HTML':2,'Java':1,'Jupyter Notebook':1,'JavaScript':1})
  caption='Primary language · 5 repos shown'
  note='Profile snapshot · Dec 2026'
 else:
  repos=[]
  for page in range(1,101):
   batch=get(f'users/Nunusenpai/repos?per_page=100&page={page}')
   repos.extend(r for r in batch if not r['fork'] and not r['private'] and r['name'].lower()!='nunusenpai')
   if len(batch)<100:break
  langs=Counter()
  for r in repos:langs.update(get('repos/'+r['full_name']+'/languages'))
  if not langs:raise ValueError('No language data')
  stats=[('Public projects',len(repos)),('Stars received',sum(r['stargazers_count'] for r in repos)),('Languages',len(langs))]
  caption='By bytes · public originals'
  note='Excludes forks & profile · '+str(datetime.date.today())
 def card(title,sub,rows,file):
  s='<svg xmlns="http://www.w3.org/2000/svg" width="370" height="185" font-family="Arial,sans-serif" fill="#512e49"><rect width="370" height="185" rx="12" fill="#fff1f6"/>'
  def label(x,y,t,size=14,weight=400,anchor='start'):
   return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}">{escape(str(t))}</text>'
  s+=label(18,29,title,19,700)+label(18,49,sub,12)
  for i,(k,v) in enumerate(rows):
   y=77+round(i*98/max(1,len(rows)-1))
   c=['#ed75a8','#b499df','#6ebda9','#ffa872','#82b1ed'][i]
   s+=f'<path fill="{c}" transform="translate(18 {y-10})" d="M0 2h2V0h4v2h2V0h4v2h2v5h-2v2h-2v2H8v2H6v-2H4V9H2V7H0Z"/>'+label(42,y,k)+label(348,y,v,14,700,'end')
  open(file,'w').write(s+'</svg>')
 card('GitHub stats',note,stats,'assets/stats.svg')
 top=langs.most_common(5)
 card('Most used languages',caption,[(k,f'{v/sum(langs.values()):.1%}') for k,v in top],'assets/languages.svg')

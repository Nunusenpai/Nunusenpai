import json,os,sys,urllib.request
if '--snapshot' in sys.argv:
 weeks=[[0]*7 for i in range(53)]
 for i,j,v in [(19,1,1),(19,2,1),(19,3,3),(21,3,1),(26,3,1),(26,5,1),(28,1,3),(30,2,2),(48,2,1),(48,4,1),(50,4,1),(51,6,4),(52,3,2),(52,4,2)]:weeks[i][j]=v
 label='61 contributions · 19 Dec 2026 snapshot'
else:
 query='query {user(login:"Nunusenpai"){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{weekday contributionLevel}}}}}}'
 req=urllib.request.Request('https://api.github.com/graphql',json.dumps(dict(query=query)).encode(),{'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Content-Type':'application/json'})
 with urllib.request.urlopen(req,timeout=30) as resp: data=json.load(resp)
 cal=data['data']['user']['contributionsCollection']['contributionCalendar']
 levels=['NONE','FIRST_QUARTILE','SECOND_QUARTILE','THIRD_QUARTILE','FOURTH_QUARTILE']
 weeks=[]
 for w in cal['weeks']:
  week=[None]*7
  for d in w['contributionDays']:week[d['weekday']]=levels.index(d['contributionLevel'])
  weeks.append(week)
 label=str(cal['totalContributions'])+' contributions · past year'
s=f'<svg xmlns="http://www.w3.org/2000/svg" width="746" height="177" viewBox="0 0 746 177" font-family="Arial,sans-serif" fill="#622844"><rect width="746" height="177" rx="14" fill="#fff0f6"/><text x="18" y="28" font-size="19" font-weight="bold">Contribution garden</text><text x="727" y="28" text-anchor="end" font-size="15">{label}</text>'
colors=['#f3dce8','#ffa8c7','#f579ae','#df4086','#9b155d']
def cell(x,y,c):
 return f'<rect x="{x}" y="{y}" width="11" height="11" rx="2" fill="{colors[c]}"/>'
for i,week in enumerate(weeks):
 for j,v in enumerate(week):
  if v is not None:s+=cell(round(18+i*711/len(weeks),2),43+j*13,v)
for i in range(5):s+=cell(605+i*15,149,i)
s+='<text x="18" y="160" font-size="14">One square per day</text><text x="566" y="160" font-size="14">Less</text><text x="688" y="160" font-size="14">More</text></svg>'
open('assets/garden.svg','w').write(s)

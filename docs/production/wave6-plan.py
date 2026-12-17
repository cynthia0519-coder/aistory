# 排第六波節目表：python3 docs/production/wave6-plan.py（在 repo 根目錄跑），輸出 docs/production/wave6-production.json
# 2027-11-01～12-30 的週一、三、四、六、日（週二、五是故事庫對話的集數），43 集全部 2026-12-01 新寫（sea-lighthouse-keeper-grandma 和燈塔貓太像、陌生人主題題材用盡，都沒排）
# 日期手動排：11 月入冬（電暖器、天黑早、寒流）、黑面琵鷺與橘子園放 11 月上旬、12 月楓紅與大湖草莓、雙子座流星雨 12/13、聖誕相關放 12/16–12/25、年終大掃除與跨年放最後一週；安全類不連排
import json,re,datetime,collections
s={x['id']:x for x in json.load(open('apps/client/public/library/stories.json'))}
ORDER='''11-01 courage-first-salon-haircut
11-03 hot-things-winter-heater-circle
11-04 caring-for-nature-black-faced-spoonbills
11-06 winter-orange-orchard-picking
11-07 crossing-road-dark-evening-reflectors
11-08 anger-tangled-sweater-stop-breathe
11-10 empathy-cold-hands-spare-gloves
11-11 online-safety-fake-teacher-message
11-13 respecting-differences-grandpas-taiwanese
11-14 potty-winter-layers-early-try
11-15 handwashing-sneeze-elbow-tissue
11-17 earthquake-bedtime-shake
11-18 fear-of-dark-five-oclock-sunset
11-20 honesty-board-game-extra-step
11-21 doctor-shots-cold-stethoscope-hello
11-22 medicine-not-a-doctor-kit-toy
11-24 keeping-promises-saturday-market-helper
11-25 trying-food-turnip-cake-crispy-edge
11-27 manners-elevator-good-morning
11-28 tidying-toys-coat-hook-mittens
11-29 perseverance-knitting-scarf-for-grandma
12-01 dentist-xray-superhero-cape
12-02 potty-night-light-path
12-04 winter-maple-leaves-mountain-trip
12-05 windows-balcony-foggy-window-drawing
12-06 responsibility-night-before-school-bag
12-08 screen-time-rainy-weekend-board-game
12-09 forgiveness-friend-forgot-birthday
12-11 winter-strawberry-farm-dahu
12-12 caring-for-nature-cloth-gift-wrap
12-13 winter-geminid-meteor-night
12-15 winter-alishan-sea-of-clouds-sunrise
12-16 courage-christmas-play-one-line
12-18 sockets-christmas-lights-plug
12-19 respecting-differences-party-food-choices
12-20 getting-lost-christmas-light-festival
12-22 new-sibling-handmade-gift-for-baby
12-23 christmas-carols-for-building-neighbors
12-25 christmas-cardboard-sleigh-ride
12-26 tidying-toys-year-end-giving-box
12-27 teamwork-year-end-class-mural
12-29 manners-year-end-restaurant-dinner
12-30 newyear-eve-time-capsule-letter'''
plan=[(('2027-'+l.split()[0]),l.split()[1]) for l in ORDER.splitlines()]
days=[d.isoformat() for d in (datetime.date(2027,11,1)+datetime.timedelta(i) for i in range(61)) if d.weekday() not in (1,4)]
assert [d for d,_ in plan]==days, 'dates must be every Mon/Wed/Thu/Sat/Sun'
ids=[i for _,i in plan]; assert len(set(ids))==43 and all(i in s for i in ids)
SAFETY={'crossing-road','earthquake','getting-lost','online-safety','hot-things','water-safety','strangers','sockets','windows-balcony','typhoon','medicine'}
for a in range(len(plan)):
  for b in range(a+1,len(plan)):
    gap=(datetime.date.fromisoformat(plan[b][0])-datetime.date.fromisoformat(plan[a][0])).days
    ta,tb=s[plan[a][1]].get('theme'),s[plan[b][1]].get('theme')
    if ta and ta==tb and gap<3 and ta!='starting-kindergarten': print('WARN same theme',plan[a],plan[b])
    if ta in SAFETY and tb in SAFETY and gap<=1: print('WARN safety back-to-back',plan[a],plan[b])
BAD=re.compile('唸|念|繪本|看書|字|讀|寫|學校|小學|考試|作業|功課|課本|教室|書包|班上|班長|上學|制服|開學|校門')
NOMUMU={'new-sibling','starting-kindergarten','moving-house'}
NOMUMU_IDS=set()  # 別的孩子是劇情重點，或沐沐家沒有這個角色（看完故事再補）
FORCE_MUMU=set()
out=[]
for d,i in plan:
  x=s[i]; txt=''.join(x['paragraphs']['zh'])
  h='mumu' if i in FORCE_MUMU or any(b in('2-4','4-6') for b in x['ageBands']) and not BAD.search(txt) and x.get('theme') not in NOMUMU and i not in NOMUMU_IDS else 'bo'
  out.append({'date':d,'id':i,'hero':h,'kind':'library'})
json.dump(out,open('docs/production/wave6-production.json','w'),ensure_ascii=False,indent=1)
print(collections.Counter(o['hero'] for o in out))
for o in out: print(o['date'],o['hero'],o['id'],s[o['id']]['ageBands'])

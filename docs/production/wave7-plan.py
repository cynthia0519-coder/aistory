# 排第七波節目表：python3 docs/production/wave7-plan.py（在 repo 根目錄跑），輸出 docs/production/wave7-production.json
# 2028-01-01～02-28 的週一、三、四、六、日（週二、五是故事庫對話的集數），43 集全部 2026-12-16 新寫（陌生人主題題材用盡沒排）
# 日期手動排：1/1 元旦新月曆、1 月寒流與寒假（溫泉、合歡山賞雪、梅花、外婆家餵雞）、1/19–1/20 上學期結束、1/22–1/31 春節（除夕 1/25：春聯、年貨大街、發糕、初一不掃地、初二搭高鐵回娘家、紅包錢洗手、仙女棒、和表哥玩牌），2/2 收心、2/5 山櫻、2/9 元宵猜燈謎、2/10 後下學期開學、2/14 情人節卡片、2/28 連假騎車；安全類不連排
import json,re,datetime,collections
s={x['id']:x for x in json.load(open('apps/client/public/library/stories.json'))}
ORDER='''01-01 newyear-family-calendar-birthday-stickers
01-02 losing-failing-ice-rink-first-fall
01-03 bedtime-routine-winter-slippers-by-the-bed
01-05 hot-things-hot-spring-family-rules
01-06 empathy-cold-wave-neighbor-grandma-soup
01-08 winter-harbor-mullet-roe-drying
01-09 sharing-turns-new-kick-scooter-park
01-10 trying-food-ginger-tea-cold-day
01-12 responsibility-grandmas-chickens-winter-visit
01-13 perseverance-diabolo-first-trick
01-15 winter-plum-blossom-fingerprint-painting
01-16 crossing-road-parking-lot-reversing-car
01-17 fear-of-dark-winter-power-cut-flashlight
01-19 courage-semester-end-class-thank-you-speech
01-20 keeping-promises-last-pineapple-cake-for-grandpa
01-22 lunar-new-year-spring-couplets-upside-down-fu
01-23 manners-new-year-market-tasting-samples
01-24 lunar-new-year-steamed-fa-gao-smile
01-26 lunar-new-year-first-day-no-sweeping
01-27 getting-lost-new-year-high-speed-rail
01-29 handwashing-red-envelope-money-hands
01-30 hot-things-new-year-sparkler-water-bucket
01-31 anger-new-year-card-game-big-cousin
02-02 bedtime-routine-firecracker-nights-soft-sounds
02-03 potty-relatives-house-folding-seat
02-05 spring-mountain-cherry-blossom-petals
02-06 earthquake-elevator-press-all-buttons
02-07 caring-for-nature-new-year-leftovers-no-waste
02-09 lantern-festival-riddle-lanterns
02-10 new-sibling-baby-napping-quiet-signals
02-12 courage-new-semester-new-classmate-hello
02-13 teamwork-park-cleanup-after-lantern-festival
02-14 gratitude-family-heart-cards-valentines-day
02-16 online-safety-new-year-chain-message-luck
02-17 honesty-wet-toothbrush-pretend
02-19 spring-first-butterfly-garden
02-20 water-safety-bathtub-baby-brother
02-21 forgiveness-friend-stepped-on-paper-lantern
02-23 bullying-left-out-of-tag-game
02-24 respecting-differences-cousin-from-abroad-visit
02-26 tidying-toys-block-bin-color-sort-game
02-27 brushing-teeth-new-electric-toothbrush-buzz
02-28 perseverance-riverside-bike-ride-uphill'''
plan=[(('2028-'+l.split()[0]),l.split()[1]) for l in ORDER.splitlines()]
days=[d.isoformat() for d in (datetime.date(2028,1,1)+datetime.timedelta(i) for i in range(59)) if d.weekday() not in (1,4)]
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
NOMUMU_IDS={'sharing-turns-new-kick-scooter-park','forgiveness-friend-stepped-on-paper-lantern','water-safety-bathtub-baby-brother','handwashing-red-envelope-money-hands'}  # 別的孩子是劇情重點，或沐沐家沒有這個角色（看完故事再補）
FORCE_MUMU=set()
out=[]
for d,i in plan:
  x=s[i]; txt=''.join(x['paragraphs']['zh'])
  h='mumu' if i in FORCE_MUMU or any(b in('2-4','4-6') for b in x['ageBands']) and not BAD.search(txt) and x.get('theme') not in NOMUMU and i not in NOMUMU_IDS else 'bo'
  out.append({'date':d,'id':i,'hero':h,'kind':'library'})
json.dump(out,open('docs/production/wave7-production.json','w'),ensure_ascii=False,indent=1)
print(collections.Counter(o['hero'] for o in out))
for o in out: print(o['date'],o['hero'],o['id'],s[o['id']]['ageBands'])

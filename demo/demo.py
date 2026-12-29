"""Offline US fixture. Run python demo.py or python demo.py en."""
import csv
from pathlib import Path
from decimal import Decimal
from datetime import date
import sys

root = Path(__file__).resolve().parent
lang = sys.argv[1] if len(sys.argv)>1 else 'zh'
if lang not in ('zh','en'):
    raise SystemExit('python demo.py [zh|en]')

def t(zh,en):
    return en if lang=='en' else zh

def load(name):
    with (root/name).open(encoding='utf-8-sig',newline='') as f:
        return sorted(csv.DictReader(f),key=lambda r:date.fromisoformat(r['date']))

p=load('parent.csv')
v=load('variants.csv')
days=[r['date'] for r in p]
if len(p)!=3 or (date.fromisoformat(days[-1])-date.fromisoformat(days[0])).days!=2 or len(set(days))!=3:
    raise ValueError('Expected three consecutive days')
if {r['parent'] for r in p+v}!={'DEMO-P'} or len(v)!=6:
    raise ValueError('Expected DEMO-P and six child rows')
groups=[[r for r in v if r['child']==key] for key in ('BLUE','GREEN')]
if any([r['date'] for r in g]!=days for g in groups):
    raise ValueError('Missing or duplicate child observation')

def nums(rows,key):
    values=[Decimal(r[key]) for r in rows]
    if any(not x.is_finite() or x<0 or x>10**9 for x in values):
        raise ValueError(key)
    return values

def chart(vals,reverse=False):
    span=max(vals)-min(vals) or 1
    ys=[round(48*(x-min(vals))/span)+6 for x in vals]
    pts=[(12+i*124,y if reverse else 60-y) for i,y in enumerate(ys)]
    path=' '.join(f'{x},{y}' for x,y in pts)
    dots=''.join(f'<circle cx="{x}" cy="{y}" r="4"/>' for x,y in pts)
    return f'<svg width="272" height="62" fill="#008674"><polyline points="{path}" fill="none" stroke="#008674" stroke-width="3"/>{dots}</svg>'

def delta(x,money=False):
    return ('+' if x>0 else '−' if x<0 else '')+(f'${abs(x):.2f}' if money else str(abs(x)))

cards=''
for k,label in [('rank',t('大类排名','Category BSR')),('subrank',t('小类排名','Subcategory')),('reviews',t('评论总数','Reviews')),('stars',t('星级','Rating'))]:
    a=nums(p,k)
    rank=k in ('rank','subrank')
    diff=a[-1]-a[-2]
    change=('↑ '+str(-diff) if diff<0 else '↓ '+str(diff) if diff>0 else '→') if rank else delta(diff)
    cards+=f'<section>{label}<h2>{a[-1]:,} <small>{change}</small></h2>{chart(a,rank)}<footer>'+''.join(f'<span>{x}</span>' for x in a)+'</footer></section>'
rows=''
prices=[]
for g,color in zip(groups,[t('蓝色','Blue'),t('绿色','Green')]):
    a=nums(g,'price')
    prices.append(a[-1])
    stock=[{'OK':t('正常','Available'),'LOW':t('偏低','Low')}[r['stock']] for r in g]
    c=nums(g,'coupon')
    rows+=f'<tr><td>{color} · {g[0]["child"]}</td>'+''.join(f'<td>${x:.2f}</td>' for x in a)+f'<td>{delta(a[-1]-a[-2],True)}</td><td>{c[-2]}% → {c[-1]}%</td><td>{stock[-2]} → {stock[-1]}</td></tr>'
summary=t('绿色与蓝色标价差（绿减蓝）','Listed price gap (green minus blue)')+' '+delta(prices[1]-prices[0],True)
style="""body{margin:0;background:#eff4f6;color:#173048;font:18px 'Segoe UI','Microsoft YaHei',sans-serif}
header{background:#122e42;color:white;padding:24px 5%}b{color:#75e4cb;letter-spacing:2px}h1{margin:8px 0;font-size:32px}main{margin:22px 5%}article,footer{display:flex;justify-content:space-between;gap:14px}section,table{background:white;border-radius:15px;padding:16px;box-sizing:border-box}section{flex:1}h2{margin:6px 0;font-size:32px}small{font-size:18px;color:#008674}footer{color:#567086;font-size:15px}table{width:100%;text-align:left;border-spacing:0}td,th{padding:12px;border-bottom:1px solid #e2e9ee}th{color:#567086;font-size:16px}aside{background:#cdf2e8;padding:16px;margin-top:18px;border-radius:12px}h3{margin:18px 0 10px}"""
headers=[t('子体','Variant')]+[x[5:] for x in days]+[t('日变化','Daily Δ'),t('优惠券','Coupon'),t('库存','Stock')]
html=f"""<!doctype html><meta charset="utf-8"><style>{style}</style>
<header><b>VERP / LISTING PRO　 ·　 US / USD　 ·　 {t('模拟数据','SIMULATED DATA')}</b>
<h1>{t('父子 ASIN 每日检查','Daily variation report')}</h1>DEMO-P　 /　 {days[0]} — {days[-1]}</header>
<main><article>{cards}</article><h3>{t('子体标价与状态','Variant prices and availability')}</h3>
<table><tr>{''.join(f'<th>{x}</th>' for x in headers)}</tr>{rows}</table>
<aside>{summary}　 ·　 {t('未抵扣优惠券','Before coupons')}</aside>
<p>{t('排名数字越小越好。箭头和状态变化均对比前一天。','Lower rank is better. Changes compare the last two days.')}</p></main>"""
(root/f'report-{lang}.html').write_text(html,encoding='utf8')
print(summary)

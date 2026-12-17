import json, sys
from pathlib import Path
from html import escape
from urllib.parse import quote

source, prefix = sys.argv[1:]
d = json.loads(Path(source).read_text())
nodes, links, steps = (d[k] for k in ('nodes','links','steps'))
names = [row[0] for row in nodes]
model, file = d.get('model', (None, ''))
assert len(set(names)) == len(names) and steps and (model is None or model in names)
assert all(a in names and b in names for a,_,b,_ in links)
assert all(a in names for a,_,_ in steps)
style = """
*{box-sizing:border-box}body{margin:auto;padding:4vw;max-width:1120px;background:#f5f6f3;color:#192f36;font:16px/1.75 system-ui;overflow-wrap:anywhere}
h1{font-size:clamp(30px,5vw,56px);line-height:1.2;margin:18px 0}h2{margin:36px 0 12px;font-size:21px}
small,a,summary{color:#08685e;font-weight:650}small{letter-spacing:1px}
nav,section{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,255px),1fr));gap:10px}
nav a,details,label,article{display:block;background:white;padding:16px;border:1px solid #dae3de;border-radius:12px;text-decoration:none}
nav a:hover,details:target{border-color:#088174}.known{background:#ffe9bb;color:#684706}
aside{background:#124e4b;color:white;padding:18px;border-radius:12px;margin:20px 0}
summary,label{cursor:pointer}details,label{margin:8px 0}article b{display:block;color:#09685e}input,progress{accent-color:#07776b}progress{width:100%}label span{display:block;margin-left:24px;color:#506468}
"""
e = escape
title = d['title']
h = [f'<!doctype html><html lang="zh"><meta charset=utf-8><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)}</title><style>{style}</style><body><small>学习手册　 /　 KNOWLEDGE MAP</small><h1>{e(title)}</h1>{e(d["scope"])}<aside>{e(d["start"])}</aside>']
m = ['# '+title,d['scope'],d['start']]
def heading(t):
    h.append('<h2>'+t+'</h2>')
    m.append('## '+t)

heading('01　全局地图')
overview = '　→　'.join(names) if all(any(a==x and b==y for a,_,b,_ in links) for x,y in zip(names,names[1:])) else '选择下方节点查看详情'
h.append('<p>'+e(overview)+'</p><nav>')
if '→' in overview:
    m.append(overview)
for i,(name,state,priority,desc,gap) in enumerate(nodes,1):
    label = f'{i:02}　{name}　{state or "待探索"}'
    cls = 'known' if state else ''
    h.append(f'<a class="{cls}" href="#n{i}">{e(label)}</a>')
    m.append(label)
h.append('</nav>')
heading('02　知识清单')
for i,(name,state,priority,desc,gap) in enumerate(nodes,1):
    extra = ''
    m.extend(['### '+name+' · '+priority,desc,'容易忽略的地方　'+gap])
    if name == model:
        extra = f'<a href="{quote(file)}">打开交互模型 ↗</a>'
        m.append(f'[打开交互模型]({quote(file)})')
    h.append(f'<details id="n{i}"><summary>{e(name)}　·　{e(priority)}</summary><p>{e(desc)}</p><p>容易忽略的地方　{e(gap)}</p>{extra}</details>')
heading('03　关联机制')
h.append('<section>')
for a,r,b,why in links:
    line = f'{a} → {r} → {b}'
    h.append(f'<article><b>{e(line)}</b>{e(why)}</article>')
    m.append(f'**{line}**　{why}')
h.append('</section>')
heading('04　行动路径')
h.append(f'<output>0 / {len(steps)}</output><progress value="0" max="{len(steps)}"></progress>')
for a,task,test in steps:
    h.append(f'<label><input type=checkbox> <b>{e(a)}</b>　{e(task)}<span>{e(test)}</span></label>')
    m.append(f'- [ ] **{a}**　{task}  \n  {test}')
h.append('<aside>'+e(d['question'])+'</aside>')
m.append(d['question'])
for ref in d['sources']:
    h.append('<p>'+e(ref)+'</p>')
    m.append(ref)
h.append("""<script>
document.querySelectorAll('nav a').forEach(a=>a.onclick=()=>{document.querySelector(a.hash).open=true})
const boxes=[...document.querySelectorAll('input')],bar=document.querySelector('progress')
const key='study:'+location.pathname+boxes.map(b=>b.parentNode.textContent).join('|')
try{const saved=JSON.parse(localStorage.getItem(key)||'[]');boxes.forEach((b,i)=>b.checked=!!saved[i])}catch{}
function update(){
 try{localStorage.setItem(key,JSON.stringify(boxes.map(b=>b.checked)))}catch{}
 bar.value=boxes.filter(b=>b.checked).length
 document.querySelector('output').textContent=bar.value+' / '+boxes.length+'　'+(boxes.find(b=>!b.checked)?.nextElementSibling.textContent||'已完成')
}
boxes.forEach(b=>b.onchange=update)
update()
</script></body></html>""")
Path(prefix+'.html').write_text('\n'.join(h))
Path(prefix+'.md').write_text('\n\n'.join(m)+'\n')

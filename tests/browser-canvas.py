"""Isolated browser integration test. Optional: pip install playwright; install Chromium.
Loads actual editor modules from disk via data URLs; GET/PUT are mocked, not a server E2E.
Run: python tests/browser-canvas.py (CHROMIUM_PATH optional)."""
import re, base64, json, pathlib, os
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).resolve().parents[1]; path=root/'public/canvas-core/editor.mjs'
cache={}
def module(p):
    p=p.resolve()
    if p in cache:return cache[p]
    code=p.read_text(encoding='utf-8');code=re.sub(r"(from\s*['\"])(\.[^'\"]+)(['\"])",lambda m:m[1]+module(p.parent/m[2])+m[3],code)
    data='data:text/javascript;base64,'+base64.b64encode(code.encode()).decode();cache[p]=data;return data
book={'id':'test','title':'Teste','theme':{},'format':{'width':210,'height':297},'assets':[],'pages':[{'id':'r','type':'recipe','title':'Titulo original','ingredients':['Fuba'],'steps':['Mexa'],'yield':'4','time':'20','tip':'Dica'}]}
locks={'position':False,'size':False,'content':False}
def node(id,field,x,y,**extra):return {'id':id,'name':id,'kind':'text','visible':True,'locks':locks,'order':len(id),'transform':{'xMm':x,'yMm':y,'widthMm':65,'heightMm':18,'rotationDeg':0},'style':{'fontSizeMm':4},**({'binding':{'recipeId':'r','field':field}} if field else {'text':'Livre original'}),**extra}
book['pages'][0]['scene']={'id':'r','schemaVersion':2,'mode':'free','widthMm':210,'heightMm':297,'paper':'#fbf1df','nodes':[node('free',None,20,20),node('bound','title',20,50),node('locked',None,20,80,locks={**locks,'content':True})]}
html=(path.parent/'editor.html').read_text(encoding='utf-8');html=html.replace('<script type="module" src="./editor.mjs"></script>','')
code=path.read_text(encoding='utf-8').replace("const params=new URLSearchParams(location.search)","const params=new URLSearchParams('book=test&page=r')")
code=re.sub(r"(from\s*['\"])(\.[^'\"]+)(['\"])",lambda m:m[1]+module(path.parent/m[2])+m[3],code)
with sync_playwright() as p:
    options={'args':['--no-sandbox']};exe=os.environ.get('CHROMIUM_PATH');
    if exe:options['executable_path']=exe
    browser=p.chromium.launch(**options);page=browser.new_page(viewport={'width':1440,'height':900});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.set_content(html);page.evaluate('''(book)=>{window.fetch=async(url,opts)=>{if(opts?.method==='PUT'){window.saved=JSON.parse(opts.body);return new Response(JSON.stringify({revision:'next'}),{status:200})}return new Response(JSON.stringify({book,revision:'test'}),{status:200})}}''',book);page.add_script_tag(type='module',content=code);page.wait_for_selector('[data-node="free"]',timeout=10000)
    def pos(id):
        bb=page.locator(f'[data-node="{id}"]').bounding_box();return bb['x']+bb['width']/2,bb['y']+bb['height']/2
    def double(id):page.mouse.dblclick(*pos(id),delay=50)
    def content(id):return page.locator(f'[data-node="{id}"]').text_content()
    def overlay():return page.locator('#textEditor').is_visible()
    double('free');assert overlay();page.locator('#textValue').fill('Livre editado');page.keyboard.press('Control+Enter');assert content('free')=='Livre editado';page.keyboard.press('Control+z');assert content('free')=='Livre original';page.keyboard.press('Control+Shift+z');assert content('free')=='Livre editado';print('PASS — double click, free text, keyboard undo/redo')
    double('bound');assert overlay();page.locator('#textValue').fill('Titulo novo');page.locator('#textApply').click();assert content('bound')=='Titulo novo';page.locator('#undo').click();assert content('bound')=='Titulo original';page.locator('#redo').click();assert content('bound')=='Titulo novo';print('PASS — bound text, apply, toolbar undo/redo')
    double('bound');assert overlay();page.locator('#textValue').fill('Cancelar');page.keyboard.press('Escape');assert not overlay() and content('bound')=='Titulo novo';page.keyboard.press('Enter');assert overlay();page.keyboard.press('Escape');double('locked');assert not overlay();print('PASS — cancel, Enter and content lock')
    # Drag near reference without changing existing text; Alt keeps the target edge aligned.
    x,y=pos('free');bx,by=pos('bound');page.mouse.move(x,y);page.keyboard.down('Alt');page.mouse.down();page.mouse.move(bx+4,by+1,steps=12);assert page.locator('#workspace line[stroke="#54dfce"][stroke-dasharray="none"]').count()>0;page.mouse.up();page.keyboard.up('Alt');fx,fy=pos('free');assert abs(fx-bx)<1.0 and abs(fy-by)<1.0;page.keyboard.press('Control+z');assert abs(pos('free')[0]-x)<1.0 and abs(pos('free')[1]-y)<1.0;print('PASS — relative magnetic guides, drag and undo')
    page.locator('#save').click();page.wait_for_function('window.saved !== undefined');saved=page.evaluate('window.saved');assert saved['content']['title']=='Titulo novo';assert 'draftContent' not in saved['scene'];assert next(n for n in saved['scene']['nodes'] if n['id']=='bound')['binding']['recipeId']=='r';print('PASS — atomic save payload, binding preserved (mock API)')
    assert not errors,errors;browser.close()

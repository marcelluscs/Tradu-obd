import asyncio, json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':412,'height':860})
        errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m: errs.append('console:'+m.text) if m.type=='error' else None)
        await pg.goto('file:///home/claude/build2/BibliaDeep-teste-mobile-v2.html'); await pg.wait_for_timeout(4000)
        r=await pg.evaluate("""async()=>{const out={};for(const ab of ['gn','ex','lv','nm','dt','mt']){const ok=await mhEnsure(ab);out[ab]=[ok,Object.keys(COMMS_MH).filter(k=>k.startsWith(ab+':')).length];}
          out.gn1=COMMS_MH['gn:1']?COMMS_MH['gn:1'].t.length:0; out.books=MH_BOOKS.length; out.hasComm=typeof hasComm; return out;}""")
        print(r); print('erros:',[e for e in errs if 'net::' not in e][:5])
        await b.close()
asyncio.run(main())

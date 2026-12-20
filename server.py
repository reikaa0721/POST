from aiohttp import web
from pathlib import Path
app=web.Application()
async def serve(request):
 name=request.match_info.get('file','index.html')
 if name not in ('index.html','poster.jpg','surf.jpg','cn.vtt','POST-2050.mp4'):
  raise web.HTTPNotFound()
 if name=='POST-2050.mp4' and not Path(name).exists():
  raise web.HTTPFound('https://post-2050-isle.vercel.app/POST-2050.mp4')
 return web.FileResponse(name)
app.router.add_get('/',serve)
app.router.add_get('/{file}',serve)
web.run_app(app,host='127.0.0.1',port=3655)

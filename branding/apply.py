# Regenerates the web and Android icons from the design in make.py. Run from this folder.
import subprocess, pathlib, re, shutil
src = open('make.py').read().split('chrome=')[0]
ns = {}; exec(src, ns); svg = ns['svg']
chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
tmp = pathlib.Path('_tmp'); tmp.mkdir(exist_ok=True)
def render(name, text):
    (tmp/f'{name}.svg').write_text(text)
    (tmp/f'{name}.html').write_text(f'<body style="margin:0"><img src="{name}.svg" width="1024" height="1024" style="display:block"></body>')
    out = (tmp/f'{name}.png').resolve()
    subprocess.run([chrome,"--headless","--disable-gpu","--hide-scrollbars","--default-background-color=00000000","--window-size=1024,1024",f"--screenshot={out}",(tmp/f'{name}.html').resolve().as_uri()],check=True,capture_output=True,timeout=60)
    return out
def parts(text):
    head = text[:text.index('<rect width="1024"')]
    body = text[text.index('<g transform'):text.rindex('</svg>')]
    return head, body
full = svg(True); head, body = parts(full)
scaled = lambda s: f'<g transform="translate(512 512) scale({s}) translate(-512 -503)">{body}</g>'
rounded = render('rounded', full)
square = render('square', svg(False))
fg = render('fg', head + scaled(0.6) + '</svg>')
circle = render('circle', head + '<circle cx="512" cy="512" r="512" fill="url(#bg)"/>' + scaled(0.74) + '</svg>')
def size(src, dst, px):
    shutil.copy(src, dst); subprocess.run(['sips','-z',str(px),str(px),str(dst)],check=True,capture_output=True)
pub = pathlib.Path('../frontend/public'); res = pathlib.Path('../frontend/android/app/src/main/res')
size(rounded, pub/'icon-192.png', 192); size(rounded, pub/'icon-512.png', 512); size(square, pub/'apple-touch-icon.png', 180)
for d, k in [('mdpi',1),('hdpi',1.5),('xhdpi',2),('xxhdpi',3),('xxxhdpi',4)]:
    m = res/f'mipmap-{d}'
    size(rounded, m/'ic_launcher.png', int(48*k)); size(circle, m/'ic_launcher_round.png', int(48*k)); size(fg, m/'ic_launcher_foreground.png', int(108*k))
shutil.rmtree(tmp)

# Splash screens: the icon centred on white, in every size Android already has.
tmp.mkdir(exist_ok=True)
tile = render('tile', '<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024"><rect width="1024" height="1024" fill="#fff"/><image href="data:image/svg+xml;base64,' + __import__('base64').b64encode(full.encode()).decode() + '" width="1024" height="1024"/></svg>')
for splash in res.glob('drawable*/splash.png'):
    info = subprocess.run(['sips','-g','pixelWidth','-g','pixelHeight',str(splash)],capture_output=True,text=True,check=True).stdout
    w = int(re.search(r'pixelWidth: (\d+)', info)[1]); h = int(re.search(r'pixelHeight: (\d+)', info)[1])
    side = int(min(w, h) * 0.34)
    size(tile, splash, side)
    subprocess.run(['sips','-p',str(h),str(w),'--padColor','FFFFFF',str(splash)],check=True,capture_output=True)
shutil.rmtree(tmp)

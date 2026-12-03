import subprocess, pathlib
import base64
logo = base64.b64encode(pathlib.Path('../frontend/public/logo.jpg').read_bytes()).decode()
def svg(rounded):
    rx = 224 if rounded else 0
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 1024 1024">
<defs>
 <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ef4444"/><stop offset=".55" stop-color="#c81e1e"/><stop offset="1" stop-color="#7f1d1d"/></linearGradient>
 <linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fde68a"/><stop offset="1" stop-color="#f59e0b"/></linearGradient>
</defs>
<rect width="1024" height="1024" rx="{rx}" fill="url(#bg)"/>
<g transform="translate(512 78) scale(0.84) translate(-512 -143)">
<!-- headset: support desk -->
<path d="M236 492 V430 C236 278 360 166 512 166 C664 166 788 278 788 430 V492" fill="none" stroke="#fff" stroke-width="46" stroke-linecap="round"/>
<rect x="190" y="438" width="104" height="176" rx="48" fill="url(#gold)"/>
<rect x="730" y="438" width="104" height="176" rx="48" fill="url(#gold)"/>
<!-- ticket -->
<path d="M358 342 H666 Q702 342 702 378 V464 A52 52 0 0 0 702 568 V654 Q702 690 666 690 H358 Q322 690 322 654 V568 A52 52 0 0 0 322 464 V378 Q322 342 358 342 Z" fill="#fff"/>
<!-- samadhan: solved -->
<path d="M414 520 L486 592 L618 448" fill="none" stroke="#16a34a" stroke-width="58" stroke-linecap="round" stroke-linejoin="round"/>
</g>
<!-- company logo: Laxmi India Finance -->
<rect x="142" y="610" width="740" height="318" rx="64" fill="#fff"/>
<svg x="172" y="627" width="680" height="285" viewBox="70 118 540 226"><image href="data:image/jpeg;base64,{logo}" width="678" height="452"/></svg>
</svg>'''
chrome="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
for name,r,size in [("laxmi-samadhan-icon",True,1024),("laxmi-samadhan-playstore-512",False,512)]:
    pathlib.Path(name+".svg").write_text(svg(r))
    pathlib.Path("_r.html").write_text(f'<html><body style="margin:0"><img src="{name}.svg" width="{size}" height="{size}" style="display:block"></body></html>')
    subprocess.run([chrome,"--headless","--disable-gpu","--hide-scrollbars","--default-background-color=00000000",f"--window-size={size},{size}",f"--screenshot={pathlib.Path(name+'.png').resolve()}",pathlib.Path("_r.html").resolve().as_uri()],check=True,capture_output=True,timeout=60)
pathlib.Path("_r.html").unlink()

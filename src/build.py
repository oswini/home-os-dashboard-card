# Writes the one file Home Assistant loads: the card with its font inside. python3 src/build.py dist/home-os-card.js
import base64,os,sys
d=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(d+'home-os-card.js').read();assert s.count("FONT = '';")==1
f='data:font/woff2;base64,'+base64.b64encode(open(d+'fonts/public-sans-latin-wght-normal.woff2','rb').read()).decode()
open(sys.argv[1],'w').write(s.replace("FONT = '';",f"FONT = '{f}';").replace('Mockup build: plain JavaScript, no libraries.','Plain JavaScript, no libraries.'))

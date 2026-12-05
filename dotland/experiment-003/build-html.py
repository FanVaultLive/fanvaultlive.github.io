"""Optional build: pip install mistune; python build-html.py. No network access needed after installation."""
from pathlib import Path
import re, html, json, hashlib
import mistune
p=Path(__file__).resolve().parent
md=mistune.create_markdown(escape=True)
def shell(title,body,prefix=''):
 return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{html.escape(title)} | Connecting the Dots</title><link rel="stylesheet" href="{prefix}style.css"></head><body><header><a href="{prefix}index.html">FanVault / Open Fandom</a><span>Dotland Experiment 003 · Fictional demo</span></header><main class="wrap">{body}<footer>Open Fandom · Your content, your choice. <a href="{prefix}README.html">Musician’s guide</a> · <a href="{prefix}credits.html">Credits &amp; provenance</a></footer></main></body></html>'''
for f in sorted(p.rglob('*.md')):
 if any(part.startswith('.') for part in f.relative_to(p).parts):continue
 src=f.read_text(encoding='utf-8'); title=src.splitlines()[0].lstrip('# '); prefix='../'*(len(f.relative_to(p).parts)-1); body=md(src)
 body=re.sub(r'href="([^":#]+)\.md"',r'href="\1.html"',body)
 if f.name=='track-list.md':body=re.sub(r'<a href="(music/[^\"]+\.mp3)">Listen / download MP3</a>',r'<audio controls preload="metadata" src="\1"></audio><a href="\1" download>Download MP3</a>',body)
 f.with_suffix('.html').write_text(shell(title,f'<article class="page"><p><a href="{prefix}index.html">← Album home</a></p>{body}<p><a href="{f.name}">Original Markdown file</a></p></article>',prefix),encoding='utf-8')
# read titles and album details from welcome source; update hero description here for a fully customized site
welcome=(p/'welcome.md').read_text(encoding='utf-8').splitlines(); title=welcome[0].lstrip('# '); subtitle=next((l.strip('*') for l in welcome if l.startswith('**')), 'Digital Album Companion'); intro=next((l for l in welcome[1:] if l and not l.startswith(('#','*','!','-'))),'Explore the album.')
# Use the first local Markdown image in welcome.md as the album cover.
cover='images/cover.svg'
cover_alt='Album cover'
for line in welcome:
 match=re.fullmatch(r'\s*!\[([^\]]*)\]\((images/[A-Za-z0-9._/-]+)\)\s*',line)
 if match:
  candidate=(p/match[2]).resolve()
  if candidate.is_relative_to((p/'images').resolve()) and candidate.is_file():
   cover=match[2]; cover_alt=match[1] or 'Album cover'; break
nav=[('01','The music','Three original playable sketches.','track-list.html'),('02','Liner notes','The story behind the album.','liner-notes.html'),('03','Meet the artist','Meet the fictional band.','artist.html'),('04','Artwork gallery','Original illustrations and album art.','gallery.html'),('05','Collectible cards','Three portable sample cards.','cards/index.html'),('06','Backstage','An imagined artist–fan conversation.','backstage/conversation-001.html'),('07','Follow and respond','RSS, BonBon and conversation links.','follow.html'),('08','Credits','Sources and file integrity.','credits.html'),('09','Make it yours','A guide for musicians and creators.','README.html')]
tiles=''.join(f'<a class="tile" href="{u}"><small>{n} /</small><h3>{t}</h3><p>{d}</p></a>' for n,t,d,u in nav)
body=f'<section class="hero"><img src="{html.escape(cover, quote=True)}" alt="{html.escape(cover_alt, quote=True)}"><div><div class="kicker">Digital album companion · 003</div><h1>{html.escape(title)}</h1><p class="lead">{html.escape(subtitle)}</p><p>{html.escape(intro)}</p><a class="button" href="track-list.html">Explore the music →</a><audio controls preload="metadata" src="music/01-one-little-dot.mp3"></audio><p class="notice">Track 01 · One Little Dot · original sample</p></div></section><h2>Inside the album</h2><div class="tiles">{tiles}</div>'
(p/'index.html').write_text(shell(title,body),encoding='utf-8')
files={str(f.relative_to(p)):hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(p.rglob('*')) if f.is_file() and f.name!='provenance.json' and not any(x in ('.obsidian','.trash','__pycache__') for x in f.relative_to(p).parts)}
(p/'provenance.json').write_text(json.dumps({'experiment':'003','prepared':'2026-12-04','status':'fictional demonstration, not an issued collectible or recording','hash_algorithm':'SHA-256','note':'Integrity of packaged files only; no independent authorship or rights verification. Manifest excludes itself.','files':files},indent=2)+'\n',encoding='utf-8')

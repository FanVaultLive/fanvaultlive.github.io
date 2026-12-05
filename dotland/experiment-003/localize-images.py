"""Localize standalone public GitHub attachment images."""
from pathlib import Path
from html.parser import HTMLParser
import hashlib, os, re, subprocess, tempfile

ROOT = Path(__file__).resolve().parent
URL = r'https://github\.com/user-attachments/assets/[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}'
TYPES = {'image/png': '.png', 'image/jpeg': '.jpg', 'image/webp': '.webp', 'image/gif': '.gif'}
cache = {}

def localize(url, note):
    if not re.fullmatch(URL, url):
        raise ValueError('Unexpected attachment URL')
    if url not in cache:
        if len(cache) >= 20:
            raise ValueError('Too many new attachments in one build')
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)/'image'
            subprocess.run(['curl','--fail','--silent','--show-error','--location','--max-redirs','5','--proto','=https','--proto-redir','=https','--max-time','30','--max-filesize','20000000','-o',str(target),url], check=True)
            mime = subprocess.check_output(['file','--brief','--mime-type',str(target)], text=True).strip()
            if mime not in TYPES or not 0 < target.stat().st_size <= 20000000:
                raise ValueError('Unsupported image type or size')
            data = target.read_bytes()
            path = ROOT/'images'/('github-'+hashlib.sha256(data).hexdigest()+TYPES[mime])
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(data)
            cache[url] = path
    return Path(os.path.relpath(cache[url], note.parent)).as_posix()

class ImageTag(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.attrs = {}
    def handle_starttag(self, tag, attrs):
        if tag == 'img':
            self.attrs = dict(attrs)
    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)

def process(note):
    source = note.read_text(encoding='utf-8')
    def html_image(match):
        parser = ImageTag()
        parser.feed(match.group())
        url = parser.attrs.get('src') or ''
        if not re.fullmatch(URL, url):
            return match.group()
        alt = re.sub(r'[\[\]\\\r\n]', ' ', parser.attrs.get('alt') or 'Image')
        return '!['+alt+']('+localize(url,note)+')'
    def md_image(match):
        return '!['+match[1]+']('+localize(match[2],note)+')'
    lines = source.splitlines(keepends=True)
    fence = None
    for i, line in enumerate(lines):
        marker = re.match(r'^ {0,3}(\x60{3,}|~{3,})', line)
        if marker:
            token = marker[1]
            if fence is None:
                fence = token
            elif token[0] == fence[0] and len(token) >= len(fence):
                fence = None
            continue
        if fence is not None or line.startswith(('    ', '\t')):
            continue
        if re.fullmatch(r'\s*<img\b[^>]*>\s*', line, re.I):
            lines[i] = re.sub(r'(?i)<img\b[^>]*>', html_image, line)
        elif re.fullmatch(r'\s*!\[[^\]\n]*\]\('+URL+r'\)\s*', line):
            lines[i] = re.sub(r'!\[([^\]\n]*)\]\(('+URL+r')\)',md_image,line)
    result = ''.join(lines)
    if result != source:
        note.write_text(result,encoding='utf-8')
        print('Localized images in',note.relative_to(ROOT))

if __name__ == '__main__':
    for note in sorted(ROOT.rglob('*.md')):
        if not any(p.startswith('.') for p in note.relative_to(ROOT).parts):
            process(note)

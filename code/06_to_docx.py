"""Light Markdown -> DOCX converter for the paper (headings, paragraphs, bold/italic, tables, lists)."""
import re, sys
from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

src, dst = sys.argv[1], sys.argv[2]
doc = Document()
style = doc.styles['Normal']
style.font.name = 'Georgia'
style.font.size = Pt(11)

def add_runs(p, text):
    # split on **bold** and *italic*
    tokens = re.split(r'(\*\*.*?\*\*|\*[^*]+?\*)', text)
    for t in tokens:
        if not t:
            continue
        if t.startswith('**') and t.endswith('**'):
            r = p.add_run(t[2:-2]); r.bold = True
        elif t.startswith('*') and t.endswith('*') and len(t) > 2:
            r = p.add_run(t[1:-1]); r.italic = True
        else:
            p.add_run(t)

lines = open(src, encoding='utf-8').read().splitlines()
i = 0
while i < len(lines):
    line = lines[i]
    if line.startswith('#'):
        level = len(line) - len(line.lstrip('#'))
        text = line.lstrip('#').strip()
        h = doc.add_heading('', level=min(level, 4))
        add_runs(h, re.sub(r'\*\*(.*?)\*\*', r'\1', text))
    elif line.strip().startswith('|'):
        # collect table block
        block = []
        while i < len(lines) and lines[i].strip().startswith('|'):
            block.append(lines[i]); i += 1
        rows = [[c.strip() for c in r.strip().strip('|').split('|')] for r in block]
        rows = [r for r in rows if not all(set(c) <= set('-: ') for c in r)]
        if rows:
            t = doc.add_table(rows=len(rows), cols=len(rows[0]))
            t.style = 'Light Grid Accent 1'
            for ri, r in enumerate(rows):
                for ci, c in enumerate(r):
                    if ci < len(t.rows[ri].cells):
                        cell_p = t.rows[ri].cells[ci].paragraphs[0]
                        add_runs(cell_p, re.sub(r'\*\*(.*?)\*\*', r'\1', c))
        continue
    elif re.match(r'^\s*[-*] ', line):
        p = doc.add_paragraph(style='List Bullet')
        add_runs(p, re.sub(r'^\s*[-*] ', '', line))
    elif re.match(r'^\s*\d+\. ', line):
        p = doc.add_paragraph(style='List Number')
        add_runs(p, re.sub(r'^\s*\d+\. ', '', line))
    elif line.strip() == '---':
        doc.add_paragraph()
    elif line.strip():
        p = doc.add_paragraph()
        add_runs(p, line)
    i += 1

doc.save(dst)
print('saved', dst)

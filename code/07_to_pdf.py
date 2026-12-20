"""Markdown -> PDF via reportlab (headings, paragraphs, bold/italic, tables, lists, embedded figures)."""
import re, sys, os
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
                                PageBreak, Image, ListFlowable, ListItem)

src, dst = sys.argv[1], sys.argv[2]
styles = getSampleStyleSheet()
S = {
    'Title': ParagraphStyle('T', parent=styles['Title'], fontName='Times-Bold', fontSize=17, leading=22, spaceAfter=10),
    'H2': ParagraphStyle('H2', parent=styles['Heading1'], fontName='Times-Bold', fontSize=14, leading=18, spaceBefore=14, spaceAfter=6),
    'H3': ParagraphStyle('H3', parent=styles['Heading2'], fontName='Times-Bold', fontSize=12, leading=15, spaceBefore=10, spaceAfter=4),
    'H4': ParagraphStyle('H4', parent=styles['Heading3'], fontName='Times-Bold', fontSize=11, leading=14, spaceBefore=8, spaceAfter=4),
    'Body': ParagraphStyle('B', parent=styles['Normal'], fontName='Times-Roman', fontSize=10.5, leading=14.5, spaceAfter=6),
    'Cell': ParagraphStyle('C', parent=styles['Normal'], fontName='Times-Roman', fontSize=8.5, leading=10.5),
}

def md_inline(text):
    text = text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    text = text.replace('`', '')
    text = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', text)
    text = re.sub(r'\*(.*?)\*', r'<i>\1</i>', text)
    return text

lines = open(src, encoding='utf-8').read().splitlines()
story = []
i = 0
FIGMAP = {'fig1': 'output/figures/fig1_covered_eu_noneu.png',
          'fig2': 'output/figures/fig2_covered_share.png',
          'fig3': 'output/figures/fig3_event_study.png'}
figs_inserted = False

def flush_table(block):
    rows = [[c.strip() for c in r.strip().strip('|').split('|')] for r in block]
    rows = [r for r in rows if not all(set(c) <= set('-: ') for c in r)]
    if not rows:
        return
    ncol = max(len(r) for r in rows)
    data = [[Paragraph(md_inline(c), S['Cell']) for c in (r + [''] * (ncol - len(r)))] for r in rows]
    avail = 17 * cm
    t = Table(data, colWidths=[avail / ncol] * ncol)
    t.setStyle(TableStyle([
        ('GRID', (0, 0), (-1, -1), 0.4, colors.grey),
        ('BACKGROUND', (0, 0), (-1, 0), colors.Color(0.9, 0.93, 0.97)),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.Color(0.97, 0.97, 0.97)]),
    ]))
    story.append(t)
    story.append(Spacer(1, 8))

def add_image(path, caption=None):
    from PIL import Image as PILImage
    iw, ih = PILImage.open(path).size
    w = 15 * cm
    story.append(Image(path, width=w, height=w * ih / iw))
    if caption:
        story.append(Paragraph(md_inline(f'*{caption}*'),
            ParagraphStyle('Cap', parent=S['Body'], fontSize=9, leading=12,
                           alignment=1, spaceAfter=10)))
    else:
        story.append(Spacer(1, 10))

def add_table_file(path, caption):
    if not os.path.exists(path):
        return
    story.append(Paragraph(md_inline(f'**{caption}**'), S['H4']))
    if path.endswith('.csv'):
        import csv as _csv
        with open(path, encoding='utf-8') as f:
            block = ['|' + '|'.join(r) + '|' for r in _csv.reader(f) if r]
    else:
        with open(path, encoding='utf-8') as f:
            block = [ln.rstrip('\n') for ln in f if ln.strip().startswith('|')]
    flush_table(block)

APPENDIX_FIGS = [
    ('output/figures/fig1_covered_eu_noneu.png',
     'Figure 1. India\u2019s CBAM-covered exports, EU vs non-EU destinations, 2012\u20132024 (USD bn). Source: BACI, author\u2019s calculations.'),
    ('output/figures/fig2_covered_share.png',
     'Figure 2. Covered products as a share of India\u2019s exports to the EU, 2012\u20132024. Source: BACI, author\u2019s calculations.'),
    ('output/figures/fig3_event_study.png',
     'Figure 3. Event study: covered \u00d7 EU coefficients by year (reference 2021), PPML with product-year and destination-year FE, clustered by product.'),
]
APPENDIX_TABLES = [
    ('output/tables/D1_covered_eu_noneu.csv',
     'Table D1. India\u2019s covered exports, EU vs non-EU, 2012\u20132024 (USD bn).'),
    ('output/tables/T1_baseline_ann.md', 'Table T1. Baseline triple-difference, announcement window.'),
    ('output/tables/T2_baseline_rep.md', 'Table T2. Baseline with reporting-phase increment.'),
    ('output/tables/T3_quantity_ann.md', 'Table T3. Quantity margin, announcement window.'),
    ('output/tables/T4_continuous_ann.md', 'Table T4. Continuous treatment: default embedded CO2 intensity.'),
    ('output/tables/T5_event_study.md', 'Table T5. Event-study coefficients (reference year 2021).'),
    ('output/tables/T6b_placebo2018_clean.md', 'Table T6. Placebo: fake 2018 treatment date, pre-2022 sample.'),
    ('output/tables/T7_cluster_dest.md', 'Table T7. Alternative clustering (by destination).'),
    ('output/tables/T8_droptop.md', 'Table T8. Dropping the five highest-value products.'),
    ('output/tables/T9_euonly.md', 'Table T9. EU-only 2\u00d72 DiD check.'),
]

while i < len(lines):
    line = lines[i]
    if line.startswith('#'):
        level = len(line) - len(line.lstrip('#'))
        text = line.lstrip('#').strip()
        style = {1: 'Title', 2: 'H2', 3: 'H3'}.get(level, 'H4')
        story.append(Paragraph(md_inline(re.sub(r'\*\*(.*?)\*\*', r'\1', text)), S[style]))
        # Appendix: embed figures and estimation tables after the appendix heading
        if not figs_inserted and level == 2 and text.strip().lower().startswith('appendix'):
            figs_inserted = True
            story.append(Spacer(1, 6))
            for fpath, cap in APPENDIX_FIGS:
                if os.path.exists(fpath):
                    add_image(fpath, cap)
            for tpath, cap in APPENDIX_TABLES:
                add_table_file(tpath, cap)
    elif line.strip().startswith('|'):
        block = []
        while i < len(lines) and lines[i].strip().startswith('|'):
            block.append(lines[i]); i += 1
        flush_table(block)
        continue
    elif re.match(r'^\s*[-*] ', line):
        items = []
        while i < len(lines) and re.match(r'^\s*[-*] ', lines[i]):
            items.append(re.sub(r'^\s*[-*] ', '', lines[i])); i += 1
        story.append(ListFlowable([ListItem(Paragraph(md_inline(x), S['Body'])) for x in items], bulletType='bullet'))
        continue
    elif line.strip() == '---':
        story.append(Spacer(1, 6))
    elif line.strip():
        story.append(Paragraph(md_inline(line), S['Body']))
    i += 1

def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont('Times-Roman', 8.5)
    canvas.drawCentredString(A4[0] / 2, 1.2 * cm, f'{doc.page}')
    canvas.restoreState()

doc = SimpleDocTemplate(dst, pagesize=A4,
                        leftMargin=2.2 * cm, rightMargin=2.2 * cm,
                        topMargin=2 * cm, bottomMargin=2 * cm,
                        title='Carbon Borders Without Carbon Bills')
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print('saved', dst)

#!/usr/bin/env python3
"""Build the one-page, monochrome investment/CS resume (ReportLab)."""
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.lib.colors import black

OUT = Path(__file__).with_name('Sherif_Morsi_Resume.pdf')
c = canvas.Canvas(str(OUT), pagesize=letter, pageCompression=1, invariant=1)
c.setTitle('Sherif Morsi - Resume')
c.setAuthor('Sherif Morsi')
c.setSubject('Institutional investing, portfolio construction and quantitative research')
L, R = 36, 576
Y = 756
BODY = 10.2
LEAD = 12.0

def line(s, size=BODY, font='Helvetica', x=L, right=False, center=False):
    c.setFont(font, size)
    if right:
        c.drawRightString(x, Y, s)
    elif center:
        c.drawCentredString(x, Y, s)
    else:
        c.drawString(x, Y, s)

def paragraph(markup, indent=0, size=BODY, leading=LEAD):
    global Y
    st = ParagraphStyle('body', fontName='Helvetica', fontSize=size, leading=leading,
                        textColor=black, spaceAfter=0, allowWidows=1, allowOrphans=1)
    p = Paragraph(markup, st)
    _, h = p.wrap(R-L-indent, 1000)
    p.drawOn(c, L+indent, Y-h+leading-size*0.15)
    Y -= h

def section(s):
    global Y
    Y -= 8
    line(s, 12.1, 'Helvetica-Bold')
    c.setLineWidth(.55); c.line(L, Y-3, R, Y-3)
    Y -= 15

def pair(left, right='', font='Helvetica-Bold', size=10.4, rfont='Helvetica'):
    global Y
    if stringWidth(left,font,size)+stringWidth(right,rfont,10.1)>R-L-19:
        raise ValueError('Heading too wide: '+left)
    line(left,size,font,L+10)
    line(right,10.1,rfont,R,right=True)
    Y -= 12.3

def bullet(s):
    line('-',BODY,'Helvetica',L+11)
    paragraph(s,indent=21)

def gap(n=3):
    global Y
    Y -= n

def links(parts, size=9.4):
    global Y
    widths=[stringWidth(t,'Helvetica',size) for t,_ in parts]
    x=(L+R-sum(widths))/2
    for (t,url),w in zip(parts,widths):
        line(t,size,x=x)
        if url:
            c.setLineWidth(.35);c.line(x,Y-1.5,x+w,Y-1.5)
            c.linkURL(url,(x,Y-2,x+w,Y+size),relative=0,thickness=0)
        x+=w
    Y-=11.8

def project(title, tools, url, page):
    global Y
    left=L+10
    line(title,10.4,'Helvetica-Bold',left)
    x=left+stringWidth(title,'Helvetica-Bold',10.4)+6
    sep=' | '
    if x+stringWidth(sep+tools+' | GitHub | Research','Helvetica',9.6)>R:
        raise ValueError('Project heading too wide: '+title)
    line(sep+tools+' | ',9.6,'Helvetica-Oblique',x)
    x+=stringWidth(sep+tools+' | ','Helvetica-Oblique',9.6)
    for label,target in [('GitHub',url),('Research',page)]:
        w=stringWidth(label,'Helvetica-Bold',9.6)
        line(label,9.6,'Helvetica-Bold',x)
        c.setLineWidth(.35);c.line(x,Y-1.5,x+w,Y-1.5)
        c.linkURL(target,(x,Y-2,x+w,Y+10),relative=0,thickness=0)
        x+=w
        if label=='GitHub':
            line(' | ',9.6,x=x);x+=stringWidth(' | ','Helvetica',9.6)
    Y-=13.2

line('Sherif Morsi',24,'Helvetica-Bold',(L+R)/2,center=True)
Y-=16
links([('Montréal, QC, Canada | +1 (438) 596-6468 | ',None),('shmorsi@outlook.com','mailto:shmorsi@outlook.com')])
links([('Canadian Permanent Resident | ',None),('LinkedIn','https://www.linkedin.com/in/sherif-morsi-a17628295/'),(' | ',None),('github.com/shmorsi','https://github.com/shmorsi'),(' | ',None),('shmorsi.github.io','https://shmorsi.github.io/')])
section('Summary')
paragraph('Computer Science student and incoming <b>National Bank AI Developer Intern</b> targeting institutional investing, portfolio construction and quantitative research. Independent research in <b>asset allocation, pension asset-liability management, global macro and financial risk</b>, using Python, SQL and empirical validation.')
section('Education')
pair('Concordia University','Montréal, QC, Canada')
pair('Bachelor of Computer Science','Expected May 2028',rfont='Helvetica-Oblique')
bullet('<b>Availability:</b> Fall 2027 or Winter 2028, 4- or 8-month internships')
bullet('<b>Coursework:</b> Financial Markets, Probability, Linear Algebra, Machine Learning, Data Structures &amp; Algorithms')
bullet('<b>Activities:</b> Member, QUARCC (Quantitative Research and Competitions Club)')
section('Experience')
pair('Artificial Intelligence Developer Intern (Incoming)','Jan 2027 start')
pair('National Bank of Canada (National Bank Direct Brokerage)','Montréal, QC, Canada',rfont='Helvetica-Oblique')
bullet('Selected to contribute to <b>AI agents</b>, user interfaces, databases and secure API integrations for a self-directed investing platform using AWS and Amazon Bedrock.')
gap()
pair('AI & Machine Learning Intern','Aug 2026 – Sep 2026')
pair('Nokia × Orange Egypt Hybrid Internship Program','Cairo, Egypt',rfont='Helvetica-Oblique')
bullet('Built <b>PyTorch</b> forecasts of 5G energy demand and data pipelines supporting network optimization.')
bullet('Trained in agentic AI for intent-based network slicing; presented to cross-functional engineering teams.')
gap()
pair('Credit Analyst Job Shadow','Aug 2025 – Sep 2025')
pair('Qatar National Bank (QNB)','Cairo, Egypt',rfont='Helvetica-Oblique')
bullet('Supported SME credit review, including probability of default (PD) and IFRS 9 expected credit loss (ECL), with financial-record validation in <b>Python and SQL</b>.')
bullet('Automated a recurring Excel credit report with VBA and developed Power BI reporting dashboards.')
section('Projects')
project('Institutional Portfolio Construction & Risk Analytics','Python, PyTorch, CVXPY, SQL','https://github.com/shmorsi/deep-portfolio-constructor','https://shmorsi.github.io/projects/toolkit.html')
bullet('Built and evaluated long-only strategies across 30 US industries in a <b>pre-registered walk-forward backtest</b> (1960–2026): +0.58% annual log growth versus the market, net of costs, not statistically significant.')
bullet('Implemented <b>Black-Litterman, factor risk, tracking-error budgets</b>, Brinson attribution in SQL, VaR validation, FX hedging and private-market commitment pacing; tested derivatives and yield-curve analytics.')
gap()
project('Pension Asset-Liability Management','Python, PyTorch, Excel','https://github.com/shmorsi/deep-portfolio-constructor/tree/main/src/dpc/pension','https://shmorsi.github.io/projects/pension-lab.html')
bullet('Modelled a 90%-funded pension plan with 60 years of inflation-indexed liabilities; compared liability-driven investing (LDI), glide paths and dynamic allocation across <b>10,000 simulated futures</b>.')
bullet('Reduced simulated sponsor cost from $9.9 to $5.0 per $100 promised; historical testing found <b>no detectable improvement</b> over the glide path. Built Excel funding and liquidity stress models.')
gap()
project('Global Macro & Cross-Asset Research','Python, Econometrics','https://github.com/shmorsi/world-shock-lab','https://shmorsi.github.io/projects/world-shock-lab.html')
bullet('Estimated Federal Reserve, Bank of Canada and OPEC surprise effects across <b>53 markets</b> using event studies and econometric identification; replicated 11 of 13 published findings.')
bullet('Benchmarked ML against linear models (no detectable mean-forecast improvement) and applied monetary policy shocks to pension funding and multi-asset scenario analysis.')
section('Technical Skills')
paragraph('<b>Investing &amp; Risk:</b> Portfolio Construction, Asset Allocation, ALM/LDI, Black-Litterman, Factor Risk, Tracking Error, Performance Attribution, VaR/CVaR, Fixed Income, Duration, Derivatives, Credit Risk, PD, IFRS 9 ECL',indent=10)
paragraph('<b>Programming &amp; Analytics:</b> Python, SQL, Excel/VBA, Power BI, pandas, NumPy, SciPy, CVXPY, DuckDB, Git, pytest',indent=10)
paragraph('<b>AI &amp; Engineering:</b> PyTorch, Machine Learning, Time-Series Forecasting, LLM Agents, RAG, AWS, Amazon Bedrock, Docker, FastAPI, CI/CD',indent=10)
paragraph('<b>Certifications:</b> Anthropic Building with the Claude API; IBM Machine Learning with Python',indent=10)
paragraph('<b>Languages:</b> English (fluent), Arabic (native), French (beginner)',indent=10)
assert 30<=Y<=65, f'Unexpected bottom margin: {Y:.1f}'
c.showPage();c.save()
print(f'{OUT} | bottom {Y:.1f}pt')

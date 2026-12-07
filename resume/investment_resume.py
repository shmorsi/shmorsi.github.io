#!/usr/bin/env python3
"""Build the one-page investment resume. Requires reportlab; no network."""
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
from reportlab.pdfbase.pdfmetrics import stringWidth

OUT = Path(__file__).with_name('Sherif_Morsi_Resume.pdf')
c = canvas.Canvas(str(OUT), pagesize=letter, pageCompression=1, invariant=1)
c.setTitle('Sherif Morsi | Investment Research Resume')
c.setAuthor('Sherif Morsi')
c.setSubject('Institutional investing, portfolio construction, global macro and quantitative research')
L, R, W = 40, 572, 532
ink, muted, rule = map(HexColor, ('#17202B','#405060','#B9C3CE'))
y = 755

def text(s, size=10.1, bold=False, x=L, color=ink):
    global y
    c.setFont('Helvetica-Bold' if bold else 'Helvetica', size)
    c.setFillColor(color)
    c.drawString(x,y,s)
    y -= size+3

def section(s):
    global y
    y -= 8
    text(s.upper(),10.7,True)
    c.setStrokeColor(rule); c.setLineWidth(.65); c.line(L,y+3,R,y+3)
    y -= 7

def head(s,date=''):
    global y
    if stringWidth(s,'Helvetica-Bold',10.5)+stringWidth(date,'Helvetica',9.4)>W-12: raise ValueError(s)
    c.setFont('Helvetica',9.4); c.setFillColor(muted); c.drawRightString(R,y,date)
    text(s,10.5,True)

def para(s,bullet=False):
    global y
    x=L+10 if bullet else L
    lines=simpleSplit(s,'Helvetica',10.0,R-x)
    if bullet:
        c.setFillColor(ink);c.circle(L+2,y+3,1.35,stroke=0,fill=1)
    for line in lines: text(line,10.0,x=x)
    y -= 1

def project(s,url):
    global y
    c.setFillColor(ink);c.setFont('Helvetica-Bold',10.5);c.drawString(L,y,s)
    c.setFillColor(muted);c.setFont('Helvetica',9.5);c.drawRightString(R,y,'Research / code')
    c.linkURL(url,(R-75,y-2,R,y+10),relative=0,thickness=0)
    y -= 15

def gap():
    global y
    y -= 4

text('Sherif Morsi',24,True)
text('Montreal, QC | +1 (438) 596-6468 | shmorsi@outlook.com',10,color=muted)
for label,url,x in [('shmorsi.github.io','https://shmorsi.github.io/',40),('github.com/shmorsi','https://github.com/shmorsi',156),('LinkedIn','https://www.linkedin.com/in/sherif-morsi-a17628295/',285)]:
    c.setFont('Helvetica',9.8);c.setFillColor(muted);c.drawString(x,y,label);c.linkURL(url,(x,y-2,x+stringWidth(label,'Helvetica',9.8),y+10),relative=0,thickness=0)
y-=15
section('Profile')
para('Computer Science student and incoming National Bank AI Developer Intern pursuing institutional investing, portfolio construction and global macro research. Independent research in asset-liability management, factor risk and empirical financial modelling.')
section('Education')
head('Concordia University | Bachelor of Computer Science','Expected May 2028')
para('Availability: Fall 2027 or Winter 2028 (4 or 8 months). Coursework: Financial Markets, Probability, Linear Algebra, Machine Learning, Data Structures. Member, QUARCC.')
section('Experience')
head('National Bank Direct Brokerage | Incoming AI Developer Intern','Jan 2027 start')
para('Selected to contribute to AI agents, user interfaces, databases and secure API integrations for a self-directed investment platform.',True)
gap()
head('Nokia / Orange Egypt | AI & Machine Learning Intern','Aug - Sep 2026')
para('Built PyTorch forecasts of 5G energy demand and telemetry pipelines supporting network optimization; trained in agentic AI for network slicing.',True)
gap()
head('Qatar National Bank | Credit Analyst Job Shadow','Aug - Sep 2025')
para('Supported SME credit review through Python and SQL financial-record validation; exposure to probability of default and IFRS 9 expected credit loss.',True)
section('Selected investment research')
project('Institutional Portfolio Construction & Risk Analytics','https://github.com/shmorsi/deep-portfolio-constructor')
para('Evaluated long-only allocation across 30 US industries (1960-2026), net of trading costs; +0.58% annual log growth versus market, not statistically significant.',True)
para('Implemented Black-Litterman, factor risk, tracking-error budgets, Brinson attribution in SQL, VaR validation, FX hedging and private-market pacing.',True)
gap()
project('Pension Asset-Liability Management','https://shmorsi.github.io/projects/pension-lab.html')
para('Modelled a 90%-funded plan with inflation-indexed liabilities; evaluated LDI and dynamic allocation across 10,000 simulated futures.',True)
para('Learned policy reduced simulated sponsor cost ($5.0 vs $9.9 per $100); historical evaluation found no detectable improvement over the glide path.',True)
gap()
project('Global Macro & Cross-Asset Research','https://github.com/shmorsi/world-shock-lab')
para('Estimated Fed, Bank of Canada and oil-shock responses across 53 markets using event studies and econometric identification; replicated 11 of 13 published findings.',True)
para('Benchmarked machine learning against linear models and built cross-asset scenario analysis; no detectable mean-forecast improvement.',True)
section('Technical skills')
para('Investing: Asset allocation, ALM/LDI, fixed income, duration, derivatives, factor risk, VaR/CVaR, attribution. Tools: Python, SQL, Excel/VBA, Power BI, PyTorch, pandas, NumPy, SciPy, CVXPY, DuckDB, Git. Languages: English (fluent), Arabic (native), French (beginner).')
if y<32: raise ValueError(f'Content exceeds page: {y}')
c.showPage();c.save()
print(OUT, 'bottom:',y)

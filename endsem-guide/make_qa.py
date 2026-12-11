# Collects every sample question and answer into src-qa/01-qa.html (endsem edition).
# Run: python3 make_qa.py && node build.js --qa
import glob
import re


def blocks(s, cls):
    """Return every complete <div class="cls">...</div> block in s."""
    out, i, tag = [], 0, f'<div class="{cls}">'
    while (a := s.find(tag, i)) >= 0:
        depth, j = 0, a
        while True:
            o, c = s.find('<div', j), s.find('</div>', j)
            if o != -1 and o < c:
                depth, j = depth + 1, o + 4
            else:
                depth, j = depth - 1, c + 6
                if depth == 0:
                    break
        out.append(s[a:j])
        i = j
    return out


def part_head(letter, title, sub):
    return (f'<section class="session"><div class="session-head"><div class="session-num"><small>PART</small>{letter}</div>'
            f'<div class="session-title"><h1>{title}</h1><div class="readings">{sub}</div></div></div>')


front = open('src/00-front.html', encoding='utf-8').read()
template = re.sub(r'<p class="small">.*?</p>', '', blocks(front[front.find('<div class="box support"><span class="box-title">Answer template'):], 'box support')[0], flags=re.S)
rules = blocks(front[front.find('<div class="box key"><span class="box-title">Marking rubric'):], 'box key')[0]

# Part A: the professor's own discussion questions, with the short answer plan from each session's exam corner.
prof_qs = []
for f in sorted(glob.glob('src/[12][0-9]-session*.html')):
    s = open(f, encoding='utf-8').read()
    num = re.search(r'<small>SESSION</small>(\d+)', s).group(1)
    title = re.sub(r'<[^>]+>', '', re.search(r'<h1>(.*?)</h1>', s).group(1))
    exam = blocks(s, 'box exam')
    if exam:
        body = exam[0].replace('<div class="box exam">', '<div class="box exam">', 1)
        body = re.sub(r'<p><b>Traps:</b>.*?</p>', '', body, flags=re.S)
        prof_qs.append(f'<div class="avoid"><h2>Session {num} · {title}</h2>\n{body}\n</div>')

session_answers = []
for f in sorted(glob.glob('src/[12][0-9]-session*.html')):
    s = open(f, encoding='utf-8').read()
    m = re.search(r'<small>SESSION</small>(\d+)', s)
    if not m:
        continue
    title = re.sub(r'<[^>]+>', '', re.search(r'<h1>(.*?)</h1>', s).group(1))
    for a in blocks(s, 'answer'):
        session_answers.append(f'<h2 class="qa-h">Session {m.group(1)} · {title}</h2>\n{a}')

syn = open('src/30-synthesis.html', encoding='utf-8').read()
strip_h2 = lambda t: re.sub(r'<h2>S\.\d[^\n]*</h2>', '', t)
short_plans = strip_h2(syn[syn.find('<h2>S.5'):syn.find('<h2>S.6')])
essay_plans = strip_h2(syn[syn.find('<h2>S.6'):syn.find('<h2>S.7')])

html = [
    '''<div class="cover" style="min-height:auto"><div class="top">
<div class="kicker">BMS-01 · World &amp; Indian History · End-term</div>
<h1>History Endsem: <span>Model Answers</span></h1>
<div class="sub">All the sample questions and answers in one place: the likely essay questions from each session's exam corner, a full model answer for every session (Sessions 15, 17–26) that cites the readings with page numbers, and essay plans that combine sessions.</div>
</div></div>
<h2>How to use these answers</h2>''',
    '<div class="grid2">', rules, template, '</div>',
    '''<div class="box key"><span class="box-title">What's inside</span><ol class="tight">
<li><b>Part A</b>: likely essay questions and the professor's discussion questions for each session.</li>
<li><b>Part B</b>: full model answers for each session (15, 17–26), citing pages (printed page, with the Compendium PDF page in brackets in the main guide).</li>
<li><b>Part C</b>: ten more answer plans and six essay plans that combine sessions.</li></ol>
<p>Don't memorise word for word. Learn the <b>structure</b> (introduction → evidence → counter-evidence → critical engagement → conclusion) and the <b>names, dates and examples</b>.</p></div>''',
    part_head('A', 'Likely Questions for Each Session', 'From each session\'s exam corner: likely essays and the professor\'s discussion questions.'),
    *prof_qs, '</section>',
    part_head('B', 'Model Answers for Every Session', 'Each answer is worth 25 marks in the exam and follows the rubric: introduction, evidence, counter-evidence, critical engagement with sources, conclusion. Expand each to 1,000–1,400 words.'),
    *session_answers, '</section>',
    part_head('C', 'More Answer Plans', 'Ten plans for one or two sessions and six essays that combine sessions. Write each one as paragraphs, not bullet points.'),
    '<h2>Answer plans (one or two sessions)</h2>', short_plans,
    '<h2>Cross-session essay plans (25 marks)</h2>', essay_plans, '</section>',
]
out = '\n'.join(html)
open('src-qa/01-qa.html', 'w', encoding='utf-8').write(out)
print(f'{len(prof_qs)} professor question blocks; {len(session_answers)} session answers; <div {out.count("<div")} / </div> {out.count("</div>")}')

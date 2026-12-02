import json
CW=open('/home/claude/cwsp-wolf/accelerator/src/assets/cwsp.b64').read(); NC=open('/home/claude/cwsp-wolf/accelerator/src/assets/ncs.b64').read()
D='https://docs.google.com/document/d/'; S='https://docs.google.com/spreadsheets/d/'; F='https://drive.google.com/drive/folders/'
units={
 'sts':{'name':'Science, Technology and Society','short':'STS','wb':'https://cwspwolf.com/accelerator/sts.html','wbl':'sts.html','folder':F+'1xVyAVOmBtP-X85tMaZK3cTqB8CZHRf1l',
  'doc':D+'1MlbPZWD53KrPYBL9RMHtToJtBF3e5MU1OgZd-LwpH3w/edit','sheet':S+'1ZCB3YD8tuJKnrfoTeF4kujB2dHmppA7VxcvY3EBDdTA/edit','ws':S+'1TsyC8udpZjqhvwnrlHxfLeUrYjj8btqtZF3op8eXGns/edit','corpus':F+'1w7NKpTlNZed3eM2vjUbeQe1l7PmFDWdW',
  'programs':'STS BA and BS, which file one set of outcomes','lead':'Madhusudan Katti and Patsy Sibley, with a graduate assistant',
  'stats':[['2','outcome statements on file'],['0','counted as communication (both name a cognitive verb only)'],['2 of 31','universities with unit-level AI language, both in host units'],['9','menu items, including AI as object of study']],
  'record':"Texas A&M History and Arizona's College of Information Science carry AI language. Handbooks at eight more institutions were read and are silent, and 21 publish nothing at the unit level. NC State STS has no unit document, so the campus rule governs."},
 'english':{'name':'English','short':'English','wb':'https://cwspwolf.com/accelerator/english.html','wbl':'english.html','folder':F+'1ghtYvXH1we9591CQRq4K3UCYE506uu_i',
  'doc':D+'1IW0XWKNLFFRV6cyOXQXTvlyiEie5F_FX-TloJWdPFqI/edit','sheet':S+'1z9q_tteKa24pVQYin_WSLekbonhiZop3Gd-kDsnixd8/edit','ws':S+'1-npUJrL4BN72ovVEIyr3IfLIn-PoPh6kcdspkzQjSVs/edit','corpus':F+'1b1ys0d644uAA5xtp4tHalqCx1BfU2oxf',
  'programs':'English BA, English MA, Creative Writing MFA, and Technical Communication MS, with the CRDM PhD and the Digital Humanities certificate, and the AI Learning Pathway as a planned certificate','lead':'Huiling Ding and Jason Swarts (AI Learning Pathway), Christin Phelps and Elizabeth Wagner (Professional Writing)',
  'stats':[['72','outcome statements on file across six programs'],['30 of 46','learning outcomes counted as communication'],['17 of 31','universities with unit-level AI documents in English'],['10','menu items, including writing support outside class']],
  'record':"Most English units leave the rule to each instructor, and first-year writing programs, writing centers, and graduate handbooks hold the rules there are. NC State English has no published policy, but the faculty has decided against AI in grading or responding to student work and against detectors."},
 'psychology':{'name':'Psychology','short':'Psychology','wb':'https://cwspwolf.com/accelerator/psychology.html','wbl':'psychology.html','folder':F+'1lxLjr037CkyfsTRjVLGYeAziwgP-335N',
  'doc':D+'13QWrz_gzjI4PsUus-K3WxP75K-E1N2hOaXRNMAr-XIE/edit','sheet':S+'1soOTYe-L4vtKV3_DM4XithCTh3n4WsBC-JAB8Pabo5c/edit','ws':S+'1Pg-LFe7_ydfoRrQjJ8NpR-7y2BIrcjXGHLkOMIY5Om8/edit','corpus':F+'1qMsorIf0TCRhCOjH687zbpGiJlg5bLea',
  'programs':'Psychology BA, MS, and PhD, where the MS and PhD file the same six outcomes','lead':'Daniel Gruehn, with the undergraduate committee',
  'stats':[['5 + 6','outcome statements on file (BA, then MS and PhD)'],['1 + 1','counted as communication'],['15 of 31','universities with unit-level AI documents in psychology'],['11','menu items, including exams, theses, and clinical training']],
  'record':"Nearly every rule governs a graduate milestone: comprehensive and qualifying exams, theses and dissertations, or clinical training. No department located sets a rule for undergraduate coursework. NC State Psychology has no unit document, so the campus rule governs every milestone."}}
U=json.dumps(units)
html=r'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>AI Policy Lab Reader's Guide | NC State CWSP</title><meta name="robots" content="noindex, nofollow">
<style>
/* VOICE: a program office's field guide, plain and exact, for faculty new to this work
   IDEA: the folder itself, drawn as tabbed files in the order a working group opens them
   PICTURE: a folder map with numbered files, rewired by the unit picker
   COLOUR and TYPE: NC State Wolfpack Red #CC0000, black, white, light gray panels; Arial
   LAYOUT: red brand strip, title and unit picker, folder map, then role, files, order, entry anatomy, glance, terms */
:root{color-scheme:only light;--bg:#fff;--ink:#000;--soft:#4a4a4a;--panel:#fff;--line:#bdbdbd;--red:#CC0000;--redbg:#CC0000;--tab:#fff}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.55 Arial,"Helvetica Neue",Helvetica,sans-serif;overflow-x:clip}
a{color:var(--red);text-underline-offset:2px}a:focus-visible,button:focus-visible{outline:3px solid var(--red);outline-offset:2px}
.strip{background:var(--redbg);display:flex;align-items:center;justify-content:space-between;gap:16px;padding:10px max(5vw,16px)}
.strip img{height:46px;display:block}.strip span{color:#fff;font-size:15px;font-weight:700}
.wrap{max-width:1240px;margin:0 auto}
.band{padding:clamp(28px,4vw,56px) max(5vw,16px)}
.band+.band{border-top:1px solid var(--line)}
h1{font-size:clamp(32px,4.6vw,48px);line-height:1.05;margin:0 0 14px;text-wrap:balance}
h2{font-size:clamp(24px,3vw,32px);line-height:1.1;margin:0 0 10px;text-wrap:balance}
h3{font-size:19px;margin:0 0 6px}
p{max-width:70ch;margin:0 0 12px}.lede{font-size:19px;color:var(--soft)}
.head{display:grid;grid-template-columns:minmax(0,1fr) 120px;gap:24px;align-items:start}
.head img{width:120px;height:120px}
.picker{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0 6px}
.picker button{font:inherit;font-size:16px;font-weight:700;min-height:44px;padding:0 18px;border:2px solid var(--ink);background:var(--bg);color:var(--ink);border-radius:2px;cursor:pointer}
.picker button[aria-pressed=true]{background:var(--redbg);border-color:var(--redbg);color:#fff}
.note{font-size:15px;color:var(--soft)}.note.need{color:var(--red);font-weight:700}
.map{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.25fr);gap:28px;margin-top:22px}
.folder{background:var(--panel);border:1px solid var(--line);border-top:10px solid var(--redbg);padding:18px 18px 20px;position:relative}
.folder::before{content:"";position:absolute;top:-24px;left:-1px;width:42%;height:16px;background:var(--redbg)}
.folder h3{display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap}
.files{list-style:none;margin:12px 0 0;padding:0;display:grid;gap:8px}
.files li{display:grid;grid-template-columns:36px minmax(0,1fr);gap:12px;align-items:start;background:var(--tab);border:1px solid var(--line);padding:10px 12px}
.n{width:32px;height:32px;border-radius:50%;background:var(--ink);color:var(--bg);display:grid;place-items:center;font-weight:700;font-size:15px}
.files .k{font-size:13px;color:var(--soft);display:block}
.files li.dim{opacity:.7}.files li.dim .n{background:var(--soft)}
.shared{border-top-color:var(--ink)}.shared::before{background:var(--ink)}
.roles{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;margin-top:18px}
.role{border-top:4px solid var(--red);padding-top:12px}
.role .t{font-size:14px;color:var(--soft);margin-bottom:6px}
.role ol{margin:0;padding-left:20px}.role li{margin-bottom:6px}
table{border-collapse:collapse;width:100%;margin-top:16px;font-size:16px}
th,td{text-align:left;vertical-align:top;padding:10px 12px;border-bottom:1px solid var(--line)}
th{font-size:14px;color:var(--soft);font-weight:700;border-bottom:2px solid var(--ink)}
td:first-child{font-weight:700;width:22%}td.time{white-space:nowrap}
.steps{list-style:none;margin:18px 0 0;padding:0;display:grid;gap:0}
.steps li{display:grid;grid-template-columns:170px minmax(0,1fr);gap:20px;padding:16px 0;border-bottom:1px solid var(--line)}
.steps .when{font-weight:700;color:var(--red)}.steps .when small{display:block;color:var(--soft);font-weight:400;font-size:14px}
.anat{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:28px;margin-top:16px}
.entry{border:2px solid var(--ink);background:var(--bg)}
.entry div{padding:10px 14px;border-bottom:1px solid var(--line);position:relative}
.entry div:last-child{border-bottom:0}
.entry b{display:block;font-size:13px;color:var(--red)}
.keys{margin:0;padding-left:20px}.keys li{margin-bottom:8px}
.glance{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;margin:18px 0}
.stat{background:#fff;border:1px solid var(--line);padding:16px;border-left:6px solid var(--redbg)}
.stat .v{font-size:clamp(26px,3vw,34px);font-weight:700;line-height:1.1;white-space:nowrap}
.stat .l{font-size:15px;color:var(--soft)}
dl{display:grid;grid-template-columns:220px minmax(0,1fr);gap:10px 24px;margin:16px 0 0}
dt{font-weight:700}dd{margin:0}
.scroll{display:flex;gap:18px;overflow-x:auto;padding:12px max(5vw,16px);border-bottom:1px solid var(--line);font-size:15px;white-space:nowrap}
.scroll a{color:var(--ink);font-weight:700;text-decoration:none}.scroll a:hover{color:var(--red)}
@media(min-width:900px){.scroll{position:sticky;top:0;background:var(--bg);z-index:5}}
footer{font-size:15px}.site{display:flex;flex-wrap:wrap;gap:6px 22px;padding:12px max(5vw,16px);border-bottom:1px solid var(--line);font-size:16px}.site a{color:var(--ink);font-weight:700;min-height:28px}.site a:hover{color:var(--red)}.site .lbl{color:var(--soft)}.strip a{color:#fff;font-size:15px;font-weight:700}
@media(max-width:900px){.roles,.glance{grid-template-columns:repeat(2,minmax(0,1fr))}.map,.anat{grid-template-columns:minmax(0,1fr)}}
@media(max-width:600px){.head{grid-template-columns:minmax(0,1fr)}.head img{width:56px;height:56px;order:-1}.strip span{font-size:13px;text-align:right}.roles,.glance{grid-template-columns:minmax(0,1fr)}
 .steps li{grid-template-columns:minmax(0,1fr);gap:4px}dl{grid-template-columns:minmax(0,1fr)}dd{margin-bottom:8px}
 table{font-size:15px}.stack thead{display:none}.stack tr{display:grid;padding-block:10px;border-bottom:1px solid var(--line)}.stack td{display:flow-root;border:0;padding:3px 0;padding-inline-start:7.5em;width:auto!important}.stack td::before{content:attr(data-l);float:inline-start;width:7em;margin-inline-start:-7.5em;color:var(--soft);font-weight:700;font-size:13px}}
@media(prefers-reduced-motion:no-preference){.files li{transition:background .3s}.files li.flash{background:#f3f3f3}}
</style></head><body>
<div class="strip"><img alt="NC State University" src="data:image/png;base64,__NC__"><a href="../index.html">Campus Writing and Speaking Program</a></div>
<nav class="site" aria-label="Site"><span class="lbl">On this site:</span><a href="../index.html">CWSP home</a><span class="lbl">Workbooks:</span><a href="english.html">English</a><a href="psychology.html">Psychology</a><a href="sts.html">Science, Technology and Society</a><a href="../ai-policy-lab.html">AI Policy Lab</a><a href="../ai_literacy_unified.html">AI Literacy Is Not One Thing</a></nav>
<header class="band"><div class="wrap">
 <div class="head"><div>
  <h1>AI Policy Lab: how to read your unit's folder</h1>
  <p class="lede">For each unit in the CHASS Curriculum Accelerator, the Campus Writing and Speaking Program prepared a set of files. Since most working groups are new to this work, department heads and members will find below where to begin, what each file holds, and which file to open at each stage.</p>
 </div><img alt="CWSP logo" src="data:image/png;base64,__CW__"></div>
 <p class="note" id="pickl">Choose your unit, and every link on this page opens the files for it.</p>
 <div class="picker" id="pick" role="group" aria-labelledby="pickl">
  <button type="button" data-u="english">English</button><button type="button" data-u="psychology">Psychology</button><button type="button" data-u="sts">Science, Technology and Society</button>
 </div>
 <div class="map">
  <div class="folder"><h3><span>Your unit folder</span><a data-k="folder" href="#">Open folder</a></h3>
   <p class="note" style="margin:0" id="uname"></p>
   <ol class="files">
    <li><span class="n">1</span><span><a data-k="sheet" href="#">CWSP Unit Baseline (Google Sheet)</a><span class="k">Start with its first tab, How to read this. Ten minutes.</span></span></li>
    <li><span class="n">2</span><span><a data-k="wb" href="#">Accelerator workbook (web page)</a><span class="k">The whole sequence in five parts, with saving and submitting.</span></span></li>
    <li><span class="n">3</span><span><a data-k="ws" href="#">CHASS Accelerator Unit Worksheet (Google Sheet)</a><span class="k">The recorder's copy of the group's rows, one per outcome.</span></span></li>
    <li><span class="n">4</span><span><a data-k="doc" href="#">Writing AI Policy: Unit Baseline (Google Doc)</a><span class="k">The peer record, the menu, and the Lab tables.</span></span></li>
    <li><span class="n">5</span><span><a data-k="corpus" href="#">Policy corpus folder</a><span class="k">Copies of the documents the baseline cites.</span></span></li>
   </ol></div>
  <div class="folder shared"><h3><span>Shared across units</span><a href="https://drive.google.com/drive/folders/1bv94_6JAG9ImekZW_jUYS0LFsnZMNcwi">Main program folder</a></h3>
   <ol class="files">
    <li><span class="n">6</span><span><a href="https://docs.google.com/spreadsheets/d/1Rf3TxL69lKtPRSxQZUX_egaa7y8ZIZ0tKPrSwH_ztow/edit">CWSP AI Policy Corpus index</a><span class="k">One row per document read for every unit, with its date and CWSP's reading.</span></span></li>
    <li><span class="n">7</span><span><a href="https://docs.google.com/document/d/1xJvrXbTqJ8LDPZ4lda_X4oxZW1XXroNl9zC3ZOy5Qpc/edit">FER Participant Workbook</a><span class="k">The model the unit baselines follow, built for Forestry and Environmental Resources.</span></span></li>
    <li><span class="n">8</span><span><a href="https://cwspwolf.com/ai_literacy_unified.html">AI Literacy Is Not One Thing</a><span class="k">The three questions (describe, analyze, decide) behind every part.</span></span></li>
    <li><span class="n">9</span><span><a href="https://cwspwolf.com/ai-policy-lab.html">AI Policy Lab</a><span class="k">The Lab format: the menu, the five principles, and the norming tests.</span></span></li>
    <li><span class="n">10</span><span><a href="https://kirstikcole.com/ai-governance-census/">AI Governance Census</a><span class="k">The campus-level record, with the department layer the baselines draw on.</span></span></li>
   </ol></div>
 </div>
</div></header>
<nav class="scroll" aria-label="Sections"><a href="#roles">Start by role</a><a href="#files">What each file holds</a><a href="#order">Order of work</a><a href="#entry">Reading a policy entry</a><a href="#glance">Your unit at a glance</a><a href="#terms">Terms</a></nav>
<section class="band" id="roles"><div class="wrap">
 <h2>Start with the job you hold in the group</h2>
 <p>Because the workbook saves in one browser at a time, each department head names a recorder, and the recorder keeps the group's draft between sessions.</p>
 <div class="roles">
  <div class="role"><h3>Department head</h3><div class="t">Before the first session (about 30 minutes)</div><ol><li>Read <a data-k="doc" href="#">What governs AI now</a> in the Unit Baseline document.</li><li>Read the Program summary tab of the <a data-k="sheet" href="#">baseline sheet</a>.</li><li>Name a recorder, and decide whether the group sees CWSP's readings before the session.</li></ol></div>
  <div class="role"><h3>Recorder</h3><div class="t">Before and after each session</div><ol><li>Open the <a data-k="wb" href="#">workbook</a> on one computer and choose Recorder under Who you are.</li><li>Save a draft and keep the emailed link to continue elsewhere.</li><li>After each session, paste the agreed rows into the <a data-k="ws" href="#">Unit Worksheet</a>.</li></ol></div>
  <div class="role"><h3>Working group member</h3><div class="t">Before the first session (about 20 minutes)</div><ol><li>Read the How to read this tab of the <a data-k="sheet" href="#">baseline sheet</a>.</li><li>Run one of your own assignment prompts through the university's AI tool (the workbook's Try one assignment).</li><li>Bring one document of your own: a syllabus, an assignment, a rubric, or program guidelines.</li></ol></div>
  <div class="role"><h3>Accelerator leads and CHASS</h3><div class="t">For the view across units</div><ol><li>Read the three unit baselines side by side for the peer record by discipline.</li><li>Use the <a href="https://docs.google.com/spreadsheets/d/1Rf3TxL69lKtPRSxQZUX_egaa7y8ZIZ0tKPrSwH_ztow/edit">corpus index</a>, sorted by its Run column, for any one document.</li><li>Submissions arrive at CWSP with a permission checkbox, which governs any use in reports.</li></ol></div>
 </div>
</div></section>
<section class="band" id="files"><div class="wrap">
 <h2>What each file holds, and what to read it for</h2>
 <p>Two files carry the name Unit Baseline: the sheet reads the unit's filed learning outcomes, and the document reads the peer policy record. Since the rows of the sheet's Coded statements tab are the rows of the Unit Worksheet, and Part 4 of the workbook draws on the document, the files repeat one another by design.</p>
 <table class="stack"><thead><tr><th>File</th><th>What it holds</th><th>Read it for</th><th>Time</th></tr></thead><tbody>
  <tr><td><a data-k="sheet" href="#">CWSP Unit Baseline</a> (sheet)</td><td>Three tabs: How to read this, Program summary (counts and a reading for each program), and Coded statements (each filed outcome with the codes CWSP matched).</td><td>What the unit's filed outcomes say now, in its own words, before anyone maps a course.</td><td class="time">10 min</td></tr>
  <tr><td><a data-k="wb" href="#">Accelerator workbook</a> (web)</td><td>Your project, a finished worked example, terms, then five parts: AI literacy, the baseline, mapping, the policy reading, and the Lab decisions. It saves, resumes from an emailed link, and submits.</td><td>The working sequence across every session.</td><td class="time">Each session</td></tr>
  <tr><td><a data-k="ws" href="#">Unit Worksheet</a> (sheet)</td><td>One row per outcome, from the outcome as filed through the decision and who writes it, with a Worked example tab.</td><td>The unit's lasting record of decisions, kept by the recorder.</td><td class="time">Filled in sessions</td></tr>
  <tr><td><a data-k="doc" href="#">Unit Baseline</a> (doc)</td><td>What governs AI in the discipline at 31 universities, NC State's own record, the three questions, the menu of decisions, the Round 1 and Round 2 tables, the five principles, the sort, the norming tests, and draft frames.</td><td>The policy session and the Lab.</td><td class="time">30 to 45 min</td></tr>
  <tr><td><a data-k="corpus" href="#">Policy corpus</a> (folder)</td><td>Downloaded copies of cited documents, for the day a web page changes.</td><td>Checking a quotation against its source.</td><td class="time">As needed</td></tr>
 </tbody></table>
</div></section>
<section class="band" id="order"><div class="wrap">
 <h2>The order of work, session by session</h2>
 <p>Months differ by unit and follow each proposal's schedule, so the workbook's How this works section gives your unit's own timing.</p>
 <ol class="steps">
  <li><div class="when">Before the first session<small>Everyone</small></div><div>Each person completes the steps listed for their role above, then reads Part 1 of the workbook, where the three questions appear in the discipline's terms.</div></div></li>
  <li><div class="when">Mapping sessions<small>Workbook Part 3, worksheet columns B to E</small></div><div>For each outcome, the group names where students show it, who grades it, what students produce there, and what an AI tool does with the work. The course inventory records where critical thinking about AI is introduced, reinforced, or assessed.</div></div></li>
  <li><div class="when">Policy reading<small>Workbook Part 4, Unit Baseline document</small></div><div>The group reads the plain-language finding, then the peer entries, and corrects any reading it judges wrong. NC State's own record sits in the same section, since the campus rule governs wherever the unit has none.</div></div></li>
  <li><div class="when">Lab sessions<small>Unit Baseline, Rounds 1 and 2 to the draft frames</small></div><div>Each member reads their own document through the three questions, then takes a position on each menu item with a reason tied to the task. The group sorts items into unit recommendations or instructors' calls, norms each position against the eight tests, and drafts in the frames.</div></div></li>
  <li><div class="when">Decisions<small>Workbook Part 5, worksheet columns F to I</small></div><div>For each outcome the group records use, limit, or refuse, the reason in the discipline's terms, the product the decision becomes, and who writes it by when.</div></div></li>
  <li><div class="when">Submit<small>Recorder</small></div><div>The recorder submits the workbook, checking the permission box if the unit agrees to CWSP using its work, and pastes the final rows into the Unit Worksheet. The recorder then receives a copy of the group's answers by email.</div></div></li>
 </ol>
</div></section>
<section class="band" id="entry"><div class="wrap">
 <h2>How to read a policy entry</h2>
 <p>Every peer entry, in the Unit Baseline document and in Part 4 of the workbook, has the same parts, and only the last part is CWSP's interpretation.</p>
 <div class="anat">
  <div class="entry" aria-label="Sample entry, from the Psychology baseline">
   <div><b>Program</b>Maryland, Department of Psychology (all graduate programs)</div>
   <div><b>What the document requires</b>Disclosure of AI-produced text, code, images, and analysis, and first drafts of theses and dissertations written without AI.</div>
   <div><b>Edition</b>Interim policy, April 29, 2026</div>
   <div><b>Where the language breaks down (workbook only)</b>CWSP's reading, offered for the working group to correct.</div>
  </div>
  <ul class="keys">
   <li>Quoted words in an entry are the source's own, and everything else is a summary checked against the source on the date given.</li>
   <li>The edition tells you which state of the tools a document answers, and a document without a date is marked undated.</li>
   <li>A handbook's silence describes the written record alone, since a unit's faculty often teach what no document states, and the same limit holds for the outcome codes in the baseline sheet.</li>
   <li>Peer status comes in two sets: land-grant institutions first, then NC State's official peers. Entries outside both are labeled.</li>
   <li>Where your group reads a document differently, record the correction in the workbook, and CWSP updates the corpus index.</li>
  </ul>
 </div>
</div></section>
<section class="band" id="glance"><div class="wrap">
 <h2 id="gh">Your unit at a glance</h2>
 <p id="gprog"></p>
 <div class="glance" id="gstats"></div>
 <p id="grec"></p>
 <p class="note" id="glead"></p>
</div></section>
<section class="band" id="terms"><div class="wrap">
 <h2>Terms used in the files</h2>
 <dl>
  <dt>Counted as communication</dt><dd>An outcome whose wording names writing, speaking, or visual communication under the CWSP Codebook 2026. Genres and cognitive verbs are recorded and not counted.</dd>
  <dt>Coded statement</dt><dd>A learning outcome as filed in the university assessment system, with the codes CWSP matched in it.</dd>
  <dt>The three questions</dt><dd>Describe what a tool does, analyze who controls it and whom it disadvantages, and decide what the task warrants.</dd>
  <dt>Use, limit, refuse</dt><dd>The three decisions a group records for an outcome, each with its reason in the discipline's terms.</dd>
  <dt>The menu</dt><dd>The items every course or program addresses (student use, disclosure, refusal, grading, detectors, data, and the items particular to the discipline), each with a range of positions drawn from the peer record.</dd>
  <dt>Principled refusal</dt><dd>A student who declines AI completes the same task without it, or an equivalent task, graded on the same criteria.</dd>
  <dt>Unit recommendation or instructor's call</dt><dd>An item belongs to the unit when students meet it across courses or milestones, when courses would contradict each other, or when it concerns grading, held data, or what the unit says in public.</dd>
  <dt>Five principles</dt><dd>A draft names tools by function, carries a date, names its condition for revision, separates the durable principle from the term's rule, and states its reasons.</dd>
 </dl>
</div></section>
<footer class="band"><div class="wrap">
 <p><a href="../index.html">CWSP home</a> · <a href="index.html">All workbooks</a> · <a href="../ai-policy-lab.html">AI Policy Lab</a> · <a href="https://drive.google.com/drive/folders/1bv94_6JAG9ImekZW_jUYS0LFsnZMNcwi">Main program folder</a></p>
 <p>Prepared by Kirsti Cole, Campus Writing and Speaking Program, NC State University, December 2026. Questions about any file go to kkcole2@ncsu.edu.</p>
</div></footer>
<script>
{const U=__U__;const btns=[...document.querySelectorAll('.picker button')];
function set(u,flash){const d=U[u];if(!d)return;
 document.querySelectorAll('[data-k]').forEach(a=>{a.href=d[a.dataset.k]});
 btns.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.u===u)));
 document.getElementById('uname').textContent=d.name+', CHASS Accelerator 2026-27';
 document.getElementById('gh').textContent=d.name+' at a glance';
 document.getElementById('gprog').textContent='Programs in this baseline: '+d.programs+'.';
 const g=document.getElementById('gstats');g.textContent='';
 d.stats.forEach(s=>{const e=document.createElement('div');e.className='stat';const v=document.createElement('div');v.className='v';v.textContent=s[0];const l=document.createElement('div');l.className='l';l.textContent=s[1];e.append(v,l);g.append(e)});
 document.getElementById('grec').textContent=d.record;
 document.getElementById('glead').textContent='Proposal leads: '+d.lead+'.';
 if(flash)document.querySelectorAll('.files li').forEach(li=>{li.classList.add('flash');setTimeout(()=>li.classList.remove('flash'),400)});
 document.getElementById('pickl').classList.remove('need');
 if(flash){try{localStorage.setItem('aplg-unit2',u)}catch(e){}try{history.replaceState(null,'','#'+u)}catch(e){}}}
btns.forEach(b=>b.addEventListener('click',()=>set(b.dataset.u,true)));
let u='';try{u=localStorage.getItem('aplg-unit2')||''}catch(e){}
const h=location.hash.slice(1);if(U[h])u=h;
if(U[u])set(u,false);else{
 document.querySelectorAll('[data-k]').forEach(a=>{a.href='#pick';a.addEventListener('click',ev=>{if(a.getAttribute('href')==='#pick'){ev.preventDefault();document.getElementById('pick').scrollIntoView({block:'center'});btns[0].focus();document.getElementById('pickl').classList.add('need')}})});
 document.getElementById('uname').textContent='No unit chosen yet. Choose yours above, and these links open its files.';
 document.getElementById('gprog').textContent='Choose your unit at the top of the page to see its programs, counts, and peer record here.';}}
</script></body></html>'''
html=html.replace('__NC__',NC).replace('__CW__',CW).replace('__U__',U)
open('/home/claude/cwsp-wolf/accelerator/guide.html','w').write(html)
print(len(html))

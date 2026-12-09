import json
CW=open('/home/claude/cwsp-wolf/accelerator/src/assets/cwsp.b64').read(); NC=open('/home/claude/cwsp-wolf/accelerator/src/assets/ncs.b64').read()
D='https://docs.google.com/document/d/'; S='https://docs.google.com/spreadsheets/d/'; F='https://drive.google.com/drive/folders/'
units={
 'sts':{'name':'Science, Technology and Society','short':'STS','wb':'https://cwspwolf.com/accelerator/sts.html','wbl':'sts.html','folder':F+'1xVyAVOmBtP-X85tMaZK3cTqB8CZHRf1l',
  'doc':D+'1MlbPZWD53KrPYBL9RMHtToJtBF3e5MU1OgZd-LwpH3w/edit','sheet':S+'1ZCB3YD8tuJKnrfoTeF4kujB2dHmppA7VxcvY3EBDdTA/edit','ws':S+'1TsyC8udpZjqhvwnrlHxfLeUrYjj8btqtZF3op8eXGns/edit','corpus':'https://docs.google.com/spreadsheets/d/1Rf3TxL69lKtPRSxQZUX_egaa7y8ZIZ0tKPrSwH_ztow/edit?gid=831558593&fvid=7003#gid=831558593',
  'programs':'STS BA and BS, which file one set of outcomes','lead':'Madhusudan Katti and Patsy Sibley, with a graduate assistant',
  'stats':[['2','outcome statements on file'],['0','counted as communication (both name a cognitive verb only)'],['2 of 31','universities with unit-level AI language, both in host units'],['9','menu items, including AI as object of study']],
  'record':"Texas A&M History and Arizona's College of Information Science carry AI language. Handbooks at eight more institutions were read and are silent, and 21 publish nothing at the unit level. NC State STS has no unit document, so the campus rule governs."},
 'english':{'name':'English','short':'English','wb':'https://cwspwolf.com/accelerator/english.html','wbl':'english.html','folder':F+'1ghtYvXH1we9591CQRq4K3UCYE506uu_i',
  'doc':D+'1IW0XWKNLFFRV6cyOXQXTvlyiEie5F_FX-TloJWdPFqI/edit','sheet':S+'1z9q_tteKa24pVQYin_WSLekbonhiZop3Gd-kDsnixd8/edit','ws':S+'1-npUJrL4BN72ovVEIyr3IfLIn-PoPh6kcdspkzQjSVs/edit','corpus':'https://docs.google.com/spreadsheets/d/1Rf3TxL69lKtPRSxQZUX_egaa7y8ZIZ0tKPrSwH_ztow/edit?gid=831558593&fvid=7001#gid=831558593',
  'programs':'English BA, English MA, Creative Writing MFA, and Technical Communication MS, with the CRDM PhD and the Digital Humanities certificate, and the AI Learning Pathway as a planned certificate','lead':'Huiling Ding and Jason Swarts (AI Learning Pathway), Christin Phelps and Elizabeth Wagner (Professional Writing)',
  'stats':[['72','outcome statements on file across six programs'],['30 of 46','learning outcomes counted as communication'],['17 of 31','universities with unit-level AI documents in English'],['10','menu items, including writing support outside class']],
  'record':"Most English units leave the rule to each instructor, and first-year writing programs, writing centers, and graduate handbooks hold the rules there are. NC State English has no published policy, but the faculty has decided against AI in grading or responding to student work and against detectors."},
 'communication':{'name':'Communication','short':'Communication','wb':'https://cwspwolf.com/accelerator/communication.html','wbl':'communication.html','folder':F+'1m6re9J9HET0if5f2P1rB6WoltOgr4FdI',
  'doc':D+'199J_eHy0OLlkcsy2VLoYxNLx4t-5z--JnBqBBqb9yQQ/edit','sheet':S+'1XFDxL1QG5s65l_WnTngKSCePkFtr3PohJ1smltAvOCo/edit','ws':'','corpus':'https://docs.google.com/spreadsheets/d/1Rf3TxL69lKtPRSxQZUX_egaa7y8ZIZ0tKPrSwH_ztow/edit',
  'programs':'Communication BA, MS, and Professional Communication certificate, the CRDM PhD, and the COM 110 and COM 112 course rows','lead':'AI + Communication instructors',
  'stats':[],'record':''},
 'world-languages':{'name':'World Languages and Cultures','short':'World Languages and Cultures','wb':'https://cwspwolf.com/accelerator/world-languages.html','wbl':'world-languages.html','folder':F+'1nQY8QADCSJfoja6wSyPlaYCzsbxUY7Mp',
  'doc':D+'1has3q8lpxrc0h9tEMo6mESTO6TPKXDIdNiZF8IEyS4I/edit','sheet':S+'1FMsfUDQvp9o0cFbXcEyVda14beE8AvPXZVbbXlGXzYE/edit','ws':'','corpus':'https://docs.google.com/spreadsheets/d/1Rf3TxL69lKtPRSxQZUX_egaa7y8ZIZ0tKPrSwH_ztow/edit',
  'programs':'World Languages and Cultures BA and MA, three certificates, and the WLEN 101 and WLEN 201 course rows','lead':'AI + Communication instructors',
  'stats':[],'record':''},
 'psychology':{'name':'Psychology','short':'Psychology','wb':'https://cwspwolf.com/accelerator/psychology.html','wbl':'psychology.html','folder':F+'1lxLjr037CkyfsTRjVLGYeAziwgP-335N',
  'doc':D+'13QWrz_gzjI4PsUus-K3WxP75K-E1N2hOaXRNMAr-XIE/edit','sheet':S+'1soOTYe-L4vtKV3_DM4XithCTh3n4WsBC-JAB8Pabo5c/edit','ws':S+'1Pg-LFe7_ydfoRrQjJ8NpR-7y2BIrcjXGHLkOMIY5Om8/edit','corpus':'https://docs.google.com/spreadsheets/d/1Rf3TxL69lKtPRSxQZUX_egaa7y8ZIZ0tKPrSwH_ztow/edit?gid=831558593&fvid=7002#gid=831558593',
  'programs':'Psychology BA, MS, and PhD, where the MS and PhD file the same six outcomes','lead':'Daniel Gruehn, with the undergraduate committee',
  'stats':[['5 + 6','outcome statements on file (BA, then MS and PhD)'],['1 + 1','counted as communication'],['15 of 31','universities with unit-level AI documents in psychology'],['11','menu items, including exams, theses, and clinical training']],
  'record':"Nearly every rule governs a graduate milestone: comprehensive and qualifying exams, theses and dissertations, or clinical training. No department located sets a rule for undergraduate coursework. NC State Psychology has no unit document, so the campus rule governs every milestone."}}
U=json.dumps(units)
html=r'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>CHASS Accelerator Reader's Guide | NC State CWSP</title><meta name="robots" content="noindex, nofollow">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Roboto:ital,wght@0,400;0,500;0,700;1,400&display=swap">
<style>
/* VOICE: a program office's field guide, plain and exact, for faculty new to this work
   IDEA: the folder itself, drawn as tabbed files in the order a working group opens them
   PICTURE: a folder map with numbered files, rewired by the unit picker
   COLOUR and TYPE: NC State Wolfpack Red #CC0000, black, white, light gray panels; Roboto with Arial fallback
   LAYOUT: red brand strip, title and unit picker, folder map, then role, files, order, entry anatomy, glance, terms */
:root{color-scheme:only light;--bg:#fff;--ink:#000;--soft:#4a4a4a;--panel:#fff;--line:#bdbdbd;--red:#CC0000;--redbg:#CC0000;--tab:#fff}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.55 Roboto,Arial,"Helvetica Neue",Helvetica,sans-serif;overflow-x:clip}
a{color:#990000;text-underline-offset:2px}a:focus-visible,button:focus-visible{outline:3px solid var(--red);outline-offset:2px}
.strip{background:var(--redbg);display:flex;align-items:center;justify-content:space-between;gap:16px;padding:10px max(5vw,16px)}
.strip img{height:46px;display:block}.strip span{color:#fff;font-size:15px;font-weight:700}
.wrap{max-width:1240px;margin:0 auto}
.band{padding:clamp(28px,4vw,56px) max(5vw,16px)}
.band+.band{border-top:1px solid var(--line)}
h1{font-size:clamp(32px,4.6vw,48px);line-height:1.05;margin:0 0 14px;text-wrap:balance}
h2{font-size:clamp(24px,3vw,32px);line-height:1.1;margin:0 0 10px;text-wrap:balance}
h3{font-size:19px;margin:0 0 6px}
p{max-width:70ch;margin:0 0 12px}.lede{font-size:19px;color:var(--soft)}
.head{display:grid;grid-template-columns:88px minmax(0,1fr);gap:22px;align-items:start}
.head img{width:88px;height:88px;margin-top:4px}
.picker{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0 6px}
.picker button{font:inherit;font-size:16px;font-weight:700;min-height:44px;padding:0 18px;border:2px solid var(--ink);background:var(--bg);color:var(--ink);border-radius:2px;cursor:pointer}
.picker button[aria-pressed=true]{background:var(--redbg);border-color:var(--redbg);color:#fff}
.note{font-size:15px;color:var(--soft)}.note.need{color:var(--red);font-weight:700}
.map{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.25fr);gap:28px;margin-top:22px}
.folder{background:var(--panel);border:1px solid var(--line);border-top:10px solid var(--redbg);padding:18px 18px 20px;position:relative}
.folder::before{content:"";position:absolute;top:-24px;left:-1px;width:42%;height:16px;background:var(--redbg)}
.folder h2{font-size:19px;line-height:1.3;margin:0 0 6px;display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap}
.files{list-style:none;margin:12px 0 0;padding:0;display:grid;gap:8px}
.files li{display:grid;grid-template-columns:36px minmax(0,1fr);gap:12px;align-items:start;background:var(--tab);border:1px solid var(--line);padding:10px 12px}
.n{width:32px;height:32px;border-radius:50%;background:var(--ink);color:var(--bg);display:grid;place-items:center;font-weight:700;font-size:15px}
.files .k{font-size:15px;color:var(--soft);display:block}
.files li.dim{opacity:.7}.files li.dim .n{background:var(--soft)}
.shared{border-top-color:var(--ink)}.shared::before{background:var(--ink)}
.roles{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:18px}
.role{border-top:4px solid var(--red);padding-top:12px}
.role .t{font-size:15px;color:var(--soft);margin-bottom:6px}
.role ol{margin:0;padding-left:20px}.role li{margin-bottom:6px}
table{border-collapse:collapse;width:100%;margin-top:16px;font-size:16px}
th,td{text-align:left;vertical-align:top;padding:10px 12px;border-bottom:1px solid var(--line)}
th{font-size:15px;color:var(--soft);font-weight:700;border-bottom:2px solid var(--ink)}
td:first-child{font-weight:700;width:22%}td.time{white-space:nowrap}
.steps{list-style:none;margin:18px 0 0;padding:0;display:grid;gap:0}
.steps li{display:grid;grid-template-columns:170px minmax(0,1fr);gap:20px;padding:16px 0;border-bottom:1px solid var(--line)}
.steps .when{font-weight:700;color:var(--red)}.steps .when small{display:block;color:var(--soft);font-weight:400;font-size:15px}
.anat{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:28px;margin-top:16px}
.entry{border:2px solid var(--ink);margin-top:0;align-self:start}.entry caption{text-align:left;font-size:15px;color:var(--soft);padding-bottom:6px}.entry th{width:38%;font-size:15px;color:var(--ink);border-bottom:1px solid var(--line);border-right:1px solid var(--line)}.entry td:first-child{font-weight:400;width:auto}.entry tr:last-child th,.entry tr:last-child td{border-bottom:0}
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
.dd{position:relative}.dd summary{cursor:pointer;font-weight:700;list-style:none;min-height:28px;text-decoration:underline;text-underline-offset:2px}.dd summary::-webkit-details-marker{display:none}.dd summary::after{content:' \25BE'}.dd summary:hover{color:var(--red)}.ddp{position:absolute;top:calc(100% + 6px);left:0;z-index:10;background:#fff;border:1px solid var(--ink);display:grid;min-width:260px;box-shadow:0 4px 12px rgba(0,0,0,.15)}.ddp a{padding:11px 14px;border-bottom:1px solid var(--line);text-decoration:none}.ddp a:last-child{border-bottom:0}.ddp a:hover{background:#f3f3f3}footer{font-size:15px}.site{display:flex;flex-wrap:wrap;gap:6px 22px;padding:12px max(5vw,16px);border-bottom:1px solid var(--line);font-size:16px}.site a{color:var(--ink);font-weight:700;min-height:28px}.site a:hover{color:var(--red)}.site .lbl{color:var(--soft)}.strip a{color:#fff;font-size:15px;font-weight:700}
@media(max-width:900px){.roles,.glance{grid-template-columns:repeat(2,minmax(0,1fr))}.map,.anat{grid-template-columns:minmax(0,1fr)}}
@media(max-width:600px){.head{grid-template-columns:minmax(0,1fr)}.head img{width:56px;height:56px;order:-1}.strip span{font-size:15px;text-align:right}.roles,.glance{grid-template-columns:minmax(0,1fr)}
 .steps li{grid-template-columns:minmax(0,1fr);gap:4px}dl{grid-template-columns:minmax(0,1fr)}dd{margin-bottom:8px}
 table{font-size:15px}.stack thead{display:none}.stack tr{display:grid;padding-block:10px;border-bottom:1px solid var(--line)}.stack td{display:flow-root;border:0;padding:3px 0;padding-inline-start:7.5em;width:auto!important}.stack td::before{content:attr(data-l);float:inline-start;width:7em;margin-inline-start:-7.5em;color:var(--soft);font-weight:700;font-size:15px}}
@media(prefers-reduced-motion:no-preference){.files li{transition:background .3s}.files li.flash{background:#f3f3f3}}
.foot{background:var(--redbg);color:#fff;border-top:0!important}.foot a{color:#fff}.foot a:focus-visible{outline-color:#fff}.foot p{max-width:none}
</style></head><body>
<header class="strip"><img alt="NC State University" src="data:image/png;base64,__NC__"><a href="https://cwspwolf.com/index.html">Campus Writing and Speaking Program</a></header>
<nav class="site" aria-label="Site"><span class="lbl">On this site:</span><a href="https://cwspwolf.com/index.html">CWSP home</a><details class="dd"><summary>Workbooks</summary><div class="ddp"><a href="https://cwspwolf.com/accelerator/english.html">English</a><a href="https://cwspwolf.com/accelerator/psychology.html">Psychology</a><a href="https://cwspwolf.com/accelerator/sts.html">Science, Technology and Society</a><a href="https://cwspwolf.com/accelerator/communication.html">Communication</a><a href="https://cwspwolf.com/accelerator/world-languages.html">World Languages and Cultures</a></div></details><a href="https://cwspwolf.com/ai-policy-lab.html">AI Policy Lab</a><a href="https://cwspwolf.com/ai_literacy_unified.html">AI Literacy Is Not One Thing</a></nav>
<main id="main">
<div class="band"><div class="wrap">
 <div class="head"><img alt="CWSP logo" src="data:image/png;base64,__CW__"><div>
  <h1>CHASS Accelerator: reader's guide</h1>
  <p class="lede">For each unit in the CHASS Curriculum Accelerator, the Campus Writing and Speaking Program prepared a set of files. Since most working groups are new to this work, department heads and members will find below where to begin, what each file holds, and which file to open at each stage.</p>
 </div></div>
 <p class="note" id="pickl">Choose your unit, and every link on this page opens the files for it.</p>
 <div class="picker" id="pick" role="group" aria-labelledby="pickl">
  <button type="button" data-u="english">English</button><button type="button" data-u="psychology">Psychology</button><button type="button" data-u="sts">Science, Technology and Society</button><button type="button" data-u="communication">Communication</button><button type="button" data-u="world-languages">World Languages and Cultures</button>
 </div>
 <div class="map">
  <div class="folder"><h2><span>Your unit folder</span><a data-k="folder" href="#">Open folder</a></h2>
   <p class="note" style="margin:0" id="uname"></p>
   <ol class="files">
    <li><span class="n">1</span><span><a data-k="sheet" href="#">CWSP Unit Baseline (Google Sheet)</a><span class="k">Start with its Program summary tab, which gives CWSP's reading of each program's outcomes.</span></span></li>
    <li><span class="n">2</span><span><a data-k="wb" href="#">Accelerator workbook (web page)</a><span class="k">The whole sequence in five parts, with saving and submitting.</span></span></li>
    <li><span class="n">3</span><span><a data-k="doc" href="#">Peer Policy Record (Google Doc)</a><span class="k">What peer departments and the field's societies have written, with the menu of decisions.</span></span></li>
    <li><span class="n">4</span><span><a data-k="corpus" href="#">CWSP AI Policy Corpus index (Google Sheet)</a><span class="k">Every document read for your unit, with a link to each, its date, and what it governs. Opens filtered to your unit.</span></span></li>
   </ol></div>
  <div class="folder shared"><h2><span>Shared across units</span></h2>
   <ol class="files">
    <li><span class="n">5</span><span><a href="https://cwspwolf.com/ai_literacy_unified.html">AI Literacy Is Not One Thing</a><span class="k">The three questions (describe, analyze, decide) behind every part.</span></span></li>
    <li><span class="n">6</span><span><a href="https://cwspwolf.com/ai-policy-lab.html">AI Policy Lab</a><span class="k">The Lab format: the menu, the five principles, and the norming tests.</span></span></li>
   </ol>
</div>
 </div>
</div></div>
<section class="band" id="roles"><div class="wrap">
 <h2>Start with the job you hold in the group</h2>
 <p>Because the workbook saves in one browser at a time, each department head names a recorder to keep the group's draft. The AI + Communication instructors each build or revise one course artifact (an activity, an assignment, a unit, a syllabus statement), so for them the Communication and World Languages and Cultures folders and workbooks are references, alongside the <a href="https://cwspwolf.com/CWSP_AI_Literacies_Workbook.html">AI Literacies Workbook</a> and the <a href="https://cwspwolf.com/ai-policy-workbook.html">AI Policy Lab Workbook</a>, with nothing to submit.</p>
 <div class="roles">
  <div class="role"><h3>Department head</h3><div class="t">At the kickoff, December 8</div><ol><li>Read Part 3 of the <a data-k="wb" href="#">workbook</a>, which summarizes the Peer Policy Record.</li><li>Read the Program summary tab of the <a data-k="sheet" href="#">CWSP Unit Baseline</a>.</li><li>Name a recorder for the group, and send the name to <a href="mailto:kkcole2@ncsu.edu">kkcole2@ncsu.edu</a>.</li></ol></div>
  <div class="role"><h3>Recorder</h3><div class="t">Before and after each session</div><ol><li>Open the <a data-k="wb" href="#">workbook</a> on one computer and choose Recorder under Who you are.</li><li>Save a draft and keep the emailed link to continue elsewhere.</li><li>When the group finishes, select Submit at the end of the workbook. CWSP receives the workbook, and a copy comes back to you by email.</li></ol></div>
  <div class="role"><h3>Working group member</h3><div class="t">At the kickoff, December 8</div><ol><li>Begin Parts 1 and 2 of the <a data-k="wb" href="#">workbook</a>. Part 2 gives the Program summary from the <a data-k="sheet" href="#">CWSP Unit Baseline</a>.</li><li>Run one of your own assignment prompts through the university's AI tool, following Try one assignment in the workbook, and keep your notes. To edit with others, select Copy my work to a Google Doc in the workbook and share the document with your group.</li><li>Bring one document of your own to the Lab sessions: the assignment sheet for the assignment you tried, the AI statement in a syllabus you teach, the grading rubric for a major assignment, or a program document such as thesis or capstone guidelines or a page of the graduate handbook.</li></ol></div>
 </div>
</div></section>
<section class="band" id="order"><div class="wrap">
 <h2>The order of work</h2>
 <p>Months differ by unit, so the workbook's How this works section gives your unit's own timing.</p>
 <ol class="steps">
  <li><div class="when">1. At the kickoff, December 8</div><div>Each person completes the steps for their role above.</div></li>
  <li><div class="when">2. Read the policies<small>Workbook Part 3, Peer Policy Record</small></div><div>The group reads what peer departments and the field's societies have written, and corrects any reading it judges wrong.</div></li>
  <li><div class="when">3. Map<small>Workbook Part 4</small></div><div>For each outcome, the group names where students show it, who grades it, what students produce there, and what an AI tool does with the work.</div></li>
  <li><div class="when">4. Decide<small>Workbook Part 5</small></div><div>For each outcome the group records use, limit, or refuse, with its reason, and drafts the unit's recommendations.</div></li>
  <li><div class="when">5. Submit<small>Recorder</small></div><div>The recorder submits the workbook, which is the record CWSP keeps, and receives a copy by email for the department. The unit then carries its revised outcomes into its assessment plan.</div></li>
 </ol>
</div></section>
<section class="band" id="entry"><div class="wrap">
 <h2>How to read a policy entry</h2>
 <p>Every peer entry, in the Peer Policy Record and in Part 3 of the workbook, has the same parts, and only the last part is CWSP's interpretation.</p>
 <div class="anat">
  <table class="entry"><caption>Sample entry, from the Psychology Peer Policy Record</caption><tbody>
   <tr><th scope="row">Program</th><td>Maryland, Department of Psychology (all graduate programs)</td></tr>
   <tr><th scope="row">What the document requires</th><td>Disclosure of AI-produced text, code, images, and analysis, and first drafts of theses and dissertations written without AI.</td></tr>
   <tr><th scope="row">Edition</th><td>Interim policy, April 29, 2026</td></tr>
   <tr><th scope="row">Where the language breaks down (workbook only)</th><td>CWSP's reading, offered for the working group to correct.</td></tr>
  </tbody></table>
  <ul class="keys">
   <li>Quoted words in an entry are the source's own, and everything else is a summary checked against the source on the date given.</li>
   <li>A handbook's silence describes the written record alone, since a unit's faculty often teach what no document states.</li>
   <li>Where your group reads a document differently, record the correction in the workbook, and CWSP updates the corpus index.</li>
  </ul>
 </div>
</div></section>
<section class="band" id="terms"><div class="wrap">
 <h2>Four terms to know</h2>
 <p>The workbook defines the rest where each first appears.</p>
 <dl>
  <dt>Counted as communication</dt><dd>An outcome whose wording names writing, speaking, or visual communication.</dd>
  <dt>Use, limit, refuse</dt><dd>The three decisions a group records for an outcome, each with its reason in the discipline's terms.</dd>
  <dt>The menu</dt><dd>The items every course or program addresses (student use, disclosure, refusal, grading, detectors, data), each with a range of positions drawn from the peer record.</dd>
  <dt>Recorder</dt><dd>The member who keeps the group's draft in the workbook and submits it.</dd>
 </dl>
</div></section>
</main>
<footer class="band foot"><div class="wrap">
 <p><a href="https://cwspwolf.com/index.html">CWSP home</a> · <a href="https://cwspwolf.com/accelerator/index.html">All workbooks</a> · <a href="https://cwspwolf.com/ai-policy-lab.html">AI Policy Lab</a> · <a href="https://drive.google.com/drive/folders/1LeQjvznIOZwUU4KZYUEsCqQXNttML2qY">Accelerator program folder</a></p>
 <p>Prepared by Kirsti Cole, Campus Writing and Speaking Program, NC State University, December 2026. </p>
 <p><strong>Contact.</strong> Kirsti Cole answers questions about any file or step: <a href="mailto:kkcole2@ncsu.edu">kkcole2@ncsu.edu</a>.</p>
</div></footer>
<script>
{document.addEventListener('click',e=>{document.querySelectorAll('details.dd[open]').forEach(d=>{if(!d.contains(e.target))d.open=false})});document.addEventListener('keydown',e=>{if(e.key==='Escape')document.querySelectorAll('details.dd[open]').forEach(d=>{d.open=false})});
const U=__U__;const btns=[...document.querySelectorAll('.picker button')];
function set(u,flash){const d=U[u];if(!d)return;
 document.querySelectorAll('[data-k]').forEach(a=>{a.href=d[a.dataset.k]});
 btns.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.u===u)));
 document.getElementById('uname').textContent=d.name+', CHASS Accelerator 2026-27';
 if(flash)document.querySelectorAll('.files li').forEach(li=>{li.classList.add('flash');setTimeout(()=>li.classList.remove('flash'),400)});
 document.getElementById('pickl').classList.remove('need');
 if(flash){try{localStorage.setItem('aplg-unit2',u)}catch(e){}try{history.replaceState(null,'','#'+u)}catch(e){}}}
btns.forEach(b=>b.addEventListener('click',()=>set(b.dataset.u,true)));
let u='';try{u=localStorage.getItem('aplg-unit2')||''}catch(e){}
const h=location.hash.slice(1);if(U[h])u=h;
if(U[u])set(u,false);else{
 document.querySelectorAll('[data-k]').forEach(a=>{a.href='#pick';a.addEventListener('click',ev=>{if(a.getAttribute('href')==='#pick'){ev.preventDefault();document.getElementById('pick').scrollIntoView({block:'center'});btns[0].focus();document.getElementById('pickl').classList.add('need')}})});
 document.getElementById('uname').textContent='No unit chosen yet. Choose yours above, and these links open its files.';}}
</script><script>if(window.top!==window.self){document.addEventListener('click',function(ev){var a=ev.target.closest('a[href]');if(!a)return;var h=a.getAttribute('href');if(!h||h.charAt(0)==='#')return;a.target='_blank';a.rel='noopener';});}</script>
</body></html>'''
html=html.replace('__NC__',NC).replace('__CW__',CW).replace('__U__',U)
open('/home/claude/cwsp-wolf/accelerator/guide.html','w').write(html)
print(len(html))

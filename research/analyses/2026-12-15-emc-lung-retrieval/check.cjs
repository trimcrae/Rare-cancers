"use strict";
// Pure functions use only the committed extracts. Run from any path with Node 18+.
function check(test, reason) {
  if (!test) throw new Error(reason);
}
function index(rows, key) {
  const result = new Map(rows.map(r => [r[key],r]));
  check(result.size === rows.length && !result.has(undefined), "Duplicate or missing " + key);
  return result;
}
function csv(rows) {
  const field = v => /[",\r\n]/.test(v) ? '"' + v.replace(/"/g,'""') + '"' : v;
  return rows.map(row => row.map(v => field(String(v))).join(",")).join("\n") + "\n";
}
function parseCSV(s) {
  // Quoted titles may contain commas, doubled quotes or newlines.
  let row = [], rows = [], field = "", quoted = false;
  for (let i=0; i<s.length; i++) {
    const ch=s[i];
    if (ch==='"') {
      if (quoted && s[i+1]==='"') {field+='"'; i++;}
      else quoted=!quoted;
    } else if (!quoted && (ch===',' || ch==='\n')) {
      row.push(field); field="";
      if (ch==='\n') {rows.push(row); row=[];}
    } else if (ch!=='\r') field+=ch;
  }
  if (row.length || field.length) rows.push([...row,field]);
  const names=rows.shift();
  if(quoted || rows.some(r=>r.length!==names.length)) throw Error("Malformed table");
  return rows.map(r=>Object.fromEntries(names.map((key,j)=>[key,r[j]])));
}

// The graph maps each displayed row to the row named by its printed number.
// A selected edge whose two ends are selected is one recovered paper.
// Because both ID columns are unique, the graph contains only cycles and paths.
function distribution(all, target, stratify) {
  const group = r => !stratify ? 0 : +r.surgery ? (+r.SBRT ? 2 : 0) : 1;
  const quota = [0,1,2].map(g => target.filter(r => group(r)===g).length);
  const byRef = index(all,"matched_ref"), incoming = index(all,"printed_ref");
  const seen = new Set(), parts = [];
  const starts = all.filter(r=>!incoming.has(r.matched_ref));
  for (const start of [...starts,...all]) {
    if (seen.has(start)) continue;
    const seq = [];
    let v = start;
    while (v && !seen.has(v)) {
      seen.add(v);
      seq.push(group(v));
      v = byRef.get(v.printed_ref);
    }
    check(!v || v===start,"Inconsistent path");
    parts.push({seq,cycle:!!v});
  }

  // Counts use exact integers. State = three quotas used, score, first and previous bits.
  let counts = new Map([["0,0,0,0,0,0",1n]]);
  for (const {seq,cycle} of parts) {
    for (const [i,g] of seq.entries()) {
      const next = new Map(), last = i===seq.length-1;
      for (const [key,n] of counts) {
        const a = key.split(",").map(Number);
        for (const take of [0,1]) {
          if (take+a[g]>quota[g]) continue;
          const b = a.slice();
          b[g] += take;
          if (!i) b[4]=take;
          b[3] += b[5]*take + (last && cycle ? b[4]*take : 0);
          b[5]=take;
          if (last) b[4]=b[5]=0;
          const newKey=b.join(",");
          next.set(newKey,(next.get(newKey)||0n)+n);
        }
      }
      counts=next;
    }
  }
  function choose(n,k) {
    let a=1n;
    for (let i=1;i<=k;i++) a=a*BigInt(n-i+1)/BigInt(i);
    return a;
  }
  const hist=Array.from({length:target.length+1},(_,s)=>counts.get([...quota,s,0,0].join(","))||0n);
  const total=hist.reduce((a,b)=>a+b,0n);
  const ways=quota.reduce((a,k,g)=>a*choose(all.filter(r=>group(r)===g).length,k),1n);
  check(total===ways && total>0n,"Control denominator");
  const sum=hist.reduce((a,b,i)=>a+BigInt(i)*b,0n);
  return {hist,total,mean:Number(sum)/Number(total)};
}

// Exhaustively check small selections containing a cycle, a path and a self-match.
function challenge(table) {
  const mini=table.filter(r=>[1,2,3,4,5,6,34,39,44,51,38,43,49].includes(+r.row));
  const target=mini.filter(r=>[1,2,5,6,34,39].includes(+r.row));
  const mix=list=>list.map(r=>Number(+r.SBRT>0)+2*Number(+r.surgery>0)).sort().join();
  for (const fixed of [true,false]) {
    const expected=distribution(mini,target,fixed).hist, actual=expected.map(()=>0n);
    for (let mask=0;mask<2**mini.length;mask++) {
      const choice=mini.filter((_,i)=>mask & (1<<i));
      if (choice.length!==target.length || (fixed && mix(choice)!==mix(target))) continue;
      const n=choice.filter(r=>choice.some(x=>x.matched_ref===r.printed_ref)).length;
      actual[n]++;
    }
    check(expected.join()===actual.join(),"Enumeration mismatch");
  }
}

function analyze(read) {
  const bone="2026-12-15-emc-bone/", rad=bone+"rad/";
  const lung="2026-12-13-emc-lung-outcomes/search/";
  const clinical="2026-12-13-emc-clinical-search/";
  const trials="2026-12-13-emc-trials/survey/";
  const rows = p => parseCSV(read(p)), json = p => JSON.parse(read(p));
  const table=rows(rad+"crosswalk.csv"), papers=rows(rad+"references.csv");
  const pmids=index(papers,"PMID"), byNum=index(papers,"published_ref");
  const byMatched=index(table,"matched_ref"), byPrinted=index(table,"printed_ref");
  const lookup=index(rows(rad+"lookup.csv"),"supplement_row");
  const norm = x => x.toLowerCase().replace(/^da silva /,"").trim();
  const arms = r => +r.surgery ? (+r.SBRT ? "both" : "surgery") : "SBRT";
  check(table.length===53 && papers.length===58 && lookup.size===53,"Review scope");
  let unique=0, strict=0, direct=0, strictSubset=0, uniqueSubset=0;
  for (const r of table) {
    const options = papers.filter(p=>norm(r.supp_name)===norm(p.published_name));
    const exact = options.filter(p=>p.year===r.year);
    const choice = options.length===1 ? options : exact;
    const [match]=choice, literal=byNum.get(r.printed_ref);
    const record=lookup.get(r.row);
    check(choice.length===1 && match.published_ref===r.matched_ref &&
          +match.xml_id.slice(1)===5*Number(r.printed_ref) &&
          record.pubmed==="https://pubmed.ncbi.nlm.nih.gov/"+match.PMID+"/" &&
          record.printed_number===r.printed_ref &&
          record.published_first_author_at_printed_number===literal.published_name,
          "Identity disagreement for row "+r.row);
    if (options.length===1) {unique++; if (+r.chondrosarcoma_mentions) uniqueSubset++;}
    if (exact.length===1) {strict++; if (+r.chondrosarcoma_mentions) strictSubset++;}
    if (match===literal) direct++;
  }
  check(unique===44 && strict===52 && uniqueSubset===14 && strictSubset===17 &&
        direct===4, "Surname or year recovery");
  const broad=table.filter(r=>+r.chondrosarcoma_mentions>0);
  const selected=broad.filter(r=>+r.myxoid_mentioned);
  const subset=(label,list) => {
    const targets = new Set(list.map(r=>byNum.get(r.matched_ref).PMID));
    const printed = new Set(list.map(r=>byNum.get(r.printed_ref).PMID));
    const recovered = [...targets].filter(id=>printed.has(id)).length;
    const own=list.filter(r=>r.matched_ref===r.printed_ref).length;
    return [label,list.length,own,recovered,targets.size-recovered];
  };
  const scores=[subset("all",table),subset("chondrosarcoma",broad),
    subset("with surgery",broad.filter(r=>+r.surgery)),
    subset("with SBRT",broad.filter(r=>+r.SBRT)),subset("also myxoid",selected)];
  check(scores.map(x=>x.slice(1).join("/")).join(" ")===
    "53/4/52/1 18/2/7/11 10/0/2/8 9/2/5/4 2/0/0/2","PMID overlap");
  const guide=[["row","study","review_arms","myxoid_term","printed_ref","printed_target",
    "target_arms","printed_url","matched_ref","matched_url","also_found_by_row_in_18",
    "primary_EMC_status"]];
  let switches=0, disjoint=0;
  const prior={
    Longhi:"Reused Table 2. Five with EMC treated. Individual response unavailable.",
    Tetta:"Review wording only. Verify 2021 report separately from 2020.",
    Schur:"Review wording only. Abstract does not resolve EMC.",
    Frakulli:"Pending. Check overlap with Salvi meeting report and Longhi."
  };
  for (const r of broad) {
    const other=byMatched.get(r.printed_ref), arrives=byPrinted.get(r.matched_ref);
    const url=n=>"https://pubmed.ncbi.nlm.nih.gov/"+byNum.get(n).PMID+"/";
    check(other && (+other.surgery||+other.SBRT),"Missing treatment row");
    if (arms(other)!==arms(r)) switches++;
    if (!(+r.SBRT && +other.SBRT) && !(+r.surgery && +other.surgery)) disjoint++;
    guide.push([r.row,r.supp_name+" "+r.year,arms(r),r.myxoid_mentioned,
      r.printed_ref,other.supp_name+" "+other.year,arms(other),url(r.printed_ref),
      r.matched_ref,url(r.matched_ref),broad.includes(arrives)?arrives.row:"",
      prior[r.supp_name]||"Pending primary verification for EMC."]);
  }
  check(switches===6 && disjoint===4 && guide.filter(x=>x[2]==="SBRT" &&
        x[6]==="surgery").length===4,"Displayed arms");
  challenge(table);
  const ctrl=distribution(table,broad,false), mixed=distribution(table,broad,true);
  const controls=[["recovered","all_selections","same_arm_mix"],
    ...ctrl.hist.map((v,i)=>[i,v,mixed.hist[i]])];
  check(ctrl.total===64617565719070n && mixed.total===107587682400n &&
        Math.abs(ctrl.mean-(4*18/53+48*18*17/(53*52)))<1e-10,"Control mean");
  const primary=json(rad+"meeting.json");
  check(primary.author.slice(0,3).map(r=>r.family).join("/")==="Salvi/Frakulli/Longhi",
        "Meeting byline");

  const history=index(rows(lung+"discovery.csv"),"pmcid");
  const decisions=rows(lung+"decisions.csv"), examined=new Set(decisions.map(r=>r.pmcid));
  const resolved=index(rows(clinical+"titles/review.csv").filter(r=>r.prior==="unresolved"),"pmcid");
  const frame=index(rows(trials+"frame.csv"),"pmcid");
  const trialDecisions=index([...rows(trials+"decisions.csv"),...rows(trials+"extra.csv")],"pmcid");
  const assessments=index(rows("2026-12-13-emc-validation/reread/assessments.csv"),"pmcid");
  const sources=json(bone+"mixedbone/sources.json");
  const screen=index(rows(bone+"mixedbone/screen.csv"),"source");
  const lungQ=json(lung+"queries.json"), otherQ=json(clinical+"search/searches.json");
  const combined=new Set([...lungQ.narrow.idlist,...lungQ.spelling.idlist].map(k=>"PMC"+k));
  check(history.size===646 && combined.size===646 && [...history.keys()].every(k=>combined.has(k))
        && decisions.length===65 && resolved.size===54 && screen.size===611 &&
        frame.size===945,"Coverage");
  const field="additional table or caption";
  const identical=(id,r)=>!!r && /^[0-9a-f]{64}$/.test(r.sha256) &&
    r.sha256===sources[id]?.sha256;
  const overlap=[...screen.keys()].filter(id=>history.has(id));
  const same=overlap.filter(id=>identical(id,history.get(id)));
  const usable=same.filter(id=>screen.get(id).body_screen!=="no body");
  const open=usable.filter(id=>!examined.has(id));
  const extra=open.filter(id=>screen.get(id).body_screen===field);
  check(overlap.length===152 && same.length===89 &&
        same.every(id=>history.get(id).source===sources[id].url) &&
        usable.length===88 && open.length===75 && extra.length===11 &&
        open.filter(id=>screen.get(id).body_screen==="flag").length===50 &&
        open.filter(id=>screen.get(id).body_screen==="no flag").length===14,
        "Historical overlap");
  const known=extra.filter(id=>identical(id,frame.get(id)));
  check(known.length===9 && known.every(id=>frame.get(id).content_hit==="1" &&
        frame.get(id).title_abstract_hit==="0" && trialDecisions.has(id)) &&
        extra.filter(id=>!frame.has(id)).sort().join(",")==="PMC11544818,PMC7761870",
        "Trial survey overlap");

  const flags=[["pmcid","source","lung_inventory","same_lung_file","same_trial_file",
    "trial_screen_reason","later_trial_review","next_check"]];
  const actions={
    PMC10073839:"Lung treatment identified. No individual response in report or supplements.",
    PMC11544818:"Lung treatment identified. Seek patient-linked response.",
    PMC7761870:"Verify diagnosis and radiation site before inclusion.",
    PMC2941877:"Diagnosis unresolved. Do not assign the plotted change to verified EMC.",
    PMC7763753:"Check parent appendix for enrollment and linked outcomes.",
    PMC9231369:"Check pazopanib exposure study for diagnosis and linked outcomes."
  };
  for (const [id,s] of screen) {
    if (s.body_screen!==field) continue;
    const h=history.get(id), f=frame.get(id);
    flags.push([id,"https://pmc.ncbi.nlm.nih.gov/articles/"+id+"/",h?.stage||"outside",
      h?Number(identical(id,h)):"",f?Number(identical(id,f)):"",
      trialDecisions.get(id)?.reason||"",assessments.get(id)?.reason||"",
      actions[id]||"Pending lung-specific review. A term hit alone is insufficient."]);
  }
  check(flags.length===31 && flags.slice(1).filter(r=>r[2]!=="outside").length===14 &&
        !flags.slice(1).some(r=>examined.has(r[0])),"Expanded fields");

  const organ=/\b(lungs?|pulmonary)\b/i;
  const radiation=/\b(radiotherap\w*|radiation|irradiat\w*|stereotactic|SBRT|SABR)\b/i;
  function titleCheck(records) {
    const o=records.filter(r=>organ.test(r.title)), t=records.filter(r=>radiation.test(r.title));
    return [records.length,o.length,t.length,new Set([...o,...t]).size,
      o.filter(r=>t.includes(r)).map(r=>r.pmcid).sort()];
  }
  const articles=[...history.values()].map(r=>({...r,title:r.title||resolved.get(r.pmcid)?.title}));
  check(articles.every(r=>r.title) && [...resolved.keys()].every(id=>!history.get(id).title),
        "Complete titles");
  const unread=articles.filter(r=>!examined.has(r.pmcid));
  const allTitles=titleCheck(articles), add=titleCheck(unread);
  const examples=["PMC10073839","PMC11544818"];
  check(allTitles.join("/")==="646/32/11/41/"+examples.join(",") &&
        add.join("/")==="591/28/8/34/"+examples.join(",") &&
        articles.filter(r=>/\b(stereotactic|SBRT|SABR)\b/i.test(r.title))
          .map(r=>r.pmcid).sort().join(",")==="PMC10073839,PMC11544818,PMC8848098",
        "Post hoc title challenge");
  const shortlist=[["pmcid","source","lung_term","radiation_term","title_or_excerpt","trial_screen_reason"]];
  for (const r of unread) {
    const lungFlag=organ.test(r.title), radiationFlag=radiation.test(r.title);
    if (lungFlag || radiationFlag) shortlist.push([r.pmcid,
      "https://pmc.ncbi.nlm.nih.gov/articles/"+r.pmcid+"/",+lungFlag,+radiationFlag,
      r.title.length>240 ? r.title.slice(0,110)+"… [collection, follow source]" : r.title,
      trialDecisions.get(r.pmcid)?.reason||""]);
  }
  const printedBroad = new Set(broad.map(r=>r.printed_ref));
  check(selected.filter(r=>printedBroad.has(r.matched_ref)).map(r=>r.supp_name).join()==="Schur",
        "Myxoid rows within larger selection");
  check(unread.filter(r=>r.title.length>240 && (organ.test(r.title)||radiation.test(r.title)))
          .map(r=>r.pmcid).join()==="PMC9811971","Unusual title");
  check(articles.filter(r=>r.stage==="examined").length===49 &&
        articles.filter(r=>r.stage==="archived abstract").length===6 &&
        articles.every(r=>examined.has(r.pmcid)===["examined","archived abstract"].includes(r.stage)),
        "Prior decisions");
  const trialTitles=titleCheck([...frame.values()]);
  check(trialTitles[4].join(",")==="PMC10073839,PMC11127211" &&
        frame.get("PMC11127211").content_hit==="0","Other search population");
  const searches=["pmc0","pmc1","pubmed0","pubmed1"];
  for (const key of searches) {
    const q=otherQ[key];
    check(new Set(q.ids).size===Number(q.count),"Incomplete query "+key);
  }
  for (const [i,id] of examples.entries()) {
    const p=["37013415","39518034"][i];
    check(extra.includes(id) && lungQ.narrow.idlist.includes(id.slice(3)) &&
          !lungQ.ti.idlist.includes(p) && otherQ.pmc0.ids.includes(id.slice(3))===(i===0) &&
          otherQ.pmc1.ids.includes(id.slice(3)) && !otherQ.pubmed0.ids.includes(p) &&
          !otherQ.pubmed1.ids.includes(p),"Search route "+p);
    for (const study of i ? ["rad","tetta"] : ["sabr"]) {
      check(identical(id,json(bone+study+"/sources.json")[id]),"Evidence version "+id);
    }
  }
  for (const p of pmids.keys()) {
    check(!otherQ.pubmed0.ids.includes(p) && !otherQ.pubmed1.ids.includes(p),
          "Unexpected PubMed overlap "+p);
  }
  return {
    "leads.csv":csv(guide),
    "scores.csv":csv([["selection","rows","correct_directly","recovered_in_set","missing"],...scores]),
    "controls.csv":csv(controls),
    "flags.csv":csv(flags),
    "titles.csv":csv(shortlist)
  };
}

function verify(read) {
  const outputs=analyze(path=>read("../"+path));
  for (const [name,data] of Object.entries(outputs)) {
    check(read(name).replace(/\r\n/g,"\n")===data,"Output changed: "+name);
  }
  return "Verified 53 reference links, 18 leads, exact controls, 646 titles and 30 expanded flags.";
}
if (typeof module!=="undefined" && require.main===module) {
  const fs=require("node:fs"), path=require("node:path");
  console.log(verify(file=>fs.readFileSync(path.join(__dirname,file),"utf8")));
}

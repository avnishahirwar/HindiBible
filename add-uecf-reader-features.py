#!/usr/bin/env python3
"""Add original, browser-local reading controls inspired by UECF's Hindi Bible UI.
Indian Hindi audio notes: request hi-IN, prefer an installed hi-IN voice, and expose available Hindi voices with a transparent fallback status.
The build pipeline validates the hi-IN voice preference and syntax before publishing the reader assets.

This generator only decorates existing reader/navigation pages. It does not
change a single Bible verse or copy UECF HTML, CSS, scripts, names, or media.
"""
from pathlib import Path
from html import escape
import json
import re
import sys

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else "dist")
BASE = "https://hindi-bible.pages.dev"

# Book aliases are original navigation metadata, not Bible text.
BOOKS = [
("01","उत्पत्ति","Genesis","utpatti",50,"old","Gn"),
("02","निर्गमन","Exodus","nirgaman",40,"old","Ex"),
("03","लैव्यवस्था","Leviticus","levyavyavastha",27,"old","Lv"),
("04","गिनती","Numbers","ginti",36,"old","Nm"),
("05","व्यवस्थाविवरण","Deuteronomy","vyavasthavivaran",34,"old","Dt"),
("06","यहोशू","Joshua","yahoshu",24,"old","Js"),
("07","न्यायियों","Judges","nyayiyon",21,"old","Jg"),
("08","रूत","Ruth","ruth",4,"old","Rt"),
("09","1 शमूएल","1 Samuel","1 shamuel",31,"old","1Sm"),
("10","2 शमूएल","2 Samuel","2 shamuel",24,"old","2Sm"),
("11","1 राजा","1 Kings","1 raja",22,"old","1Ki"),
("12","2 राजा","2 Kings","2 raja",25,"old","2Ki"),
("13","1 इतिहास","1 Chronicles","1 itihas",29,"old","1Ch"),
("14","2 इतिहास","2 Chronicles","2 itihas",36,"old","2Ch"),
("15","एज्रा","Ezra","ejra",10,"old","Ez"),
("16","नहेमायाह","Nehemiah","nehemaya",13,"old","Ne"),
("17","एस्तेर","Esther","ester",10,"old","Es"),
("18","अय्यूब","Job","ayyub",42,"old","Jb"),
("19","भजन संहिता","Psalms","bhajan sanhita",150,"old","Ps"),
("20","नीतिवचन","Proverbs","neetivachan",31,"old","Pr"),
("21","सभोपदेशक","Ecclesiastes","sabhopadeshak",12,"old","Ec"),
("22","श्रेष्ठगीत","Song of Solomon","shreshthgeet",8,"old","So"),
("23","यशायाह","Isaiah","yashaya",66,"old","Is"),
("24","यिर्मयाह","Jeremiah","yirmayah",52,"old","Je"),
("25","विलापगीत","Lamentations","vilapgeet",5,"old","La"),
("26","यहेजकेल","Ezekiel","yehezkiel",48,"old","Eze"),
("27","दानिय्येल","Daniel","daniyyel",12,"old","Da"),
("28","होशे","Hosea","hoshe",14,"old","Ho"),
("29","योएल","Joel","yoel",3,"old","Joe"),
("30","आमोस","Amos","amos",9,"old","Am"),
("31","ओबद्दाह","Obadiah","obaddah",1,"old","Ob"),
("32","योना","Jonah","yona",4,"old","Jon"),
("33","मीका","Micah","mika",7,"old","Mic"),
("34","नहूम","Nahum","nahum",3,"old","Na"),
("35","हबक्कूक","Habakkuk","habakkuk",3,"old","Hab"),
("36","सपन्याह","Zephaniah","safanyah",3,"old","Zep"),
("37","हाग्गै","Haggai","haggai",2,"old","Hag"),
("38","जकर्याह","Zechariah","jakaryah",14,"old","Zec"),
("39","मलाकी","Malachi","malaki",4,"old","Mal"),
("40","मत्ती","Matthew","matti",28,"new","Mt"),
("41","मरकुस","Mark","markus",16,"new","Mk"),
("42","लूका","Luke","luka",24,"new","Lk"),
("43","यूहन्ना","John","yuhanna",21,"new","Jn"),
("44","प्रेरितों के काम","Acts","preriton ke kam",28,"new","Ac"),
("45","रोमियो","Romans","romiyo",16,"new","Ro"),
("46","1 कुरिन्थियों","1 Corinthians","1 kurinthiyon",16,"new","1Co"),
("47","2 कुरिन्थियों","2 Corinthians","2 kurinthiyon",13,"new","2Co"),
("48","गलातियों","Galatians","galatiyon",6,"new","Ga"),
("49","इफिसियों","Ephesians","ifisiyon",6,"new","Eph"),
("50","फिलिप्पियों","Philippians","filippiyon",4,"new","Php"),
("51","कुलुस्सियों","Colossians","kulussiyon",4,"new","Col"),
("52","1 थिस्सलुनीकियों","1 Thessalonians","1 thessaluniki",5,"new","1Th"),
("53","2 थिस्सलुनीकियों","2 Thessalonians","2 thessaluniki",3,"new","2Th"),
("54","1 तीमुथियुस","1 Timothy","1 timuthiyus",6,"new","1Ti"),
("55","2 तीमुथियुस","2 Timothy","2 timuthiyus",4,"new","2Ti"),
("56","तीतुस","Titus","titus",3,"new","Tit"),
("57","फिलेमोन","Philemon","philemon",1,"new","Phm"),
("58","इब्रानियों","Hebrews","ibraniyon",13,"new","Heb"),
("59","याकूब","James","yakub",5,"new","Jas"),
("60","1 पतरस","1 Peter","1 patras",5,"new","1Pe"),
("61","2 पतरस","2 Peter","2 patras",3,"new","2Pe"),
("62","1 यूहन्ना","1 John","1 yuhanna",5,"new","1Jn"),
("63","2 यूहन्ना","2 John","2 yuhanna",1,"new","2Jn"),
("64","3 यूहन्ना","3 John","3 yuhanna",1,"new","3Jn"),
("65","यहूदा","Jude","yahuda",1,"new","Jud"),
("66","प्रकाशित वाक्य","Revelation","prakashit vakya",22,"new","Rev"),
]
if len(BOOKS) != 66 or sum(x[4] for x in BOOKS) != 1189:
    raise SystemExit("Expected 66 books and 1,189 chapters.")

META = [
    {"id":c,"name":hi,"nameEn":en,"roman":roman,"chapters":count,"testament":testament,"abbr":abbr}
    for c,hi,en,roman,count,testament,abbr in BOOKS
]
META_JSON = json.dumps(META, ensure_ascii=False, separators=(",",":"))
BY_CODE = {x["id"]:x for x in META}

PREF_CSS = r"""
:root {
 --pref-bg:#fbf8f1; --pref-card:#fffefa; --pref-ink:#192638;
 --pref-muted:#667386; --pref-line:#e9e2d6; --pref-link:#315579;
 --pref-max:1160px; --pref-line-height:2.05; --pref-verse-pad:7px;
}
html[data-reader-theme="sepia"] {
 color-scheme:light; --pref-bg:#f2e6cd; --pref-card:#fbf2df;
 --pref-ink:#4b3928; --pref-muted:#755e44; --pref-line:#ddc9a6; --pref-link:#805521;
}
html[data-reader-theme="dark"] {
 color-scheme:dark; --pref-bg:#151b25; --pref-card:#202a38;
 --pref-ink:#e7edf5; --pref-muted:#b7c3d1; --pref-line:#3a4759; --pref-link:#a9cbff;
}
html[data-reader-theme="black"] {
 color-scheme:dark; --pref-bg:#000; --pref-card:#0b0b0b;
 --pref-ink:#f1f1f1; --pref-muted:#c2c2c2; --pref-line:#343434; --pref-link:#a9d0ff;
}
html[data-reader-width="narrow"] { --pref-max:780px; }
html[data-reader-width="normal"] { --pref-max:1000px; }
html[data-reader-width="wide"] { --pref-max:1280px; }
html[data-reader-spacing="compact"] { --pref-line-height:1.55; --pref-verse-pad:3px; }
html[data-reader-spacing="comfortable"] { --pref-line-height:2.05; --pref-verse-pad:7px; }
html[data-reader-spacing="relaxed"] { --pref-line-height:2.45; --pref-verse-pad:11px; }
html[data-reader-density="compact"] { --pref-density-pad:12px; }
html[data-reader-density="comfortable"] { --pref-density-pad:20px; }

html[data-reader-theme] body {
 background:var(--pref-bg)!important; color:var(--pref-ink)!important;
}
html[data-reader-theme] main,
html[data-reader-theme] .page-shell {
 max-width:var(--pref-max)!important;
}
html[data-reader-theme] .hero,
html[data-reader-theme] .panel,
html[data-reader-theme] .book,
html[data-reader-theme] .reader-card,
html[data-reader-theme] .search-panel {
 background:var(--pref-card)!important; color:var(--pref-ink)!important;
 border-color:var(--pref-line)!important;
}
html[data-reader-theme] h1,
html[data-reader-theme] h2,
html[data-reader-theme] h3,
html[data-reader-theme] p,
html[data-reader-theme] label,
html[data-reader-theme] .muted,
html[data-reader-theme] .reader-title h1,
html[data-reader-theme] .reader-title .book-name,
html[data-reader-theme] .verse-text {
 color:var(--pref-ink)!important;
}
html[data-reader-theme] a { color:var(--pref-link)!important; }
html[data-reader-theme] .verse {
 background:var(--pref-card)!important;
 border-color:var(--pref-line)!important;
 padding-top:var(--pref-verse-pad)!important;
 padding-bottom:var(--pref-verse-pad)!important;
}
html[data-reader-theme] .verse-text {
 line-height:var(--pref-line-height)!important;
}
html[data-reader-theme="dark"] .verse-number,
html[data-reader-theme="black"] .verse-number {color:#e0bd79!important;}
html[data-reader-theme] .reader-card {padding:var(--pref-density-pad)!important;}
html[data-reader-theme] input,
html[data-reader-theme] select,
html[data-reader-theme] textarea {
 background:var(--pref-card)!important; color:var(--pref-ink)!important;
 border-color:var(--pref-line)!important;
}
html[data-reader-theme] .site-footer {
 background:#172d47!important; color:#e1e8f0!important;
}

.uecf-reader-trigger {
 min-height:40px; padding:8px 12px; border-radius:10px;
 border:1px solid var(--pref-line,#dce4ee); background:var(--pref-card,#fff);
 color:var(--pref-ink,#192638); font:inherit; font-weight:650; cursor:pointer;
}
.uecf-reader-trigger:hover,.uecf-reader-trigger:focus-visible {
 outline:2px solid #789dcc; outline-offset:2px;
}
.uecf-reader-dialog {
 width:min(94vw,610px); max-height:88vh; overflow:auto;
 border:1px solid var(--pref-line); border-radius:18px; padding:0;
 background:var(--pref-card); color:var(--pref-ink);
 box-shadow:0 20px 70px rgba(0,0,0,.3);
}
.uecf-reader-dialog::backdrop {background:rgba(10,18,30,.62);}
.uecf-reader-dialog-inner {padding:20px;}
.uecf-reader-dialog header {display:flex;align-items:center;justify-content:space-between;gap:12px;margin-bottom:10px;}
.uecf-reader-dialog h2 {font-size:1.35rem;margin:0;color:var(--pref-ink);}
.uecf-reader-dialog h3 {font-size:1rem;margin:18px 0 8px;color:var(--pref-ink);}
.uecf-reader-dialog p {color:var(--pref-muted);margin:6px 0;}
.uecf-pref-grid {display:flex;flex-wrap:wrap;gap:8px;}
.uecf-pref-grid button,.uecf-dialog-action {
 border:1px solid var(--pref-line); background:transparent; color:var(--pref-ink);
 border-radius:10px;padding:9px 12px;font:inherit;cursor:pointer;
}
.uecf-pref-grid button[aria-pressed="true"] {background:#dfeafa;border-color:#7da3d7;color:#183c6d;font-weight:750;}
html[data-reader-theme="dark"] .uecf-pref-grid button[aria-pressed="true"],
html[data-reader-theme="black"] .uecf-pref-grid button[aria-pressed="true"] {background:#29415f;color:#fff;}
.uecf-dialog-close {border:1px solid var(--pref-line);background:transparent;color:var(--pref-ink);border-radius:9px;padding:7px 11px;cursor:pointer;}
.uecf-dialog-link {display:inline-flex;margin-top:16px;font-weight:700;}
.uecf-settings-status {font-size:.88rem;min-height:1.4em;color:var(--pref-muted);}
.uecf-chapter-picker {width:min(94vw,680px);}
.uecf-chapter-grid {display:grid;grid-template-columns:repeat(auto-fill,minmax(48px,1fr));gap:8px;margin-top:16px;}
.uecf-chapter-grid a {display:grid;place-items:center;min-height:44px;border:1px solid var(--pref-line);border-radius:9px;text-decoration:none;background:var(--pref-bg);font-weight:700;}
.uecf-chapter-grid a[aria-current="page"] {background:#dfeafa;border-color:#7da3d7;}
.uecf-reader-jump {display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin:12px 0;}
.uecf-reader-jump a,.uecf-reader-jump button {display:inline-flex;align-items:center;justify-content:center;min-height:40px;border:1px solid var(--pref-line);border-radius:10px;padding:7px 11px;background:var(--pref-card);color:var(--pref-ink);font:inherit;text-decoration:none;cursor:pointer;}
.uecf-search-scope {min-height:40px;max-width:190px;padding:7px 9px;border:1px solid var(--pref-line);border-radius:9px;background:var(--pref-card);color:var(--pref-ink);}
.uecf-search-results {display:grid;gap:8px;margin-top:12px;}
.uecf-search-results article {border:1px solid var(--pref-line);background:var(--pref-card);border-radius:10px;padding:10px 12px;}
.uecf-search-results a {font-weight:750;}
.uecf-reader-book-tools {margin:10px 0 16px;padding:14px;border:1px solid var(--pref-line);border-radius:14px;background:var(--pref-card);}
.uecf-reader-book-tools input {width:100%;min-height:44px;border:1px solid var(--pref-line);border-radius:9px;padding:9px 12px;font:inherit;background:var(--pref-bg);color:var(--pref-ink);}
.uecf-reader-tabs {display:flex;flex-wrap:wrap;gap:7px;margin:10px 0;}
.uecf-reader-tabs button {border:1px solid var(--pref-line);background:var(--pref-bg);color:var(--pref-ink);border-radius:999px;padding:6px 12px;cursor:pointer;}
.uecf-reader-tabs button[aria-pressed="true"] {background:#dfeafa;color:#183c6d;border-color:#7da3d7;font-weight:750;}
.uecf-reader-matches {display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;margin-top:10px;}
.uecf-reader-match {display:flex;gap:7px;align-items:center;justify-content:space-between;border:1px solid var(--pref-line);border-radius:10px;padding:9px 10px;background:var(--pref-bg);}
.uecf-reader-match button {font:inherit;border:0;background:transparent;color:var(--pref-ink);cursor:pointer;text-align:left;}
.uecf-reader-match .fav-toggle {font-size:1.3rem;min-width:36px;color:#a16d20;}
.uecf-book-fav {border:1px solid var(--pref-line);background:transparent;border-radius:9px;color:#a16d20;cursor:pointer;font-size:1.2rem;min-width:36px;min-height:34px;}
.book-heading {align-items:center;}
.book-title{display:flex;flex-direction:column;min-width:0;gap:1px}.book-en{font-size:.8rem;font-weight:500;color:var(--pref-muted)}
.uecf-verse-action-dialog {width:min(94vw,440px);max-width:440px;margin:auto;border:1px solid var(--pref-line);border-radius:17px;padding:18px;background:var(--pref-card);color:var(--pref-ink);}
.uecf-verse-action-dialog::backdrop {background:rgba(10,18,30,.55);}
.uecf-verse-action-dialog button {width:100%;margin-top:8px;min-height:43px;border-radius:9px;border:1px solid var(--pref-line);background:var(--pref-bg);color:var(--pref-ink);font:inherit;cursor:pointer;}

.uecf-verse-action-dialog p {line-height:1.7;max-height:32vh;overflow:auto;color:var(--pref-ink);}
.reader-title h2{font-size:1.35rem;line-height:1.35;margin:.2rem 0;color:var(--pref-ink)}
.uecf-verse-actions{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.uecf-verse-actions button{margin:0}
.uecf-note-label{display:grid;gap:6px;grid-column:1/-1;font-weight:650}
.uecf-note-label textarea{width:100%;min-height:82px;padding:9px;border:1px solid var(--pref-line);border-radius:9px;background:var(--pref-bg);color:var(--pref-ink);font:inherit}
.verse.user-verse-highlight{background:#fff0b3!important;border-radius:8px}
.user-note-indicator{display:inline-block;margin:3px 6px;padding:1px 7px;border-radius:999px;background:#dceafe;color:#173c70;font-size:.75rem}
.uecf-verse-backup{margin-top:12px;border:1px solid var(--pref-line);border-radius:12px;padding:12px;background:var(--pref-card);color:var(--pref-ink)}
.uecf-verse-backup summary{cursor:pointer;font-weight:700}
.uecf-backup-actions{display:flex;flex-wrap:wrap;gap:10px;align-items:center}
.uecf-backup-actions button,.uecf-backup-actions label{padding:8px 11px;border:1px solid var(--pref-line);border-radius:9px;background:var(--pref-bg);color:var(--pref-ink);font:inherit}
.uecf-backup-actions input{display:block;max-width:100%;margin-top:6px}
@media(max-width:520px){.uecf-verse-actions{grid-template-columns:1fr}.uecf-backup-actions{display:grid}}

@media(max-width:640px) {
 .uecf-reader-matches {grid-template-columns:1fr;}
 .uecf-reader-dialog-inner {padding:15px;}
}
.uecf-audio-speed{display:flex;flex-wrap:wrap;align-items:center;gap:10px;margin:12px 0;padding:12px 14px;border:1px solid var(--pref-line);border-radius:12px;background:var(--pref-card);color:var(--pref-ink)}
.uecf-audio-speed label{font-weight:700}
.uecf-audio-speed input[type="range"]{width:min(260px,48vw);accent-color:var(--pref-link)}
.uecf-audio-speed output{min-width:3.5em;font-weight:750;font-variant-numeric:tabular-nums}
.uecf-audio-speed small{flex-basis:100%;color:var(--pref-muted)}
.uecf-audio-speed select{max-width:100%;min-width:min(250px,100%);padding:8px 10px;border:1px solid var(--pref-line);border-radius:8px;background:var(--pref-bg);color:var(--pref-ink);font:inherit}
.uecf-audio-speed .uecf-audio-voice-status{flex-basis:100%;font-weight:600}
.uecf-audio-speed button{padding:8px 11px;border:1px solid var(--pref-line);border-radius:9px;background:var(--pref-bg);color:var(--pref-ink);font:inherit;cursor:pointer}
@media print {
 .uecf-reader-trigger,.uecf-reader-dialog,.uecf-reader-jump,.uecf-reader-book-tools,.uecf-verse-action-dialog {display:none!important;}
}
"""

PREF_JS = r"""
(function(){
"use strict";
var PREF_KEY="hindiBibleReaderPreferencesV1";
var FONT_KEY="hindiBibleFontSize";
var FAV_KEY="hindiBibleFavoriteBooksV1";
function safeRead(key,fallback){try{var value=JSON.parse(localStorage.getItem(key)||"null");return value===null?fallback:value;}catch(e){return fallback;}}
function safeWrite(key,value){try{localStorage.setItem(key,JSON.stringify(value));return true;}catch(e){return false;}}
function normalize(s){return String(s||"").toLocaleLowerCase("hi").normalize("NFC").replace(/[\u200c\u200d]/g,"").replace(/\s+/g," ").trim();}
var meta=window.HINDI_BIBLE_BOOK_META||window.BIBLE_BOOKS||[];
function getBook(code){return meta.find(function(b){return String(b.id||b.code).padStart(2,"0")===String(code).padStart(2,"0");});}
function prefs(){
 var saved=safeRead(PREF_KEY,{});
 var legacy=1.08;try{legacy=Number(localStorage.getItem(FONT_KEY)||"1.08");}catch(e){}
 return Object.assign({theme:"light",width:"normal",spacing:"comfortable",density:"comfortable",fontSize:Number.isFinite(legacy)?legacy:1.08},saved||{});
}
var state=prefs();
function clamp(n,min,max){return Math.min(max,Math.max(min,n));}
function applyPrefs(){
 var root=document.documentElement;
 root.dataset.readerTheme=state.theme;
 root.dataset.readerWidth=state.width;
 root.dataset.readerSpacing=state.spacing;
 root.dataset.readerDensity=state.density;
 var size=clamp(Number(state.fontSize)||1.08,.9,1.5);
 root.style.setProperty("--reader-size",size.toFixed(2)+"rem");
 try{localStorage.setItem(FONT_KEY,String(size));}catch(e){}
 safeWrite(PREF_KEY,state);
 document.querySelectorAll("[data-pref-theme]").forEach(function(b){b.setAttribute("aria-pressed",String(b.dataset.prefTheme===state.theme));});
 document.querySelectorAll("[data-pref-width]").forEach(function(b){b.setAttribute("aria-pressed",String(b.dataset.prefWidth===state.width));});
 document.querySelectorAll("[data-pref-spacing]").forEach(function(b){b.setAttribute("aria-pressed",String(b.dataset.prefSpacing===state.spacing));});
 document.querySelectorAll("[data-pref-density]").forEach(function(b){b.setAttribute("aria-pressed",String(b.dataset.prefDensity===state.density));});
}
function ensureSettings(){
 var dialog=document.getElementById("readerSettingsDialog");
 if(!dialog){
  dialog=document.createElement("dialog");dialog.id="readerSettingsDialog";dialog.className="uecf-reader-dialog";
  dialog.innerHTML='<div class="uecf-reader-dialog-inner"><header><h2>पठन सेटिंग</h2><button class="uecf-dialog-close" type="button" data-close-reader-settings aria-label="बंद करें">✕</button></header>'+
  '<p>आपकी पसंद इसी ब्राउज़र में सुरक्षित रहती है।</p>'+
  '<h3>रंग / Theme</h3><div class="uecf-pref-grid">'+
  '<button type="button" data-pref-theme="light">हल्का</button><button type="button" data-pref-theme="sepia">सेपिया</button><button type="button" data-pref-theme="dark">गहरा</button><button type="button" data-pref-theme="black">काला</button></div>'+
  '<h3>अक्षर आकार</h3><div class="uecf-pref-grid"><button type="button" data-pref-font="down">A− छोटे</button><button type="button" data-pref-font="reset">सामान्य</button><button type="button" data-pref-font="up">A+ बड़े</button></div>'+
  '<h3>पंक्ति अंतर / Line spacing</h3><div class="uecf-pref-grid"><button type="button" data-pref-spacing="compact">संक्षिप्त</button><button type="button" data-pref-spacing="comfortable">सामान्य</button><button type="button" data-pref-spacing="relaxed">खुला</button></div>'+
  '<h3>पठन चौड़ाई / Reading width</h3><div class="uecf-pref-grid"><button type="button" data-pref-width="narrow">संकीर्ण</button><button type="button" data-pref-width="normal">सामान्य</button><button type="button" data-pref-width="wide">चौड़ी</button></div>'+
  '<h3>पठन घनत्व</h3><div class="uecf-pref-grid"><button type="button" data-pref-density="compact">संक्षिप्त</button><button type="button" data-pref-density="comfortable">आरामदायक</button></div>'+
  '<p class="uecf-settings-status" id="readerSettingsStatus" role="status" aria-live="polite"></p>'+
  '<a class="uecf-dialog-link" href="/languages/">अन्य भाषाएँ और बाहरी Bible versions देखें →</a></div>';
  document.body.append(dialog);
 }
 if(!document.querySelector("[data-open-reader-settings]")){
  var host=document.querySelector(".reader-tools,.actions,.tools")||document.querySelector("main");
  if(host){var button=document.createElement("button");button.type="button";button.className="uecf-reader-trigger";button.textContent="पठन सेटिंग ⚙";button.setAttribute("data-open-reader-settings","");host.append(button);}
 }
 document.querySelectorAll("[data-open-reader-settings]").forEach(function(btn){
  btn.addEventListener("click",function(){applyPrefs();if(typeof dialog.showModal==="function")dialog.showModal();else dialog.setAttribute("open","");});
 });
 dialog.addEventListener("click",function(e){if(e.target===dialog)dialog.close();});
 dialog.querySelectorAll("[data-close-reader-settings]").forEach(function(b){b.addEventListener("click",function(){dialog.close();});});
 dialog.querySelectorAll("[data-pref-theme]").forEach(function(b){b.addEventListener("click",function(){state.theme=b.dataset.prefTheme;applyPrefs();});});
 dialog.querySelectorAll("[data-pref-width]").forEach(function(b){b.addEventListener("click",function(){state.width=b.dataset.prefWidth;applyPrefs();});});
 dialog.querySelectorAll("[data-pref-spacing]").forEach(function(b){b.addEventListener("click",function(){state.spacing=b.dataset.prefSpacing;applyPrefs();});});
 dialog.querySelectorAll("[data-pref-density]").forEach(function(b){b.addEventListener("click",function(){state.density=b.dataset.prefDensity;applyPrefs();});});
 dialog.querySelectorAll("[data-pref-font]").forEach(function(b){b.addEventListener("click",function(){var action=b.dataset.prefFont;state.fontSize=action==="reset"?1.08:clamp((Number(state.fontSize)||1.08)+(action==="up" ? 0.08 : -0.08),.9,1.5);applyPrefs();});});
}
function addChapterNavigation(){
 var nav=document.querySelector(".chapter-nav");
 var match=location.pathname.match(/\/bible\/(\d{2})\/(\d+)\.html$/);
 var code=document.body.dataset.readerBook||(match&&match[1]);
 var chapter=Number(document.body.dataset.readerChapter||(match&&match[2]));
 if(!nav||!code||!chapter)return;
 var book=getBook(code);
 if(!book)return;
 if(!nav.querySelector("[data-reader-first]")){
  var first=document.createElement("a");first.href="/bible/"+code+"/1.html";first.className="uecf-reader-jump-link";first.dataset.readerFirst="";first.textContent="« पहला";first.setAttribute("aria-label",book.name+" पहला अध्याय");
  nav.insertBefore(first,nav.firstChild);
 }
 if(!nav.querySelector("[data-chapter-picker]")){
  var picker=document.createElement("button");picker.type="button";picker.dataset.chapterPicker="";picker.className="uecf-reader-jump-button";picker.textContent="अध्याय चुनें ▦";
  nav.insertBefore(picker,nav.children[1]||null);
  picker.addEventListener("click",openChapterPicker);
 }
 if(!nav.querySelector("[data-reader-last]")){
  var last=document.createElement("a");last.href="/bible/"+code+"/"+book.chapters+".html";last.className="uecf-reader-jump-link";last.dataset.readerLast="";last.textContent="अंतिम »";last.setAttribute("aria-label",book.name+" अंतिम अध्याय");
  nav.append(last);
 }
}
function openChapterPicker(){
 var match=location.pathname.match(/\/bible\/(\d{2})\/(\d+)\.html$/);
 var code=document.body.dataset.readerBook||(match&&match[1]);
 var chapter=Number(document.body.dataset.readerChapter||(match&&match[2]));
 if(!code||!chapter)return;
 var book=getBook(code);if(!book)return;
 var dialog=document.getElementById("chapterPickerDialog");
 if(!dialog){
  dialog=document.createElement("dialog");dialog.id="chapterPickerDialog";dialog.className="uecf-reader-dialog uecf-chapter-picker";
  dialog.innerHTML='<div class="uecf-reader-dialog-inner"><header><h2 id="chapterPickerTitle">अध्याय चुनें</h2><button type="button" class="uecf-dialog-close" data-close-picker>✕ बंद करें</button></header><div class="uecf-chapter-grid" id="chapterPickerGrid"></div></div>';
  document.body.append(dialog);
  dialog.querySelector("[data-close-picker]").addEventListener("click",function(){dialog.close();});
 }
 var grid=dialog.querySelector("#chapterPickerGrid");grid.replaceChildren();
 dialog.querySelector("#chapterPickerTitle").textContent=book.name+" — "+book.chapters+" अध्याय";
 for(var n=1;n<=book.chapters;n++){
  var a=document.createElement("a");a.href="/bible/"+code+"/"+n+".html";a.textContent=String(n);
  if(n===chapter)a.setAttribute("aria-current","page");
  grid.append(a);
 }
 if(typeof dialog.showModal==="function")dialog.showModal();else dialog.setAttribute("open","");
}
function addSearchScopes(){
 var form=document.querySelector("form[data-search-form]");
 if(!form||form.dataset.readerScopedSearchReady==="true")return;
 var match=location.pathname.match(/\/bible\/(\d{2})\/(\d+)\.html$/);
 var code=document.body.dataset.readerBook||(match&&match[1]);
 var chapter=Number(document.body.dataset.readerChapter||(match&&match[2]));
 if(!code||!chapter)return;
 var input=form.querySelector('input[name="q"]');if(!input)return;
 var select=form.querySelector("[data-reader-search-scope]");
 if(!select){
  select=document.createElement("select");select.className="uecf-search-scope";select.dataset.readerSearchScope="";
  select.setAttribute("aria-label","खोज का क्षेत्र");
  [["all","पूरी बाइबिल"],["book","इस पुस्तक में"],["chapter","इस अध्याय में"]].forEach(function(item){var o=document.createElement("option");o.value=item[0];o.textContent=item[1];select.append(o);});
  form.append(select);
 }
 form.dataset.readerScopedSearchReady="true";
 var results=document.createElement("div");results.className="uecf-search-results";results.setAttribute("aria-live","polite");
 var status=document.createElement("p");status.className="uecf-settings-status";status.setAttribute("role","status");status.setAttribute("aria-live","polite");
 form.insertAdjacentElement("afterend",status);form.insertAdjacentElement("afterend",results);
 form.addEventListener("submit",async function(e){
  if(select.value==="all")return;
  e.preventDefault();e.stopImmediatePropagation();
  var query=normalize(input.value);
  if(!query){status.textContent="खोजने के लिए कोई शब्द लिखें।";results.replaceChildren();return;}
  status.textContent=select.options[select.selectedIndex].text+" में खोज रहे हैं…";
  results.replaceChildren();
  try{
   var rows=await fetch("/data/search-index.json").then(function(r){if(!r.ok)throw new Error("खोज सूची उपलब्ध नहीं है।");return r.json();});
   var found=rows.filter(function(row){return String(row[0]).padStart(2,"0")===code&&(select.value!=="chapter"||Number(row[1])===chapter)&&normalize(row[3]).includes(query);}).slice(0,60);
   if(status)status.textContent=found.length?found.length+" परिणाम मिले।":"इस क्षेत्र में कोई पद नहीं मिला।";
   if(!results)return;
   found.forEach(function(row){
    var book=getBook(row[0]);var ref=(book?book.name:"पुस्तक")+" "+row[1]+":"+row[2];
    var card=document.createElement("article");var a=document.createElement("a");a.href="/bible/"+String(row[0]).padStart(2,"0")+"/"+row[1]+".html#v"+row[2];a.textContent=ref;
    var p=document.createElement("p");p.textContent=row[3];card.append(a,p);results.append(card);
   });
  }catch(error){if(status)status.textContent=error.message||"खोज उपलब्ध नहीं है।";}
 },true);
}
function addVerseActionSheet(){
 var list=document.querySelector(".verse-list");
 if(!list||document.getElementById("verseActionDialog"))return;
 var dialog=document.createElement("dialog");dialog.id="verseActionDialog";dialog.className="uecf-verse-action-dialog";
 dialog.innerHTML='<h2 id="verseActionReference">बाइबिल पद</h2><p id="verseActionText"></p><div class="uecf-verse-actions"><button type="button" data-copy-action="plain">पद कॉपी करें</button><button type="button" data-copy-action="ref">पद और संदर्भ कॉपी करें</button><button type="button" data-share-action>साझा करें</button><button type="button" data-verse-highlight>इस पद को हाईलाइट करें</button><label class="uecf-note-label">निजी नोट<textarea id="versePrivateNote" rows="3" placeholder="इस पद पर अपना निजी मनन लिखें…"></textarea></label><button type="button" data-verse-note-save>नोट सहेजें</button><button type="button" data-close-verse>बंद करें</button></div><p class="uecf-settings-status" id="verseActionStatus" role="status" aria-live="polite"></p>';
 document.body.append(dialog);
 var selected=null;
 function close(){dialog.close();selected=null;}
 dialog.querySelector("[data-close-verse]").addEventListener("click",close);
 list.addEventListener("click",function(e){
  var row=e.target.closest(".verse");if(!row||e.target.closest("button,a"))return;
  if(window.getSelection&&String(window.getSelection()).trim())return;
  var number=row.querySelector(".verse-number")?.textContent.trim()||row.id.replace("v","");
  var text=row.querySelector(".verse-text")?.textContent.trim()||"";
  var bookName=document.querySelector(".book-name")?.textContent?.trim()||getBook(document.body.dataset.readerBook)?.name||"बाइबिल";
  var chapterNumber=Number(document.body.dataset.readerChapter)||Number((document.querySelector(".reader-title h1")?.textContent||"").match(/\\d+/)?.[0])||1;
  selected={reference:bookName+" "+chapterNumber+":"+number,text:text,verseId:row.id||("v"+number),key:(document.body.dataset.readerBook||"")+"/"+chapterNumber+"/"+number};
  dialog.querySelector("#verseActionReference").textContent=selected.reference;
  dialog.querySelector("#verseActionText").textContent=text;
  dialog.querySelector("#verseActionStatus").textContent="";
  dialog.querySelector("#versePrivateNote").value=readVerseData().notes[selected.key]||"";
  dialog.querySelector("[data-verse-highlight]").textContent=readVerseData().highlights[selected.key]?"हाईलाइट हटाएँ":"इस पद को हाईलाइट करें";
  if(typeof dialog.showModal==="function")dialog.showModal();else dialog.setAttribute("open","");
 });
 dialog.querySelectorAll("[data-copy-action]").forEach(function(btn){btn.addEventListener("click",async function(){
  if(!selected)return;var value=btn.dataset.copyAction==="ref"?selected.reference+" — "+selected.text:selected.text;
  try{await navigator.clipboard.writeText(value);dialog.querySelector("#verseActionStatus").textContent="कॉपी हो गया।";}
  catch(e){dialog.querySelector("#verseActionStatus").textContent="कॉपी उपलब्ध नहीं; पद को चुनकर कॉपी करें।";}
 });});
 dialog.querySelector("[data-share-action]").addEventListener("click",async function(){
  if(!selected)return;var data={title:selected.reference,text:selected.reference+" — "+selected.text,url:location.origin+location.pathname+"#"+selected.verseId};
  if(navigator.share){try{await navigator.share(data);dialog.querySelector("#verseActionStatus").textContent="साझा करने का पैनल खुला।";}catch(e){if(e.name!=="AbortError")dialog.querySelector("#verseActionStatus").textContent="साझा करना उपलब्ध नहीं है।";}}
  else{try{await navigator.clipboard.writeText(data.text+"\n"+data.url);dialog.querySelector("#verseActionStatus").textContent="साझा करने के लिए पाठ कॉपी हो गया।";}catch(e){dialog.querySelector("#verseActionStatus").textContent="इस ब्राउज़र में share उपलब्ध नहीं है।";}}
 });
 dialog.querySelector("[data-verse-highlight]").addEventListener("click",function(){
  if(!selected)return;var data=readVerseData();if(data.highlights[selected.key])delete data.highlights[selected.key];else data.highlights[selected.key]="#fff0b3";writeVerseData(data);applyVerseHighlights();dialog.querySelector("[data-verse-highlight]").textContent=data.highlights[selected.key]?"हाईलाइट हटाएँ":"इस पद को हाईलाइट करें";dialog.querySelector("#verseActionStatus").textContent="आपका हाईलाइट इसी डिवाइस में सहेजा गया।";
 });
 dialog.querySelector("[data-verse-note-save]").addEventListener("click",function(){
  if(!selected)return;var data=readVerseData(),value=dialog.querySelector("#versePrivateNote").value.trim();if(value)data.notes[selected.key]=value;else delete data.notes[selected.key];writeVerseData(data);dialog.querySelector("#verseActionStatus").textContent=value?"निजी नोट इसी डिवाइस में सहेजा गया।":"नोट हटा दिया गया।";
 });
}
function readVerseData(){
 try{var value=JSON.parse(localStorage.getItem("hindiBibleVerseDataV1")||"{}");return {highlights:value.highlights&&typeof value.highlights==="object"?value.highlights:{},notes:value.notes&&typeof value.notes==="object"?value.notes:{}};}catch(e){return {highlights:{},notes:{},bookmarks:[]};}
}
function writeVerseData(data){try{localStorage.setItem("hindiBibleVerseDataV1",JSON.stringify(data));}catch(e){}}
function applyVerseHighlights(){
 var data=readVerseData(),code=document.body.dataset.readerBook,chapter=document.body.dataset.readerChapter;
 document.querySelectorAll(".verse-list .verse").forEach(function(row){
  var n=row.querySelector(".verse-number")?.textContent.trim()||row.id.replace("v","");
  var key=code+"/"+chapter+"/"+n;
  row.classList.toggle("user-verse-highlight",!!data.highlights[key]);
  var old=row.querySelector(".user-note-indicator");if(old)old.remove();
  if(data.notes[key]){var badge=document.createElement("span");badge.className="user-note-indicator";badge.textContent="नोट";badge.title="इस पद पर आपका निजी नोट है";row.append(badge);}
 });
}
function addVerseBackup(){
 if(document.getElementById("verseBackupPanel"))return;
 var tools=document.querySelector(".reader-tools");if(!tools)return;
 var box=document.createElement("details");box.id="verseBackupPanel";box.className="uecf-verse-backup";
 box.innerHTML='<summary>मेरे पद-नोट और हाईलाइट</summary><p>ये जानकारी केवल इसी ब्राउज़र/डिवाइस में रहती है। दूसरे डिवाइस पर ले जाने के लिए बैकअप डाउनलोड करें।</p><div class="uecf-backup-actions"><button type="button" data-verse-backup-export>बैकअप डाउनलोड</button><label>बैकअप वापस लाएँ <input type="file" accept="application/json,.json" data-verse-backup-import></label></div><p class="uecf-settings-status" data-verse-backup-status role="status" aria-live="polite"></p>';
 tools.append(box);
 box.querySelector("[data-verse-backup-export]").addEventListener("click",function(){
  var blob=new Blob([JSON.stringify({format:"hindi-bible-reader-backup-v1",createdAt:new Date().toISOString(),data:readVerseData()},null,2)],{type:"application/json"});
  var url=URL.createObjectURL(blob),a=document.createElement("a");a.href=url;a.download="hindi-bible-reader-backup.json";a.click();setTimeout(function(){URL.revokeObjectURL(url);},1000);box.querySelector("[data-verse-backup-status]").textContent="बैकअप डाउनलोड किया गया।";
 });
 box.querySelector("[data-verse-backup-import]").addEventListener("change",function(e){
  var file=e.target.files&&e.target.files[0];if(!file)return;var reader=new FileReader();
  reader.onload=function(){try{var payload=JSON.parse(reader.result);if(payload.format!=="hindi-bible-reader-backup-v1"||!payload.data)throw new Error("गलत बैकअप फ़ाइल");var incoming=payload.data;if(!incoming.highlights||!incoming.notes)throw new Error("बैकअप संरचना अधूरी है");var current=readVerseData();writeVerseData({highlights:{...current.highlights,...incoming.highlights},notes:{...current.notes,...incoming.notes},});applyVerseHighlights();box.querySelector("[data-verse-backup-status]").textContent="बैकअप सफलतापूर्वक मिलाया गया।";}catch(err){box.querySelector("[data-verse-backup-status]").textContent="बैकअप नहीं खुला: "+err.message;}};
  reader.readAsText(file);e.target.value="";
 });
}
function addMobileSwipe(){
 var list=document.querySelector(".verse-list");if(!list)return;var startX=0,startY=0;
 list.addEventListener("touchstart",function(e){if(e.touches.length!==1)return;startX=e.touches[0].clientX;startY=e.touches[0].clientY;},{passive:true});
 list.addEventListener("touchend",function(e){if(!startX)return;var dx=e.changedTouches[0].clientX-startX,dy=e.changedTouches[0].clientY-startY;startX=0;if(Math.abs(dx)<90||Math.abs(dx)<Math.abs(dy)*1.4)return;var links=[...document.querySelectorAll(".chapter-nav a")],next=links.find(a=>/अगला अध्याय/.test(a.textContent)),prev=links.find(a=>/पिछला अध्याय/.test(a.textContent));var target=dx<0?next:prev;if(target&&target.href)location.href=target.href;},{passive:true});
}
function addParallelReaderLink(){ return; }
function addKeyboardNavigation(){
 document.addEventListener("keydown",function(e){
  if(e.altKey||e.ctrlKey||e.metaKey)return;
  var target=e.target;
  var typing=target&&(target.matches("input,textarea,select")||target.isContentEditable||target.closest("dialog[open]"));
  if(e.key==="/"&&!typing){var input=document.querySelector("form[data-search-form] input[name='q'],#readerBookSearch,#bookSearch");if(input){e.preventDefault();input.focus();}}
  if(typing)return;
  if(e.key==="ArrowLeft"||e.key==="ArrowRight"){
   var nav=document.querySelector(".chapter-nav");if(!nav)return;
   var anchors=[...nav.querySelectorAll("a")].filter(function(a){return !a.hasAttribute("data-reader-first")&&!a.hasAttribute("data-reader-last");});
   var next=e.key==="ArrowLeft"?anchors[0]:anchors[anchors.length-1];
   if(next&&!next.classList.contains("disabled")){e.preventDefault();location.href=next.href;}
  }
 });
}
function addReaderFavoritesOnQuick(){
 var search=document.getElementById("readerBookSearch"),list=document.getElementById("readerBookMatches"),status=document.getElementById("readerBookStatus");
 var bookSelect=document.getElementById("book"),chapterSelect=document.getElementById("chapter");
 if(!search||!list||!bookSelect||!chapterSelect)return;
 var active="all",favKey=FAV_KEY;
 function favorites(){var x=safeRead(favKey,[]);return new Set(Array.isArray(x)?x:[]);}
 function save(set){safeWrite(favKey,[...set]);}
 function render(){
  var q=normalize(search.value);var fav=favorites();var matches=meta.filter(function(b){
   var terms=[b.name,b.nameEn,b.roman,b.abbr,b.id,String(Number(b.id))].join(" ");
   return (active==="all"||(active==="old"&&b.testament==="old")||(active==="new"&&b.testament==="new")||(active==="fav"&&fav.has(b.id)))&&(!q||normalize(terms).includes(q));
  });
  list.replaceChildren();
  if(!q&&active==="all"){list.hidden=true;status.textContent="66 पुस्तकों में हिंदी, English, Romanized नाम या संख्या से खोजें।";return;}
  list.hidden=false;
  status.textContent=matches.length+" पुस्तकें मिलीं।";
  matches.slice(0,24).forEach(function(b){
   var row=document.createElement("div");row.className="uecf-reader-match";
   var choose=document.createElement("button");choose.type="button";choose.textContent=b.name+" · "+b.nameEn;choose.addEventListener("click",function(){bookSelect.value=b.id;bookSelect.dispatchEvent(new Event("change"));chapterSelect.value="1";});
   var star=document.createElement("button");star.type="button";star.className="fav-toggle";star.textContent=fav.has(b.id)?"★":"☆";star.setAttribute("aria-label",fav.has(b.id)?"पसंदीदा से हटाएँ":"पसंदीदा में जोड़ें");
   star.addEventListener("click",function(){var set=favorites();if(set.has(b.id))set.delete(b.id);else set.add(b.id);save(set);render();syncSelected();});
   row.append(choose,star);list.append(row);
  });
  if(!matches.length){var p=document.createElement("p");p.textContent="कोई पुस्तक नहीं मिली।";list.append(p);}
 }
 function syncSelected(){
  var b=getBook(bookSelect.value);var button=document.getElementById("readerFavoriteBook");if(!b||!button)return;
  var saved=favorites().has(b.id);button.textContent=saved?"★ पसंदीदा":"☆ पसंदीदा में जोड़ें";button.setAttribute("aria-pressed",String(saved));
 }
 search.addEventListener("input",render);
 document.querySelectorAll("[data-reader-testament]").forEach(function(btn){btn.addEventListener("click",function(){active=btn.dataset.readerTestament;document.querySelectorAll("[data-reader-testament]").forEach(function(x){x.setAttribute("aria-pressed",String(x===btn));});render();});});
 var favCurrent=document.getElementById("readerFavoriteBook");if(favCurrent)favCurrent.addEventListener("click",function(){var set=favorites(),id=bookSelect.value;if(set.has(id))set.delete(id);else set.add(id);save(set);syncSelected();render();});
 bookSelect.addEventListener("change",syncSelected);syncSelected();render();
}
function enhanceBooksDirectory(){
 var cards=[...document.querySelectorAll(".book[data-code]")];if(!cards.length)return;
 var key=FAV_KEY;
 function favorites(){var x=safeRead(key,[]);return new Set(Array.isArray(x)?x:[]);}
 function update(){
  var fav=favorites();
  cards.forEach(function(card){var b=card.querySelector("[data-book-fav]");if(!b)return;var yes=fav.has(card.dataset.code);b.textContent=yes?"★":"☆";b.setAttribute("aria-pressed",String(yes));b.setAttribute("aria-label",yes?"पसंदीदा से हटाएँ":"पसंदीदा में जोड़ें");});
 }
 document.addEventListener("click",function(e){var b=e.target.closest("[data-book-fav]");if(!b)return;e.preventDefault();var set=favorites(),id=b.dataset.bookFav;if(set.has(id))set.delete(id);else set.add(id);safeWrite(key,[...set]);update();var filter=document.querySelector('[data-filter="fav"]');if(filter&&filter.getAttribute("aria-pressed")==="true")filter.click();});
 update();
}
var AUDIO_SPEED_KEY="hindiBibleAudioSpeedV1";
var AUDIO_VOICE_KEY="hindiBibleAudioVoiceHiINV1";
function getAudioSpeed(){
 var saved=1;
 try{saved=Number(localStorage.getItem(AUDIO_SPEED_KEY)||"1");}catch(e){}
 return Number.isFinite(saved)?clamp(saved,.75,4):1;
}
function getHindiVoices(synth){
 var voices=[];
 try{voices=synth.getVoices()||[];}catch(e){}
 return voices.filter(function(voice){return /^hi(?:[-_]|$)/i.test(String(voice.lang||""));}).sort(function(a,b){
  var aIndia=/^hi[-_]IN$/i.test(a.lang||"")?0:1;
  var bIndia=/^hi[-_]IN$/i.test(b.lang||"")?0:1;
  if(aIndia!==bIndia)return aIndia-bIndia;
  var aPreferred=/(google.*hindi|hindi.*india|swara|microsoft.*hindi)/i.test(a.name||"")?0:1;
  var bPreferred=/(google.*hindi|hindi.*india|swara|microsoft.*hindi)/i.test(b.name||"")?0:1;
  return aPreferred-bPreferred;
 });
}
function audioVoiceKey(voice){
 return voice.voiceURI||String(voice.name||"")+"::"+String(voice.lang||"");
}
function getSelectedHindiVoice(synth){
 var voices=getHindiVoices(synth),saved="";
 try{saved=localStorage.getItem(AUDIO_VOICE_KEY)||"";}catch(e){}
 if(saved){
  var selected=voices.find(function(voice){return audioVoiceKey(voice)===saved;});
  if(selected)return selected;
 }
 return voices.find(function(voice){return /^hi[-_]IN$/i.test(voice.lang||"");})||voices[0]||null;
}
function setAudioVoiceStatus(status,voice){
 if(!status)return;
 if(!voice){
  status.textContent="इस डिवाइस पर Hindi voice अभी उपलब्ध नहीं है। Android में Text-to-speech settings से Hindi (India) आवाज़ डाउनलोड/सक्रिय करें।";
  return;
 }
 if(/^hi[-_]IN$/i.test(voice.lang||"")){
  status.textContent="भारतीय हिंदी आवाज़ सक्रिय: "+voice.name+" ("+voice.lang+")";
 }else{
  status.textContent="hi-IN आवाज़ नहीं मिली; उपलब्ध Hindi आवाज़ fallback में उपयोग हो रही है: "+voice.name+" ("+voice.lang+")";
 }
}
function addAudioSpeedControl(){
 var verses=document.querySelector(".verse-list");
 var synth=window.speechSynthesis;
 if(!verses||!synth||typeof synth.speak!=="function"||typeof synth.getVoices!=="function"||typeof window.SpeechSynthesisUtterance!=="function")return;
 if(document.querySelector("[data-hindi-audio-speed]"))return;
 var box=document.createElement("section");
 box.className="uecf-audio-speed";
 box.dataset.hindiAudioSpeed="";
 var speedLabel=document.createElement("label");
 speedLabel.htmlFor="hindiBibleAudioSpeed";
 speedLabel.textContent="ऑडियो गति";
 var speedInput=document.createElement("input");
 speedInput.type="range";
 speedInput.id="hindiBibleAudioSpeed";
 speedInput.min=".75";
 speedInput.max="4";
 speedInput.step=".25";
 speedInput.value=String(getAudioSpeed());
 speedInput.setAttribute("aria-label","ऑडियो पढ़ने की गति");
 var speedOutput=document.createElement("output");
 speedOutput.htmlFor=speedInput.id;
 speedOutput.value=Number(speedInput.value).toFixed(2).replace(/0+$/,"").replace(/\.$/,"")+"×";
 speedInput.addEventListener("input",function(){
  var speed=clamp(Number(speedInput.value)||1,.75,4);
  try{localStorage.setItem(AUDIO_SPEED_KEY,String(speed));}catch(e){}
  speedOutput.value=speed.toFixed(2).replace(/0+$/,"").replace(/\.$/,"")+"×";
 });

 var voiceLabel=document.createElement("label");
 voiceLabel.htmlFor="hindiBibleAudioVoice";
 voiceLabel.textContent="भारतीय हिंदी आवाज़";
 var voiceSelect=document.createElement("select");
 voiceSelect.id="hindiBibleAudioVoice";
 voiceSelect.setAttribute("aria-label","भारतीय हिंदी आवाज़ चुनें");
 var autoOption=document.createElement("option");
 autoOption.value="";
 autoOption.textContent="स्वतः — भारतीय हिंदी (hi-IN)";
 var voiceStatus=document.createElement("small");
 voiceStatus.className="uecf-audio-voice-status";
 var testVoiceButton=document.createElement("button");
 testVoiceButton.type="button";
 testVoiceButton.className="uecf-reader-trigger";
 testVoiceButton.textContent="आवाज़ जाँचें";
 testVoiceButton.addEventListener("click",function(){
  var sample=new window.SpeechSynthesisUtterance("नमस्कार। यह भारतीय हिंदी आवाज़ का परीक्षण है।");
  try{synth.cancel();synth.speak(sample);}catch(e){
   voiceStatus.textContent="आवाज़ परीक्षण उपलब्ध नहीं है। अपने डिवाइस की Text-to-speech settings जाँचें।";
  }
 });
 function refreshHindiVoices(){
  var voices=getHindiVoices(synth),saved="";
  try{saved=localStorage.getItem(AUDIO_VOICE_KEY)||"";}catch(e){}
  voiceSelect.replaceChildren(autoOption.cloneNode(true));
  voices.forEach(function(voice){
   var option=document.createElement("option");
   option.value=audioVoiceKey(voice);
   option.textContent=voice.name+" ("+voice.lang+")";
   voiceSelect.append(option);
  });
  voiceSelect.value=saved&&voices.some(function(voice){return audioVoiceKey(voice)===saved;})?saved:"";
  setAudioVoiceStatus(voiceStatus,getSelectedHindiVoice(synth));
 }
 voiceSelect.addEventListener("change",function(){
  try{
   if(voiceSelect.value)localStorage.setItem(AUDIO_VOICE_KEY,voiceSelect.value);
   else localStorage.removeItem(AUDIO_VOICE_KEY);
  }catch(e){}
  setAudioVoiceStatus(voiceStatus,getSelectedHindiVoice(synth));
 });
 var help=document.createElement("small");
 help.textContent="वाचन का locale भारतीय हिंदी (hi-IN) रहेगा। सूची में उपलब्ध भारतीय Hindi voices दिखती हैं; चुनी हुई आवाज़ इसी ब्राउज़र में सेव होगी।";
 box.append(speedLabel,speedInput,speedOutput,voiceLabel,voiceSelect,testVoiceButton,help,voiceStatus);
 var host=document.querySelector(".reader-tools,.actions,.tools");
 if(host)host.append(box);
 else verses.parentNode.insertBefore(box,verses);

 refreshHindiVoices();
 if(typeof synth.addEventListener==="function")synth.addEventListener("voiceschanged",refreshHindiVoices);
 if(!synth.__hindiBibleIndianHindiPatched){
  var originalSpeak=synth.speak;
  try{
   synth.speak=function(utterance){
    try{
     if(utterance&&typeof utterance==="object"){
      utterance.lang="hi-IN";
      utterance.rate=getAudioSpeed();
      utterance.voice=getSelectedHindiVoice(synth);
     }
    }catch(e){}
    return originalSpeak.call(synth,utterance);
   };
   Object.defineProperty(synth,"__hindiBibleIndianHindiPatched",{value:true,configurable:false});
  }catch(e){}
 }
}
function init(){
 applyPrefs();ensureSettings();addChapterNavigation();addSearchScopes();addVerseActionSheet();addKeyboardNavigation();addReaderFavoritesOnQuick();enhanceBooksDirectory();addVerseBackup();applyVerseHighlights();addMobileSwipe();addParallelReaderLink();addAudioSpeedControl();
}
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",init);else init();
})();
"""
def write_file(path, content):
    f = ROOT / path
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(content, encoding="utf-8")

def add_assets():
    write_file("assets/uecf-reader.css", PREF_CSS)
    write_file("assets/uecf-reader.js", PREF_JS)

def add_common_assets(html):
    link = '<link rel="stylesheet" href="/assets/uecf-reader.css">'
    script = '<script src="/assets/uecf-reader.js" defer></script>'
    if link not in html:
        if "</head>" not in html:
            raise SystemExit("Reader page head closing tag missing.")
        html = html.replace("</head>", link + "</head>", 1)
    if script not in html:
        if "</body>" not in html:
            raise SystemExit("Reader page body closing tag missing.")
        html = html.replace("</body>", script + "</body>", 1)
    return html

def add_meta_script(html):
    script = "<script>window.HINDI_BIBLE_BOOK_META=" + META_JSON + ";</script>"
    if "window.HINDI_BIBLE_BOOK_META" not in html:
        html = html.replace("</body>", script + "</body>", 1)
    return html

def add_book_favorites(html):
    pattern = re.compile(r'(<article class="book" data-testament="([^"]+)" data-search="([^"]+)">)([\s\S]*?</article>)')
    count = 0
    def transform(match):
        nonlocal count
        header, testament, search, body = match.groups()
        href = re.search(r'href="/bible/(\d{2})/1\.html"', body)
        if not href:
            return match.group(0)
        code = href.group(1)
        item = BY_CODE.get(code)
        if not item:
            return match.group(0)
        aliases = " ".join([search, item["name"], item["nameEn"], item["roman"], item["abbr"], item["id"], str(int(item["id"]))])
        alias_attr = escape(aliases, quote=True)
        if "data-code=" in header:
            header = re.sub(r'data-search="[^"]*"', 'data-search="' + alias_attr + '"', header)
        else:
            header = header.replace('data-search="' + search + '"', 'data-code="' + code + '" data-search="' + alias_attr + '"')
        if 'class="book-title"' not in body:
            body = re.sub(
                r'(<div class="book-heading">)\s*(<h2>[^<]*</h2>)',
                lambda m: m.group(1) + '<div class="book-title">' + m.group(2) +
                    '<small class="book-en" lang="en">' + escape(item["nameEn"]) + '</small></div>',
                body,
                count=1
            )
        if "data-book-fav" not in body:
            body = re.sub(
                r'(<div class="book-heading">[\s\S]*?<span>[^<]*</span>)',
                r'\1<button class="uecf-book-fav" type="button" data-book-fav="' + code + '" aria-label="पसंदीदा में जोड़ें" aria-pressed="false" title="पसंदीदा में जोड़ें">☆</button>',
                body,
                count=1
            )
        count += 1
        return header + body
    html = pattern.sub(transform, html)
    if count != 66:
        raise SystemExit("Book favorites/aliases patched " + str(count) + " of 66 cards.")
    if 'data-filter="fav"' not in html:
        marker = '<button type="button" data-filter="new" aria-pressed="false">नया नियम</button>'
        if marker not in html:
            raise SystemExit("Book directory filter insertion point missing.")
        html = html.replace(marker, marker + '<button type="button" data-filter="fav" aria-pressed="false">★ पसंदीदा</button>', 1)
    html = html.replace('placeholder="पुस्तक का नाम खोजें…"', 'placeholder="हिंदी, English, Romanized या पुस्तक संख्या खोजें…"')
    html = html.replace('aria-label="पुस्तक का नाम खोजें"', 'aria-label="हिंदी, English, Romanized या संख्या से पुस्तक खोजें"')
    old = '''let testament="all";
 const update=()=>{'''
    new = '''const favouriteKey="hindiBibleFavoriteBooksV1";
 const getFavorites=()=>{try{return new Set(JSON.parse(localStorage.getItem(favouriteKey)||"[]"));}catch(e){return new Set();}};
 let testament="all";
 const update=()=>{'''
    html = html.replace(old, new, 1)
    html = html.replace(
        'const okTestament=testament==="all"||card.dataset.testament===testament;',
        'const fav=getFavorites().has(card.dataset.code); const okTestament=testament==="all"||(testament==="fav"?fav:card.dataset.testament===testament);',
        1
    )
    add_script = '''input.addEventListener("input",update);
 document.getElementById("print").addEventListener("click",()=>window.print());'''
    new_script = '''input.addEventListener("input",update);
 document.getElementById("print").addEventListener("click",()=>window.print());'''
    if add_script not in html:
        raise SystemExit("Book directory script extension point missing.")
    html = html.replace(add_script, new_script, 1)
    return html

def add_quick_reader(html):
    marker = '<h2 id="select-title">पुस्तक और अध्याय चुनें</h2>'
    controls = '''<h2 id="select-title">पुस्तक और अध्याय चुनें</h2>
<div class="uecf-reader-book-tools">
<label for="readerBookSearch">पुस्तक खोजें — हिंदी, English, Romanized या संख्या</label>
<input id="readerBookSearch" type="search" placeholder="उदाहरण: John, Yuhanna, यूहन्ना, 43" autocomplete="off">
<div class="uecf-reader-tabs" role="group" aria-label="पुस्तक फ़िल्टर">
<button type="button" data-reader-testament="all" aria-pressed="true">सभी</button>
<button type="button" data-reader-testament="old" aria-pressed="false">पुराना नियम</button>
<button type="button" data-reader-testament="new" aria-pressed="false">नया नियम</button>
<button type="button" data-reader-testament="fav" aria-pressed="false">★ पसंदीदा</button>
</div>
<button type="button" class="secondary" id="readerFavoriteBook">☆ पसंदीदा में जोड़ें</button>
<p id="readerBookStatus" class="muted" role="status" aria-live="polite">66 पुस्तकों में नाम या संख्या से खोजें।</p>
<div class="uecf-reader-matches" id="readerBookMatches" hidden></div>
</div>'''
    if 'id="readerBookSearch"' not in html:
        if marker not in html:
            raise SystemExit("Quick Reader book selector marker missing.")
        html = html.replace(marker, controls, 1)
    old_next = '<button type="button" class="secondary" id="next">अगला अध्याय →</button>'
    new_next = old_next + '<button type="button" class="secondary" id="firstChapterChoice">« पहला अध्याय</button><button type="button" class="secondary" id="lastChapterChoice">अंतिम अध्याय »</button>'
    if 'id="firstChapterChoice"' not in html:
        if old_next not in html:
            raise SystemExit("Quick Reader next control missing.")
        html = html.replace(old_next, new_next, 1)
    html = re.sub(
        r'<option value="(\d{2})">([^<]*)</option>',
        lambda m: '<option value="' + m.group(1) + '">' + m.group(2).split(" — ")[0] + " · " + BY_CODE[m.group(1)]["nameEn"] + " — " + m.group(2).split(" — ")[-1] + '</option>',
        html
    )
    marker2 = 'document.getElementById("next").addEventListener("click",()=>move(1));'
    extra = marker2 + '''
 document.getElementById("firstChapterChoice").addEventListener("click",()=>{chapterSelect.value="1";status.textContent="पहला अध्याय चुना गया है।";});
 document.getElementById("lastChapterChoice").addEventListener("click",()=>{chapterSelect.value=String(books[indexByCode[bookSelect.value]].chapters);status.textContent="अंतिम अध्याय चुना गया है।";});
'''
    if 'id="firstChapterChoice"' in html and 'lastChapterChoice' not in html[html.index("</script>")-1200:html.index("</script>")]:
        if marker2 not in html:
            raise SystemExit("Quick Reader navigation script marker missing.")
        html = html.replace(marker2, extra, 1)
    return html

def add_chapter_page(path, html):
    rel = path.relative_to(ROOT).as_posix()
    m = re.fullmatch(r"bible/(\d{2})/(\d+)\.html", rel)
    if not m:
        return html
    code, chapter = m.group(1), int(m.group(2))
    book = BY_CODE.get(code)
    if not book or chapter < 1 or chapter > book["chapters"]:
        raise SystemExit("Invalid chapter page path " + rel)
    html = add_common_assets(html)
    # Keep a single semantic H1 per chapter page; the book name is the main title.
    html, _ = re.subn(r'<h1([^>]*data-chapter-label[^>]*)>([\s\S]*?)</h1>', r'<h2\1>\2</h2>', html, count=1)
    if "data-reader-book=" not in html:
        html = re.sub(
            r'<body([^>]*)>',
            r'<body\1 data-reader-book="' + code + '" data-reader-chapter="' + str(chapter) + '">',
            html,
            count=1
        )
    if "data-open-reader-settings" not in html:
        # Add the preferences control next to the existing chapter print control.
        html, n = re.subn(
            r'(<button[^>]*data-print[^>]*>[\s\S]*?</button>)',
            r'\1<button class="uecf-reader-trigger" type="button" data-open-reader-settings>पठन सेटिंग ⚙</button>',
            html,
            count=1
        )
        if n != 1:
            raise SystemExit("Chapter toolbar print control not found in " + rel)
    # Give chapter searches the UECF-like all/book/chapter scope selector.
    form = re.search(r'(<form[^>]*data-search-form[^>]*>)([\s\S]*?)(</form>)', html)
    if form and "data-reader-search-scope" not in form.group(2):
        select = (
            '<select class="uecf-search-scope" data-reader-search-scope aria-label="खोज का क्षेत्र">'
            '<option value="all">पूरी बाइबिल</option>'
            '<option value="book">इस पुस्तक में</option>'
            '<option value="chapter">इस अध्याय में</option>'
            '</select>'
        )
        html = html[:form.start(3)] + select + html[form.start(3):]
    # Existing chapter HTML already exposes window.BIBLE_BOOKS; avoid duplicating
    # a full 66-book JSON blob on each of the 1,189 chapter pages.
    return html

def add_advanced_search_filters():
    page = ROOT / "search" / "index.html"
    js_path = ROOT / "assets" / "site.js"
    if not page.exists() or not js_path.exists():
        raise SystemExit("Advanced search page or site.js is missing.")
    html = page.read_text(encoding="utf-8")
    js = js_path.read_text(encoding="utf-8")
    if 'name="group"' not in html:
        marker = '</select></label><button type="submit">खोजें</button></form>'
        if marker not in html:
            raise SystemExit("Advanced-search filter insertion point missing.")
        fields = '''</select></label>
<label>पुस्तक-समूह<select name="group">
<option value="all">सभी समूह</option>
<option value="gospels">सुसमाचार (Gospels)</option>
<option value="pauline">पौलुस के पत्र (Pauline)</option>
<option value="prophets">भविष्यद्वक्ता (Prophets)</option>
<option value="pentateuch">व्यवस्था की पाँच पुस्तकें (Pentateuch)</option>
<option value="poetry">काव्य और ज्ञान (Poetry)</option>
<option value="historical">ऐतिहासिक पुस्तकें (Historical)</option>
<option value="general_epistles">सामान्य पत्र (General Epistles)</option>
</select></label>
<label>अध्याय<select name="chapter" disabled><option value="all">पहले पुस्तक चुनें</option></select></label>
<button type="submit">खोजें</button></form>'''
        html = html.replace(marker, fields, 1)
    if 'id="uecf-search-filter-script"' not in html:
        script = r'''<script id="uecf-search-filter-script">
(()=> {
 const form=document.querySelector('[data-advanced-search]');if(!form)return;
 const book=form.elements.book,chapter=form.elements.chapter;
 const books=window.BIBLE_BOOKS||[];
 function fill(){
  const item=books.find(x=>x.id===book.value);
  const prior=chapter.value;
  chapter.replaceChildren();
  const all=document.createElement('option');all.value='all';all.textContent=item?'सभी अध्याय':'पहले पुस्तक चुनें';chapter.append(all);
  if(!item){chapter.disabled=true;return;}
  for(let n=1;n<=item.chapters;n++){const o=document.createElement('option');o.value=String(n);o.textContent='अध्याय '+n;chapter.append(o);}
  chapter.disabled=false;
  if(prior!=='all'&&Number(prior)<=item.chapters)chapter.value=prior;
 }
 book.addEventListener('change',fill);fill();
})();
</script>'''
        html = html.replace("</body>", script + "</body>", 1)
    old = "const bookFilter=form.elements.book.value,testament=form.elements.testament.value;const books=new Map((window.BIBLE_BOOKS||[]).map(b=>[b.id,b]));"
    new = """const bookFilter=form.elements.book.value,testament=form.elements.testament.value,chapterFilter=form.elements.chapter?.value||'all',groupFilter=form.elements.group?.value||'all';const books=new Map((window.BIBLE_BOOKS||[]).map(b=>[b.id,b]));const groupBooks={gospels:['40','41','42','43'],pauline:['45','46','47','48','49','50','51','52','53','54','55','56','57'],prophets:['23','24','25','26','27','28','29','30','31','32','33','34','35','36','37','38','39'],pentateuch:['01','02','03','04','05'],poetry:['18','19','20','21','22'],historical:['06','07','08','09','10','11','12','13','14','15','16','17','44'],general_epistles:['58','59','60','61','62','63','64','65']};"""
    if old in js:
        js = js.replace(old, new, 1)
    elif "groupBooks[groupFilter]" not in js:
        raise SystemExit("Advanced-search filter initialization point missing.")
    old_filter = "if(bookFilter!=='all'&&id!==bookFilter)continue;if(testament!=='all'&&b?.testament!==testament)continue;"
    new_filter = "if(bookFilter!=='all'&&id!==bookFilter)continue;if(testament!=='all'&&b?.testament!==testament)continue;if(chapterFilter!=='all'&&String(ch)!==chapterFilter)continue;if(groupFilter!=='all'&&!(groupBooks[groupFilter]||[]).includes(id))continue;"
    if old_filter in js:
        js = js.replace(old_filter, new_filter, 1)
    elif "groupBooks[groupFilter]" not in js:
        raise SystemExit("Advanced-search row filter point missing.")
    page.write_text(html, encoding="utf-8")
    js_path.write_text(js, encoding="utf-8")

def add_telugu_resources():
    page = ROOT / "languages" / "index.html"
    if not page.exists():
        raise SystemExit("Language directory missing.")
    html = page.read_text(encoding="utf-8")
    additions = [
        ('https://www.uecf.net/bible/', 'Telugu Bible (BSI)', 'तेलुगु बाइबिल का बाहरी पठन संसाधन; पाठ मूल प्रदाता पर खुलता है।'),
        ('https://www.uecf.net/wbtc/', 'Telugu Bible (WBTC)', 'तेलुगु WBTC संस्करण का बाहरी पठन संसाधन।')
    ]
    for url, title, description in additions:
        if url in html:
            continue
        card = '<a class="link-card" href="' + url + '" target="_blank" rel="noopener noreferrer"><strong>' + title + '</strong><span>' + description + '</span></a>'
        marker = '</div></section>'
        idx = html.find(marker)
        if idx < 0:
            raise SystemExit("Language directory card grid closing marker missing.")
        html = html[:idx] + card + html[idx:]
    page.write_text(html, encoding="utf-8")

def main():
    add_assets()
    add_advanced_search_filters()
    add_telugu_resources()
    # Books directory: broaden search and add browser-local favourite filters.
    books_page = ROOT / "books" / "index.html"
    if not books_page.exists():
        raise SystemExit("Books directory missing.")
    books_text = books_page.read_text(encoding="utf-8")
    books_text = add_common_assets(books_text)
    books_text = add_book_favorites(books_text)
    books_text = add_meta_script(books_text)
    books_page.write_text(books_text, encoding="utf-8")

    # Quick Reader: add English/Romanized lookup, testament and favorites filters.
    quick_page = ROOT / "reader" / "index.html"
    if not quick_page.exists():
        raise SystemExit("Quick Reader missing.")
    quick_text = quick_page.read_text(encoding="utf-8")
    quick_text = add_common_assets(quick_text)
    quick_text = add_quick_reader(quick_text)
    quick_text = add_meta_script(quick_text)
    quick_page.write_text(quick_text, encoding="utf-8")

    # Add persistent controls to all chapter pages; never edit Bible verse text.
    pages = sorted(
        page for page in (ROOT / "bible").glob("[0-9][0-9]/*.html")
        if re.fullmatch(r"\d{2}/\d+\.html", page.relative_to(ROOT / "bible").as_posix())
    )
    patched = 0
    for page in pages:
        html = page.read_text(encoding="utf-8")
        updated = add_chapter_page(page, html)
        if updated != html:
            page.write_text(updated, encoding="utf-8")
            patched += 1
    if len(pages) != 1189 or patched != 1189:
        raise SystemExit("Expected to enhance all 1,189 chapter pages; found " + str(len(pages)) + " pages and patched " + str(patched))

    # Ensure all reader tools point to the same original local Bible chapter corpus.
    if not (ROOT / "data" / "search-index.json").exists():
        raise SystemExit("Bible search index missing; cannot support scoped search.")
    if not (ROOT / "data" / "books.json").exists():
        raise SystemExit("Book catalogue missing.")
    print("UECF-inspired Hindi Bible reader enhancements generated: four themes, persistent width/spacing/density, keyboard shortcuts, first/previous/next/last chapter navigation, chapter picker, verse action sheet with local notes/highlights, JSON backup/restore, mobile swipe chapter navigation, local-only chapter reading and device Hindi text-to-speech, scoped Bible search, English/Romanized book lookup and local book favorites; 66-book metadata and all 1,189 chapter pages validated without changing Bible text.")

main()

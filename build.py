#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 utility-hub 的全部静态页面。改工具内容后运行: python3 build.py"""
import json, os, html as htmllib

BASE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://nerkeler.github.io/utility-hub"

TEMPLATE = r'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{canonical}">
<link rel="stylesheet" href="{css_rel}">
<script type="application/ld+json">{jsonld}</script>
</head>
<body>
<header class="site-header">
  <div class="container header-inner">
    <a href="{index_rel}" class="logo"><span class="logo-mark">工</span>实用工具箱</a>
    <span class="header-links"><a href="{index_rel}" class="back-link">工具列表</a><a href="{res_rel}" class="back-link">投资资源库</a><a href="{art_rel}" class="back-link">投资指南</a><a href="{en_rel}" class="back-link lang-switch" title="English version">EN</a></span>
  </div>
</header>
<main class="container">
  <nav class="breadcrumb"><a href="{index_rel}">首页</a><span>/</span><span>{name}</span></nav>
  <article>
    <div class="article-head">
      <h1>{h1}</h1>
      <p class="lead">{lead}</p>
    </div>
    <div class="tool-panel">{app_html}</div>
    <section class="content-block">
      <h2>什么是{name}？</h2>
      <p>{intro}</p>
    </section>
    <section class="content-block">
      <h2>如何使用{name}</h2>
      <ol class="steps">{steps}</ol>
    </section>
    <section class="content-block">
      <h2>常见问题</h2>
      <div class="faq">{faq}</div>
    </section>
    <section class="content-block">
      <h2>你可能还需要的工具</h2>
      <div class="related">{related}</div>
    </section>
  </article>
</main>
<footer class="site-footer">实用工具箱 · 全部工具在浏览器本地运行，数据不上传服务器</footer>
<script>{app_js}</script>
</body>
</html>
'''

TOOLS = []

def add(**kw):
    TOOLS.append(kw)

add(
  id="json", name="JSON 格式化", icon="{ }", color="#3370ff",
  title="JSON 格式化工具 - 在线美化压缩校验排序",
  description="免费在线 JSON 格式化工具，一键美化、压缩、校验 JSON，支持按键名排序。纯浏览器本地处理，数据不上传。",
  h1="JSON 格式化与校验", lead="粘贴 JSON 即可美化、压缩、校验。全部在浏览器本地完成，不上传数据。",
  intro="JSON（JavaScript Object Notation）是一种轻量级的数据交换格式，广泛用于接口返回、配置文件和数据存储。JSON 格式化工具能把压缩成一行的 JSON 按缩进展开，方便阅读和调试；同时能快速发现括号缺失、引号不匹配等语法错误。",
  steps=["把 JSON 文本粘贴到输入框，或直接从编辑器复制过来。", "点击「格式化」缩进排版，或「压缩」去掉所有空白变成一行。", "如有语法错误，下方会显示具体位置；确认无误后点「复制结果」。"],
  faq=[("格式化会改变数据内容吗？", "不会。格式化只调整空白和缩进，不改变任何键和值。勾选按键名排序会改变键的顺序，但数据本身完全一致。"),
       ("为什么提示 JSON 格式错误？", "常见原因有：多写或少写了逗号、引号用了中文引号、注释不是合法 JSON、末尾多余逗号。错误信息会指出大致位置。"),
       ("支持很大的 JSON 文件吗？", "支持。处理在浏览器本地进行，不受服务端上传限制，但超大文件（数十 MB）可能让浏览器短暂无响应。")],
  app_html=r'''
<label class="field-label">输入 JSON</label>
<textarea id="in" placeholder='例如：{"name":"张三","age":18,"skills":["Python","Go"]}' spellcheck="false"></textarea>
<div class="row">
  <button class="btn" onclick="doFormat()">格式化</button>
  <button class="btn btn-secondary" onclick="doMin()">压缩</button>
  <label class="hint"><input type="checkbox" id="sort"> 按键名排序</label>
</div>
<div id="msg" class="msg"></div>
<div class="row-between" style="margin-top:16px;">
  <label class="field-label" style="margin:0">输出结果</label>
  <button class="btn btn-secondary" onclick="copyOut()">复制结果</button>
</div>
<textarea id="out" readonly placeholder="结果将显示在这里" spellcheck="false"></textarea>
<div class="stat" id="stat"></div>''',
  app_js=r'''
const $=id=>document.getElementById(id);
function say(t,c){$("msg").textContent=t;$("msg").className="msg"+(c?" "+c:"");}
function sortDeep(o){if(Array.isArray(o))return o.map(sortDeep);
  if(o&&typeof o==="object"){const r={};Object.keys(o).sort().forEach(k=>r[k]=sortDeep(o[k]));return r;}return o;}
function parse(){const raw=$("in").value.trim();if(!raw){say("请先输入 JSON","error");return null;}
  try{let d=JSON.parse(raw);if($("sort").checked)d=sortDeep(d);return d;}
  catch(e){say("JSON 格式错误："+e.message,"error");return null;}}
function doFormat(){const d=parse();if(d===null)return;$("out").value=JSON.stringify(d,null,2);say("格式化成功","success");stat();}
function doMin(){const d=parse();if(d===null)return;$("out").value=JSON.stringify(d);say("压缩成功","success");stat();}
function stat(){$("stat").textContent="输入 "+$("in").value.length+" 字符 · 输出 "+$("out").value.length+" 字符";}
function copyOut(){if(!$("out").value){say("没有可复制的内容","error");return;}
  navigator.clipboard.writeText($("out").value).then(()=>say("已复制","success"),()=>{$("out").select();document.execCommand("copy");say("已复制","success");});}'''
)

add(
  id="timestamp", name="时间戳转换", icon="⏱", color="#00b42a",
  title="Unix 时间戳转换工具 - 时间戳与日期互转",
  description="免费在线 Unix 时间戳转换工具，时间戳转日期、日期转时间戳，支持秒级和毫秒级，可选 UTC 或北京时间。",
  h1="Unix 时间戳转换", lead="时间戳与日期双向转换，支持秒/毫秒、UTC/北京时间。",
  intro="Unix 时间戳是指从 1970 年 1 月 1 日 00:00:00 UTC 起经过的秒数或毫秒数，被广泛用于服务器日志、数据库记录前后端接口。秒级时间戳是 10 位数字，毫秒级是 13 位数字，转换时注意区分，否则会得到错误日期。",
  steps=["时间戳转日期：输入 10 位秒级或 13 位毫秒级数字，点「转换」。", "日期转时间戳：输入 2024-01-01 00:00:00 格式的日期，点「转换」。", "按需要勾选 UTC 模式；默认按北京时间（UTC+8）显示和计算。"],
  faq=[("时间戳是 10 位还是 13 位？", "10 位是秒级，13 位是毫秒级。本工具会自动判断：绝对值小于 1e11 的按秒处理，否则按毫秒处理。"),
       ("为什么显示的时间和预期差 8 小时？", "通常是时区问题。北京时间比 UTC 快 8 小时，勾选或取消勾选 UTC 模式即可得到正确结果。"),
       ("支持负数时间戳吗？", "支持。负数表示 1970 年之前的日期，但部分浏览器对很早的日期支持有限。")],
  app_html=r'''
<p class="panel-desc">当前时间戳（秒）：<strong id="nowSec"></strong>　毫秒：<strong id="nowMs"></strong></p>
<div class="two-col" id="convGrid">
  <div>
    <label class="field-label">时间戳 → 日期</label>
    <input type="text" id="ts" placeholder="1700000000 或 1700000000000">
    <div class="row"><button class="btn" onclick="tsToDate()">转换</button><button class="btn btn-secondary" onclick="fillNow()">填入当前</button></div>
    <div id="tsMsg" class="msg"></div>
  </div>
  <div>
    <label class="field-label">日期 → 时间戳</label>
    <input type="text" id="dt" placeholder="2024-01-01 00:00:00">
    <div class="row"><button class="btn" onclick="dateToTs()">转换</button><button class="btn btn-secondary" onclick="fillDateNow()">填入当前</button></div>
    <div id="dateMsg" class="msg"></div>
  </div>
</div>
<div style="margin-top:12px"><label class="hint"><input type="checkbox" id="utc"> 使用 UTC 时区（默认北京时间 UTC+8）</label></div>''',
  app_js=r'''
const $=id=>document.getElementById(id);
function pad(n){return String(n).padStart(2,"0");}
function fmt(ms,off){const d=new Date(ms+off*3600000);
  return d.getUTCFullYear()+"-"+pad(d.getUTCMonth()+1)+"-"+pad(d.getUTCDate())+" "+pad(d.getUTCHours())+":"+pad(d.getUTCMinutes())+":"+pad(d.getUTCSeconds());}
function tick(){const n=Date.now();$("nowSec").textContent=Math.floor(n/1000);$("nowMs").textContent=n;}
tick();setInterval(tick,1000);
function fillNow(){$("ts").value=Date.now();tsToDate();}
function fillDateNow(){$("dt").value=fmt(Date.now(),8);dateToTs();}
function tsToDate(){const raw=$("ts").value.trim(),m=$("tsMsg");
  if(!/^-?\d+$/.test(raw)){m.textContent="请输入纯数字时间戳";m.className="msg error";return;}
  let n=Number(raw);if(Math.abs(n)<1e11)n*=1000;
  if(isNaN(new Date(n).getTime())){m.textContent="时间戳无效";m.className="msg error";return;}
  const utc=$("utc").checked;m.textContent="→ "+fmt(n,utc?0:8)+"（"+(utc?"UTC":"UTC+8")+"）";m.className="msg success";}
function dateToTs(){const raw=$("dt").value.trim(),m=$("dateMsg");
  const mt=raw.match(/^(\d{4})-(\d{1,2})-(\d{1,2})(?:[ T](\d{1,2}):(\d{1,2})(?::(\d{1,2}))?)?$/);
  if(!mt){m.textContent="无法识别，试试 2024-01-01 00:00:00";m.className="msg error";return;}
  const y=+mt[1],mo=+mt[2],d=+mt[3],hh=+(mt[4]||0),mi=+(mt[5]||0),s=+(mt[6]||0);
  let ms=Date.UTC(y,mo-1,d,hh,mi,s);if(!$("utc").checked)ms-=8*3600000;
  m.textContent="秒："+Math.floor(ms/1000)+"　毫秒："+ms;m.className="msg success";}'''
)

add(
  id="image", name="图片压缩", icon="▣", color="#ff7d00",
  title="图片压缩工具 - 在线减小 JPG PNG WEBP 图片体积",
  description="免费在线图片压缩工具，本地调整质量压缩 JPG、PNG、WEBP 图片，减小文件体积，图片不上传服务器。",
  h1="图片压缩", lead="本地压缩图片，可调质量和输出格式，图片不会上传到服务器。",
  intro="图片压缩是在尽量保留画质的前提下减小图片文件体积的过程。JPG 适合照片，通过有损压缩大幅减小体积；PNG 适合图标和透明背景，无损压缩；WEBP 是更现代的格式，同等质量下体积更小。压缩质量越低，文件越小，但画质损失越明显。",
  steps=["点击「选择图片」，从本地选择一张 JPG、PNG 或 WEBP 图片。", "拖动质量滑块（0.1 到 1），在输出格式里选择合适的格式。", "点「压缩」，查看压缩前后大小和预览，满意后点「下载压缩图片」。"],
  faq=[("图片会上传到服务器吗？", "不会。整个压缩过程通过浏览器 Canvas 在本地完成，你的图片不会离开设备。"),
       ("压缩后反而变大了怎么办？", "PNG 图片在质量较高时可能出现这种情况。可以换用 WEBP 格式或降低质量；本工具会显示压缩前后对比，方便你选择。"),
       ("透明背景会保留吗？", "选择 PNG 或 WEBP 格式可保留透明背景；JPG 不支持透明，透明区域会填充为白色。")],
  app_html=r'''
<label class="field-label">选择图片</label>
<input type="file" id="file" accept="image/*">
<div class="row" style="margin-top:20px">
  <label class="hint" for="quality">压缩质量：<strong id="qualityVal">0.8</strong></label>
  <input type="range" id="quality" min="0.1" max="1" step="0.05" value="0.8" style="flex:1;min-width:160px">
</div>
<div class="row">
  <label class="hint" for="format">输出格式：</label>
  <select id="format" style="width:auto">
    <option value="image/jpeg">JPG</option><option value="image/webp">WEBP</option>
    <option value="image/png">PNG</option><option value="original">保持原格式</option>
  </select>
</div>
<div class="row"><button class="btn" id="compressBtn" onclick="compress()" disabled>压缩</button></div>
<div id="msg" class="msg"></div>
<div id="result" style="display:none;margin-top:24px;border-top:1px solid var(--border);padding-top:20px">
  <h2 style="font-size:15px;margin:0 0 12px">压缩结果</h2>
  <div id="stat" class="stat" style="margin-bottom:16px"></div>
  <img id="preview" style="max-width:100%;max-height:360px;border-radius:8px;border:1px solid var(--border)">
  <div class="row" style="margin-top:16px"><button class="btn" onclick="download()">下载压缩图片</button></div>
</div>''',
  app_js=r'''
const $=id=>document.getElementById(id);
let currentFile=null,resultUrl=null,resultName="";
$("file").addEventListener("change",e=>{currentFile=e.target.files[0]||null;
  $("compressBtn").disabled=!currentFile;$("msg").textContent="";
  if(currentFile)$("msg").textContent="已选择："+currentFile.name+"（"+fmtSize(currentFile.size)+"）";});
$("quality").addEventListener("input",e=>$("qualityVal").textContent=e.target.value);
function fmtSize(b){return b<1024?b+" B":b<1048576?(b/1024).toFixed(1)+" KB":(b/1048576).toFixed(2)+" MB";}
function compress(){if(!currentFile)return;const msg=$("msg");
  const quality=parseFloat($("quality").value),fmtSel=$("format").value;
  const mime=fmtSel==="original"?currentFile.type:fmtSel;
  const reader=new FileReader();
  reader.onload=e=>{const img=new Image();
    img.onload=()=>{const canvas=document.createElement("canvas");
      canvas.width=img.width;canvas.height=img.height;const ctx=canvas.getContext("2d");
      if(mime==="image/jpeg"||mime==="image/webp"){ctx.fillStyle="#fff";ctx.fillRect(0,0,canvas.width,canvas.height);}
      ctx.drawImage(img,0,0);
      canvas.toBlob(blob=>{if(!blob){msg.textContent="压缩失败";msg.className="msg error";return;}
        if(resultUrl)URL.revokeObjectURL(resultUrl);resultUrl=URL.createObjectURL(blob);
        const ext=mime.split("/")[1].replace("jpeg","jpg");
        resultName=currentFile.name.replace(/\.[^.]+$/,"")+"-compressed."+ext;
        $("preview").src=resultUrl;
        $("stat").textContent="原图 "+fmtSize(currentFile.size)+" → 压缩后 "+fmtSize(blob.size)+"　节省 "+Math.max(0,(1-blob.size/currentFile.size)*100).toFixed(1)+"%";
        $("result").style.display="block";msg.textContent="压缩完成";msg.className="msg success";
      },mime,quality);};
    img.onerror=()=>{msg.textContent="图片读取失败";msg.className="msg error";};
    img.src=e.target.result;};
  reader.readAsDataURL(currentFile);}
function download(){if(!resultUrl)return;const a=document.createElement("a");a.href=resultUrl;a.download=resultName;document.body.appendChild(a);a.click();document.body.removeChild(a);}'''
)

add(
  id="base64", name="Base64 编码", icon="64", color="#722ed1",
  title="Base64 编码解码工具 - 文本与中文 UTF-8 互转",
  description="免费在线 Base64 编码解码工具，文本与 Base64 相互转换，完美支持中文和 UTF-8，本地处理不上传。",
  h1="Base64 编码与解码", lead="文本与 Base64 相互转换，支持中文，本地处理。",
  intro="Base64 是一种把二进制数据转换成文本的编码方式，常用于在只支持文本的环境中传输数据，例如邮件附件、URL 参数、接口认证头。标准的 Base64 只能表示 ASCII 字符，因此中文需要先用 UTF-8 编码成字节再转换，否则会乱码。本工具已处理好这一步。",
  steps=["要编码：在左侧「文本」框输入内容，点「编码 → Base64」，右侧得到结果。", "要解码：在右侧「Base64」框粘贴内容，点「解码 ← Base64」，左侧显示原文。", "点「复制」或「交换」快速处理；中文内容也能正确往返。"],
  faq=[("为什么中文编码后是一串看不懂的字符？", "这是正常的。中文经过 UTF-8 编码成多个字节，再转成 Base64 就变成 ASCII 字符串，解码时会还原成原文。"),
       ("Base64 是加密吗？", "不是。Base64 只是编码，任何人都能解码，不能用来保护隐私。真正加密请用 AES 等算法。"),
       ("解码失败是什么原因？", "常见原因是 Base64 字符串不完整、含非法字符或被截断。请确认复制完整。")],
  app_html=r'''
<div class="row">
  <button class="btn" onclick="encode()">编码 → Base64</button>
  <button class="btn btn-secondary" onclick="decode()">解码 ← Base64</button>
  <button class="btn btn-secondary" onclick="swap()">⇄ 交换</button>
  <button class="btn btn-secondary" onclick="clearAll()">清空</button>
</div>
<div class="two-col">
  <div><label class="field-label">文本</label><textarea id="text" placeholder="输入要编码的文本，或在此查看解码结果" spellcheck="false"></textarea></div>
  <div><div class="row-between"><label class="field-label">Base64</label><button class="btn btn-secondary" onclick="copyB64()" style="padding:4px 10px;font-size:12px">复制</button></div>
  <textarea id="b64" placeholder="输入 Base64，或在此查看编码结果" spellcheck="false"></textarea></div>
</div>
<div id="msg" class="msg"></div>''',
  app_js=r'''
const $=id=>document.getElementById(id);
function say(t,c){$("msg").textContent=t;$("msg").className="msg"+(c?" "+c:"");}
function encode(){try{const bytes=new TextEncoder().encode($("text").value);
  let bin="";bytes.forEach(b=>bin+=String.fromCharCode(b));$("b64").value=btoa(bin);say("编码成功","success");}
  catch(e){say("编码失败："+e.message,"error");}}
function decode(){const raw=$("b64").value.trim();if(!raw){say("请输入 Base64 内容","error");return;}
  try{const bin=atob(raw);const bytes=Uint8Array.from(bin,c=>c.charCodeAt(0));
    $("text").value=new TextDecoder().decode(bytes);say("解码成功","success");}
  catch(e){say("解码失败：Base64 格式无效","error");}}
function swap(){const t=$("text").value;$("text").value=$("b64").value;$("b64").value=t;say("已交换","success");}
function clearAll(){$("text").value="";$("b64").value="";say("");}
function copyB64(){if(!$("b64").value){say("没有可复制的内容","error");return;}
  navigator.clipboard.writeText($("b64").value).then(()=>say("已复制","success"),()=>{$("b64").select();document.execCommand("copy");say("已复制","success");});}'''
)

add(
  id="url", name="URL 编码", icon="%", color="#eb5757",
  title="URL 编码解码工具 - 在线 Percent Encoding 转换",
  description="免费在线 URL 编码解码工具，对网址参数进行 Percent Encoding 编码与解码，支持中文，本地处理。",
  h1="URL 编码与解码", lead="对网址和参数做 Percent Encoding 编码/解码，中文自动处理。",
  intro="URL 编码（也叫百分号编码）把 URL 中不安全的字符转换成 % 加两位十六进制数的形式。例如空格变成 %20，中文「你」变成 %E4%BD%A0。在拼接查询参数、处理接口回调地址时经常需要它，避免特殊字符破坏 URL 结构。",
  steps=["在「原始文本」框输入要编码的文字或完整网址。", "点「编码」得到 URL 安全字符串；点「解码」把 %XX 还原成原文。", "编码结果可直接用于查询参数；中文和空格都会被正确处理。"],
  faq=[("空格编码成 %20 还是 +？", "两种都常见。encodeURIComponent 用 %20（本工具），表单提交 application/x-www-form-urlencoded 用 +。解码时本工具会同时处理两者。"),
       ("为什么中文编码后变长了？", "一个中文字符在 UTF-8 下占 3 个字节，每个字节转成 %XX，所以变成 9 个字符，这是正常现象。"),
       ("编码整个 URL 会出错吗？", "会把 : / ? & 等分隔符也编码掉。若只想编码参数值，请只选中参数部分单独编码。")],
  app_html=r'''
<div class="row">
  <button class="btn" onclick="doEncode()">编码</button>
  <button class="btn btn-secondary" onclick="doDecode()">解码</button>
  <button class="btn btn-secondary" onclick="swap()">⇄ 交换</button>
  <button class="btn btn-secondary" onclick="clearAll()">清空</button>
</div>
<div class="two-col">
  <div><label class="field-label">原始文本</label><textarea id="raw" placeholder="输入文字或网址" spellcheck="false"></textarea></div>
  <div><label class="field-label">编码结果</label><textarea id="coded" placeholder="URL 编码结果" spellcheck="false"></textarea></div>
</div>
<div id="msg" class="msg"></div>''',
  app_js=r'''
const $=id=>document.getElementById(id);
function say(t,c){$("msg").textContent=t;$("msg").className="msg"+(c?" "+c:"");}
function doEncode(){$("coded").value=encodeURIComponent($("raw").value);say("编码完成","success");}
function doDecode(){try{$("raw").value=decodeURIComponent($("coded").value.replace(/\+/g," "));say("解码完成","success");}
  catch(e){say("解码失败：含非法 % 序列","error");}}
function swap(){const t=$("raw").value;$("raw").value=$("coded").value;$("coded").value=t;}
function clearAll(){$("raw").value="";$("coded").value="";say("");}'''
)

add(
  id="hash", name="哈希计算", icon="#", color="#2d9cdb",
  title="哈希计算工具 - SHA-256 / SHA-1 在线生成",
  description="免费在线哈希计算工具，使用浏览器 Web Crypto 生成 SHA-256、SHA-384、SHA-512、SHA-1 摘要，本地处理不上传。",
  h1="哈希摘要计算", lead="计算文本的 SHA 系列哈希值，纯浏览器本地运算。",
  intro="哈希函数把任意长度的内容映射成固定长度的字符串，常用于校验文件完整性、存储密码摘要、生成数据指纹。SHA-256 是目前最常用的安全哈希算法，输出 64 位十六进制字符。SHA-1 已被证明不安全，仅用于兼容旧系统。本工具基于浏览器原生 Web Crypto API，速度快且数据不上传。",
  steps=["在输入框粘贴或输入要计算的文本。", "在算法下拉框选择 SHA-256、SHA-384、SHA-512 或 SHA-1。", "点「计算」得到哈希值，点「复制」取走结果。"],
  faq=[("哈希可以反向解密吗？", "不能。哈希是单向函数，无法从摘要还原原文。只能拿候选原文重新计算后比对。"),
       ("SHA-256 和 MD5 有什么区别？", "SHA-256 输出 256 位、安全性高；MD5 输出 128 位且已被攻破，可人为制造碰撞，不应用于安全场景。本工具不提供 MD5。"),
       ("为什么需要在安全上下文使用？", "Web Crypto API 要求 HTTPS 或 localhost，本站是 HTTPS，可正常使用。")],
  app_html=r'''
<label class="field-label">输入文本</label>
<textarea id="txt" placeholder="输入要计算哈希的文本" spellcheck="false"></textarea>
<div class="row">
  <select id="algo" style="width:auto">
    <option value="SHA-256">SHA-256</option><option value="SHA-384">SHA-384</option>
    <option value="SHA-512">SHA-512</option><option value="SHA-1">SHA-1（不安全）</option>
  </select>
  <button class="btn" onclick="compute()">计算</button>
  <button class="btn btn-secondary" onclick="copyHash()">复制</button>
</div>
<label class="field-label">哈希结果</label>
<textarea id="out" readonly placeholder="哈希值将显示在这里" spellcheck="false" style="min-height:80px"></textarea>
<div id="msg" class="msg"></div>''',
  app_js=r'''
const $=id=>document.getElementById(id);
function say(t,c){$("msg").textContent=t;$("msg").className="msg"+(c?" "+c:"");}
function toHex(buf){return Array.from(new Uint8Array(buf)).map(b=>b.toString(16).padStart(2,"0")).join("");}
async function compute(){if(!$("txt").value){say("请先输入文本","error");return;}
  try{const data=new TextEncoder().encode($("txt").value);
    const buf=await crypto.subtle.digest($("algo").value,data);
    $("out").value=toHex(buf);say("计算完成","success");}
  catch(e){say("计算失败："+e.message,"error");}}
function copyHash(){if(!$("out").value){say("没有可复制的内容","error");return;}
  navigator.clipboard.writeText($("out").value).then(()=>say("已复制","success"),()=>{$("out").select();document.execCommand("copy");say("已复制","success");});}'''
)

add(
  id="uuid", name="UUID 生成", icon="ID", color="#00b8d9",
  title="UUID 生成器 - 在线批量生成 GUID",
  description="免费在线 UUID 生成器，使用浏览器加密随机数批量生成 RFC4122 v4 UUID / GUID，本地生成不联网。",
  h1="UUID / GUID 生成器", lead="基于加密级随机数批量生成 v4 UUID，一次可生成多个。",
  intro="UUID（通用唯一识别码）是一个 128 位的标识符，通常写成 8-4-4-4-12 的十六进制格式，例如 550e8400-e29b-41d4-a716-446655440000。v4 UUID 使用随机数生成，碰撞概率极低，广泛用于数据库主键、请求追踪 ID、会话标识等场景。",
  steps=["设置一次要生成的数量（1 到 100）。", "点「生成」，列表会显示每个 UUID。", "点「全部复制」一次性取走所有结果，每行一个。"],
  faq=[("UUID 会重复吗？", "v4 UUID 有 122 位随机性，随机碰撞的概率低到可以忽略，实践中视为唯一。"),
       ("UUID 和 GUID 一样吗？", "基本一样。GUID 是微软对 UUID 的实现称呼，格式和算法兼容。"),
       ("生成的 UUID 安全吗？", "本工具使用浏览器 crypto.getRandomValues 加密级随机源，可用于会话标识等安全场景。")],
  app_html=r'''
<div class="row">
  <label class="hint" for="count">生成数量：</label>
  <input type="number" id="count" value="10" min="1" max="100" style="width:90px">
  <button class="btn" onclick="gen()">生成</button>
  <button class="btn btn-secondary" onclick="copyAll()">全部复制</button>
</div>
<textarea id="out" readonly placeholder="生成的 UUID 将显示在这里，每行一个" spellcheck="false" style="min-height:240px"></textarea>
<div id="msg" class="msg"></div>''',
  app_js=r'''
const $=id=>document.getElementById(id);
function say(t,c){$("msg").textContent=t;$("msg").className="msg"+(c?" "+c:"");}
function uuidv4(){if(crypto.randomUUID)return crypto.randomUUID();
  return "xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx".replace(/[xy]/g,c=>{const r=crypto.getRandomValues(new Uint8Array(1))[0]&15;
    return (c==="x"?r:(r&3)|8).toString(16);});}
function gen(){let n=parseInt($("count").value,10);if(isNaN(n)||n<1||n>100){say("数量需在 1 到 100 之间","error");return;}
  const arr=[];for(let i=0;i<n;i++)arr.push(uuidv4());$("out").value=arr.join("\n");say("已生成 "+n+" 个 UUID","success");}
function copyAll(){if(!$("out").value){say("请先生成","error");return;}
  navigator.clipboard.writeText($("out").value).then(()=>say("已复制","success"),()=>{$("out").select();document.execCommand("copy");say("已复制","success");});}
gen();'''
)

add(
  id="password", name="密码生成器", icon="✦", color="#f7b500",
  title="随机密码生成器 - 高强度自定义密码",
  description="免费在线随机密码生成器，用加密级随机数生成高强度密码，可自定义长度和字符类型，本地生成不上传。",
  h1="高强度密码生成器", lead="用加密级随机数生成密码，字符类型与长度自由组合。",
  intro="强密码是账户安全的第一道防线。一个好密码应当足够长（建议 16 位以上）、包含大小写字母、数字和符号，并且完全随机、不重复使用。本工具使用浏览器 crypto.getRandomValues 生成，随机数质量等同于专业密码管理器，生成的密码只在本地显示，不会上传或保存。",
  steps=["拖动滑块设置密码长度，一般建议 16 位以上。", "勾选要包含的字符类型：大写、小写、数字、符号。", "点「生成密码」，满意后点「复制」使用。"],
  faq=[("生成的密码安全吗？", "安全。使用浏览器加密级随机源，且全程在本地生成，不上传、不保存、不留痕。"),
       ("密码多长才够？", "日常账户建议 16 位，重要账户（邮箱、支付）建议 20 位以上并开启双因素认证。"),
       ("为什么不要自己编密码？", "人脑编的密码往往有规律（生日、单词、键盘顺序），容易被字典攻击。随机密码的熵远高于人工密码。")],
  app_html=r'''
<div class="row">
  <label class="hint" for="len">密码长度：<strong id="lenVal">16</strong></label>
  <input type="range" id="len" min="6" max="64" value="16" style="flex:1;min-width:160px">
</div>
<div class="row" style="gap:18px">
  <label class="hint"><input type="checkbox" id="upper" checked> 大写字母</label>
  <label class="hint"><input type="checkbox" id="lower" checked> 小写字母</label>
  <label class="hint"><input type="checkbox" id="digit" checked> 数字</label>
  <label class="hint"><input type="checkbox" id="sym" checked> 符号</label>
</div>
<div class="row"><button class="btn" onclick="gen()">生成密码</button><button class="btn btn-secondary" onclick="copyPwd()">复制</button></div>
<input type="text" id="out" readonly placeholder="生成的密码显示在这里" style="font-size:18px;letter-spacing:1px">
<div id="msg" class="msg"></div>
<div class="stat" id="strength"></div>''',
  app_js=r'''
const $=id=>document.getElementById(id);
function say(t,c){$("msg").textContent=t;$("msg").className="msg"+(c?" "+c:"");}
$("len").addEventListener("input",e=>$("lenVal").textContent=e.target.value);
function gen(){let pool="";
  if($("upper").checked)pool+="ABCDEFGHJKLMNPQRSTUVWXYZ";
  if($("lower").checked)pool+="abcdefghijkmnopqrstuvwxyz";
  if($("digit").checked)pool+="23456789";
  if($("sym").checked)pool+="!@#$%^&*()-_=+[]{}:,.?";
  if(!pool){say("请至少选择一种字符类型","error");return;}
  const n=parseInt($("len").value,10),out=[];
  for(let i=0;i<n;i++)out.push(pool[crypto.getRandomValues(new Uint32Array(1))[0]%pool.length]);
  $("out").value=out.join("");say("已生成","success");
  $("strength").textContent="长度 "+n+" 位 · 字符池 "+pool.length+" 种 · 约 "+(n*Math.log2(pool.length)).toFixed(0)+" 位熵";}
function copyPwd(){if(!$("out").value){say("请先生成","error");return;}
  navigator.clipboard.writeText($("out").value).then(()=>say("已复制","success"),()=>{$("out").select();document.execCommand("copy");say("已复制","success");});}
gen();'''
)

add(
  id="regex", name="正则测试", icon=".*", color="#eb5757",
  title="正则表达式测试工具 - 在线 Regex 调试匹配",
  description="免费在线正则表达式测试工具，实时匹配文本、高亮结果、显示捕获组，支持常用修饰符，本地运行。",
  h1="正则表达式测试", lead="实时调试正则，高亮匹配结果，列出捕获组。",
  intro="正则表达式（Regex）是用来描述字符串模式的强大工具，常用于表单校验、文本提取、批量替换。写正则时容易在转义、贪婪匹配、边界条件上出错，用测试工具即时验证是最高效的方式。本工具在浏览器本地执行，输入即时反馈。",
  steps=["在「正则表达式」框输入模式，不需要写两端的 / 。", "按需要勾选修饰符：g 全局、i 忽略大小写、m 多行。", "在「测试文本」框输入内容，匹配结果会自动高亮并列出详情。"],
  faq=[("为什么要勾选 g 修饰符？", "不加 g 只匹配第一个结果；加 g 会找出全部匹配。做批量提取时通常需要勾选。"),
       ("如何匹配中文？", "直接写中文字符即可，例如 [\\u4e00-\\u9fa5]+ 匹配连续中文，或直接用字面量。"),
       ("正则里的 $ 和 ^ 是什么意思？", "^ 匹配行（或字符串）开头，$ 匹配结尾。勾选 m 后 ^ $ 会匹配每一行的首尾。")],
  app_html=r'''
<div class="two-col">
  <div><label class="field-label">正则表达式</label><input type="text" id="pattern" placeholder="例如：\d{4}-\d{2}-\d{2}" value="\d{4}-\d{2}-\d{2}"></div>
  <div><label class="field-label">修饰符</label><div class="row" style="gap:16px;margin-top:8px">
    <label class="hint"><input type="checkbox" id="fg" checked> g 全局</label>
    <label class="hint"><input type="checkbox" id="fi"> i 忽略大小写</label>
    <label class="hint"><input type="checkbox" id="fm"> m 多行</label>
  </div></div>
</div>
<label class="field-label">测试文本</label>
<textarea id="text" placeholder="输入要测试的文本" style="min-height:140px">订单日期 2024-01-15，发货 2024-02-20。</textarea>
<div id="msg" class="msg"></div>
<label class="field-label">匹配结果</label>
<div id="matches" class="match-list"></div>''',
  app_js=r'''
const $=id=>document.getElementById(id);
function run(){const p=$("pattern").value,m=$("text").value;let flags="";
  if($("fg").checked)flags+="g";if($("fi").checked)flags+="i";if($("fm").checked)flags+="m";
  const box=$("matches"),msg=$("msg");
  if(!p){box.innerHTML="";msg.textContent="";return;}
  let re;try{re=new RegExp(p,flags);}catch(e){msg.textContent="正则语法错误："+e.message;msg.className="msg error";box.innerHTML="";return;}
  const out=[];let match,count=0;
  while((match=re.exec(m))!==null){count++;
    const groups=match.slice(1).map((g,i)=>"<span class='tag'>组"+(i+1)+"</span> "+escapeHtml(g===undefined?"(未参与)":g)).join("　");
    out.push("<div class='match-item'><strong>"+escapeHtml(match[0])+"</strong><span class='pos'>位置 "+match.index+(groups?"　"+groups:"")+"</span></div>");
    if(!flags.includes("g"))break;
    if(match[0]==="")re.lastIndex++;}
  box.innerHTML=out.join("")||"<span class='hint'>没有匹配结果</span>";
  msg.textContent="共 "+count+" 处匹配";msg.className="msg success";}
function escapeHtml(s){return String(s).replace(/[&<>]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;"}[c]));}
["pattern","text","fg","fi","fm"].forEach(id=>{$(id).addEventListener("input",run);$(id).addEventListener("change",run);});
run();'''
)

add(
  id="color", name="颜色转换", icon="◐", color="#9b51e0",
  title="颜色转换工具 - HEX RGB HSL 互转",
  description="免费在线颜色转换工具，HEX、RGB、HSL 三种格式实时互转，带取色器和色块预览，本地处理。",
  h1="颜色格式转换", lead="HEX、RGB、HSL 实时互转，附带取色器和预览。",
  intro="网页开发中常用的颜色表示法有 HEX（如 #3366FF）、RGB（如 rgb(51,102,255)）和 HSL（色相、饱和度、亮度）。它们表达的是同一种颜色，只是写法不同。设计稿常用 HEX，CSS 动画和计算常用 RGB 或 HSL。本工具可以实时转换三种格式，并直观预览颜色。",
  steps=["在 HEX 框输入颜色值（如 #3366FF），或用取色器选择颜色。", "下方会同步显示对应的 RGB 和 HSL 值。", "也可以直接修改 RGB 或 HSL 输入框，其他格式会同步更新。"],
  faq=[("HEX 可以写 3 位吗？", "可以.#ABC 等价于 #AABBCC，是简写形式。本工具会自动补全为 6 位显示。"),
       ("RGBA 和 RGB 有什么区别？", "RGBA 多了一个透明度通道 A，取值 0 到 1。本工具处理不透明的 RGB，透明度可用 CSS 的 opacity 控制。"),
       ("HSL 适合什么场景？", "HSL 按色相/饱和度/亮度描述颜色，做同色系的深浅变化时比 RGB 直观得多，适合设计系统。")],
  app_html=r'''
<div class="row"><input type="color" id="picker" value="#3370ff" style="width:56px;height:42px;border:none;padding:0;background:none;cursor:pointer">
  <div id="swatch" style="width:42px;height:42px;border-radius:8px;border:1px solid var(--border);background:#3370ff"></div>
  <span class="hint">选一个颜色，或直接在下方输入</span></div>
<label class="field-label">HEX</label><input type="text" id="hex" value="#3370ff">
<label class="field-label">RGB</label><input type="text" id="rgb" value="rgb(51, 112, 255)">
<label class="field-label">HSL</label><input type="text" id="hsl" value="hsl(220, 100%, 60%)">
<div id="msg" class="msg"></div>''',
  app_js=r'''
const $=id=>document.getElementById(id);let busy=false;
function say(t,c){$("msg").textContent=t;$("msg").className="msg"+(c?" "+c:"");}
function hexToRgb(h){h=h.replace("#","");if(h.length===3)h=h.split("").map(c=>c+c).join("");
  return [parseInt(h.slice(0,2),16),parseInt(h.slice(2,4),16),parseInt(h.slice(4,6),16)];}
function rgbToHsl(r,g,b){r/=255;g/=255;b/=255;const mx=Math.max(r,g,b),mn=Math.min(r,g,b),d=mx-mn;
  let h=0,s=0,l=(mx+mn)/2;
  if(d){s=d/(1-Math.abs(2*l-1));
    switch(mx){case r:h=((g-b)/d)%6;break;case g:h=(b-r)/d+2;break;default:h=(r-g)/d+4;}
    h*=60;if(h<0)h+=360;}
  return [Math.round(h),Math.round(s*100),Math.round(l*100)];}
function hslToRgb(h,s,l){s/=100;l/=100;const c=(1-Math.abs(2*l-1))*s,x=c*(1-Math.abs((h/60)%2-1)),m=l-c/2;
  let r,g,b;if(h<60){r=c;g=x;b=0;}else if(h<120){r=x;g=c;b=0;}else if(h<180){r=0;g=c;b=x;}
  else if(h<240){r=0;g=x;b=c;}else if(h<300){r=x;g=0;b=c;}else{r=c;g=0;b=x;}
  return [Math.round((r+m)*255),Math.round((g+m)*255),Math.round((b+m)*255)];}
function render(r,g,b){const hx="#"+[r,g,b].map(v=>v.toString(16).padStart(2,"0")).join("");
  const [hh,ss,ll]=rgbToHsl(r,g,b);busy=true;
  $("hex").value=hx;$("rgb").value="rgb("+r+", "+g+", "+b+")";$("hsl").value="hsl("+hh+", "+ss+"%, "+ll+"%)";
  $("picker").value=hx;$("swatch").style.background=hx;busy=false;}
$("picker").addEventListener("input",e=>{if(busy)return;const [r,g,b]=hexToRgb(e.target.value);render(r,g,b);});
$("hex").addEventListener("input",e=>{if(busy)return;const v=e.target.value.trim();
  if(/^#?[0-9a-fA-F]{3}([0-9a-fA-F]{3})?$/.test(v)){const [r,g,b]=hexToRgb(v);render(r,g,b);say("","");}
  else say("HEX 格式应为 #RGB 或 #RRGGBB","error");});
$("rgb").addEventListener("input",e=>{if(busy)return;const m=e.target.value.match(/(\d+)\D+(\d+)\D+(\d+)/);
  if(m){render(Math.min(255,+m[1]),Math.min(255,+m[2]),Math.min(255,+m[3]));say("","");}else say("RGB 格式应为 rgb(r, g, b)","error");});
$("hsl").addEventListener("input",e=>{if(busy)return;const m=e.target.value.match(/(\d+)\D+(\d+)\D+(\d+)/);
  if(m){const [r,g,b]=hslToRgb(+m[1]%360,Math.min(100,+m[2]),Math.min(100,+m[3]));render(r,g,b);say("","");}
  else say("HSL 格式应为 hsl(h, s%, l%)","error");});'''
)

add(
  id="wordcount", name="字数统计", icon="AB", color="#00b8d9",
  title="字数统计工具 - 在线统计字符词数行数",
  description="免费在线字数统计工具，实时统计字符数、中文汉字数、单词数、行数、段落数和字数，本地处理。",
  h1="字数与文本统计", lead="实时统计字符、汉字、单词、行数、段落和阅读时间。",
  intro="字数统计是写作、投稿、论文和文案工作中最常用的辅助功能。不同场景对「字数」的定义不同：中文通常按汉字计，英文按单词计，程序开发则关心字符数和字节数。本工具一次性给出多个维度，帮你准确掌握文本规模。",
  steps=["把文本粘贴到输入框，统计结果会实时更新。", "查看字符数、中文汉字数、单词数、行数和段落数等指标。", "需要复制到别处时，点对应指标后的「复制」按钮。"],
  faq=[("字符数和字数有什么区别？", "字符数包含空格、标点和换行；字数通常指汉字或单词。英文「hello world」是 11 个字符、2 个单词。"),
       ("中文按什么统计？", "本工具分别给出总字符数和中文汉字数（Unicode 汉字区间），投稿时按要求取对应数字。"),
       ("阅读时间是准的？", "按中文约每分钟 300 字、英文约每分钟 200 词估算，仅供参考。")],
  app_html=r'''
<textarea id="txt" placeholder="粘贴文本，统计结果实时更新" style="min-height:220px"></textarea>
<div class="stats-grid" id="stats"></div>''',
  app_js=r'''
const $=id=>document.getElementById(id);
function count(){const t=$("txt").value;
  const chars=t.length,han=(t.match(/[\u4e00-\u9fa5]/g)||[]).length;
  const words=(t.match(/[A-Za-z0-9]+(?:['’-][A-Za-z0-9]+)*/g)||[]).length;
  const lines=t?t.split(/\r?\n/).length:0;
  const paras=t.split(/\n\s*\n/).filter(p=>p.trim()).length;
  const bytes=new TextEncoder().encode(t).length;
  const read=Math.ceil(han/300+words/200);
  const items=[["字符数",chars],["中文汉字",han],["英文单词",words],["行数",lines],["段落数",paras],["UTF-8 字节",bytes],["预计阅读",read+" 分钟"]];
  $("stats").innerHTML=items.map(([k,v])=>"<div class='stat-card'><span class='k'>"+k+"</span><strong class='v'>"+v+"</strong></div>").join("");}
$("txt").addEventListener("input",count);count();'''
)

add(
  id="text", name="文本处理", icon="≡", color="#607d8b",
  title="文本行处理工具 - 去重排序去空行加行号",
  description="免费在线文本行处理工具，批量去重、排序、去空行、加行号、去首尾空格，本地处理不上传。",
  h1="文本行批处理", lead="批量去重、排序、去空行、加行号、修剪空白。",
  intro="处理名单、日志、数据清单时，经常需要做重复行清理、排序、去掉空行等操作。手工处理既慢又容易漏，用文本行批处理工具可以一键完成。所有操作在本地浏览器进行，适合处理敏感数据。",
  steps=["把文本粘贴到输入框，每行一条。", "点击需要的操作按钮，结果会立即更新到下方输出框。", "多个操作可以依次执行，最后点「复制结果」取走。"],
  faq=[("去重会保留原来的顺序吗？", "会。「去重（保序）」保留每个值第一次出现的位置；「去重并排序」则会改变顺序。"),
       ("排序是按什么规则？", "按 Unicode 字符顺序做字典序排列，中文按拼音编码排序，数字会按字符串比较（如 10 排在 2 前面）。"),
       ("数据会上传吗？", "不会。所有操作都在浏览器本地完成，关闭页面即消失。")],
  app_html=r'''
<textarea id="in" placeholder="每行一条文本" style="min-height:180px"></textarea>
<div class="row">
  <button class="btn btn-secondary" onclick="op('dedupe')">去重（保序）</button>
  <button class="btn btn-secondary" onclick="op('sort')">去重并排序</button>
  <button class="btn btn-secondary" onclick="op('blank')">去空行</button>
  <button class="btn btn-secondary" onclick="op('trim')">去首尾空格</button>
  <button class="btn btn-secondary" onclick="op('number')">加行号</button>
  <button class="btn" onclick="copyOut()">复制结果</button>
</div>
<label class="field-label">输出</label>
<textarea id="out" readonly placeholder="处理结果" spellcheck="false" style="min-height:180px"></textarea>
<div id="msg" class="msg"></div>''',
  app_js=r'''
const $=id=>document.getElementById(id);
function say(t,c){$("msg").textContent=t;$("msg").className="msg"+(c?" "+c:"");}
function lines(){return $("in").value.split(/\r?\n/);}
function op(kind){let arr=lines();
  if(kind==="dedupe"){const s=new Set();arr=arr.filter(x=>{if(s.has(x))return false;s.add(x);return true;});}
  else if(kind==="sort"){arr=[...new Set(arr)].sort((a,b)=>a.localeCompare(b,"zh-CN"));}
  else if(kind==="blank"){arr=arr.filter(x=>x.trim()!=="");}
  else if(kind==="trim"){arr=arr.map(x=>x.trim());}
  else if(kind==="number"){arr=arr.map((x,i)=>(i+1)+". "+x);}
  $("out").value=arr.join("\n");say("处理完成，共 "+arr.length+" 行","success");}
function copyOut(){if(!$("out").value){say("没有可复制的内容","error");return;}
  navigator.clipboard.writeText($("out").value).then(()=>say("已复制","success"),()=>{$("out").select();document.execCommand("copy");say("已复制","success");});}'''
)

add(
  id="drawdown", name="最大回撤计算", icon="↘", color="#f53f3f",
  title="最大回撤计算器 - 净值序列最大回撤与回撤区间分析",
  description="在线计算净值序列的最大回撤、回撤起止区间与恢复情况，量化回撤分析本地完成，数据不上传。",
  h1="最大回撤计算器", lead="粘贴净值序列，算出最大回撤、发生区间与是否收复新高。",
  intro="最大回撤（Max Drawdown）是量化回测中最重要的风险指标之一，指净值从历史最高点回落到最低点的最大跌幅。它回答一个关键问题：如果我在这段时间持有，最坏会亏多少。相比波动率，回撤更贴近真实持仓体验。本工具输入一串净值（每行或逗号分隔），本地算出最大回撤幅度和它发生的区间。",
  steps=["把净值序列粘贴到输入框，每行一个或逗号分隔，第一个值代表起始净值。", "点「计算」，得到最大回撤百分比、峰值与谷值的位置。", "结果同时给出回撤持续了多少个周期、是否已经收复前高。"],
  faq=[("净值顺序有要求吗？", "有。请按时间从早到晚排列，第一行是最早的净值。顺序错了结果就没意义。"),
       ("回撤和波动率有什么区别？", "波动率描述收益的离散程度，回撤描述从高点到低点的实际亏损幅度。同样波动率下，回撤可以差别很大。"),
       ("数据会上传吗？", "不会。整个计算在浏览器里完成，净值序列不会离开你的设备。")],
  app_html=r'''
<label class="field-label">净值序列（每行一个，或逗号分隔）</label>
<textarea id="seq" placeholder="1.00&#10;1.05&#10;1.03&#10;1.18&#10;1.10&#10;1.25" spellcheck="false" style="min-height:160px">1.00
1.05
1.03
1.18
1.10
1.25</textarea>
<div class="row"><button class="btn" onclick="calc()">计算回撤</button><button class="btn btn-secondary" onclick="sample()">示例数据</button></div>
<div id="msg" class="msg"></div>
<div class="stats-grid" id="stats"></div>
<div id="detail" class="content-block" style="display:none">
  <div class="match-list" id="detailList"></div>
</div>''',
  app_js=r'''
const $=id=>document.getElementById(id);
function parseSeq(){const raw=$("seq").value.trim();
  if(!raw){$("msg").textContent="请先输入净值序列";$("msg").className="msg error";return null;}
  const parts=raw.split(/[\s,，\n]+/).filter(Boolean).map(Number);
  if(parts.some(isNaN)){$("msg").textContent="含有无法识别的数字，请检查";$("msg").className="msg error";return null;}
  if(parts.length<2){$("msg").textContent="至少需要两个净值";$("msg").className="msg error";return null;}
  return parts;}
function calc(){const a=parseSeq();if(!a)return;
  let peak=a[0],peakIdx=0,maxDD=0,ddPeak=0,ddTrough=0;
  for(let i=1;i<a.length;i++){
    if(a[i]>peak){peak=a[i];peakIdx=i;}
    const dd=a[i]/peak-1;
    if(dd<maxDD){maxDD=dd;ddPeak=peakIdx;ddTrough=i;}}
  const peakVal=a[ddPeak],troughVal=a[ddTrough];
  let recover=-1;for(let j=ddTrough+1;j<a.length;j++){if(a[j]>=peakVal){recover=j;break;}}
  const items=[["最大回撤",(maxDD*100).toFixed(2)+"%"],["回撤周期",(ddTrough-ddPeak)+" 期"],
    ["峰值净值",peakVal.toFixed(4)],["谷值净值",troughVal.toFixed(4)]];
  $("stats").innerHTML=items.map(([k,v])=>"<div class='stat-card'><span class='k'>"+k+"</span><strong class='v'>"+v+"</strong></div>").join("");
  const lines=["第 "+(ddPeak+1)+" 期见顶 "+peakVal.toFixed(4),"第 "+(ddTrough+1)+" 期见底 "+troughVal.toFixed(4)];
  lines.push(recover>=0?("第 "+(recover+1)+" 期收复前高，用时 "+(recover-ddTrough)+" 期"):"截至序列结束仍未收复前高");
  $("detailList").innerHTML=lines.map(t=>"<div class='match-item'>"+t+"</div>").join("");
  $("detail").style.display="block";
  $("msg").textContent="计算完成，共 "+a.length+" 个净值点";$("msg").className="msg success";}
function sample(){$("seq").value=[1.00,1.05,1.03,1.18,1.10,1.25,1.20,1.32].join("\n");calc();}
calc();'''
)

add(
  id="trade-fee", name="A股交易费用", icon="¥", color="#f7a900",
  title="A股交易费用计算器 - 佣金印花税过户费与盈亏平衡价",
  description="在线计算A股买卖佣金、印花税、过户费，算出交易成本与盈亏平衡价，帮助量化交易者精确核算成本。",
  h1="A股交易费用计算器", lead="算清佣金、印花税、过户费，得到真实盈亏与保本价。",
  intro="A股交易的隐性成本常被低估：佣金买卖双向收且有最低 5 元门槛，印花税只在卖出时收，过户费双向收。费率虽小，高频或大资金下会显著侵蚀收益。本工具按当前主流费率（佣金万 2.5、印花税万 5、过户费万 0.1）计算，费率可自行修改，全部在本地完成。",
  steps=["填入买入价、卖出价和股数。", "按需调整佣金率（万分之）、印花税率、过户费率。", "点「计算」查看买入成本、卖出净额、盈亏和保本价。"],
  faq=[("印花税买卖都收吗？", "不是。A股印花税只在卖出时按成交额的万分之 5 收取，买入不收。这是它和佣金最大的区别。"),
       ("为什么有最低 5 元佣金？", "多数券商规定单笔佣金不足 5 元按 5 元收，小额交易因此实际费率更高。本工具已计入这个门槛。"),
       ("保本价怎么算的？", "保本价是让卖出净额恰好等于买入总成本的卖出价，已把买入和卖出的全部费用都算进去。")],
  app_html=r'''
<div class="two-col">
  <div><label class="field-label">买入价（元）</label><input type="number" id="bp" value="10" step="0.01"></div>
  <div><label class="field-label">卖出价（元）</label><input type="number" id="sp" value="11" step="0.01"></div>
  <div><label class="field-label">股数</label><input type="number" id="qty" value="1000" step="100"></div>
  <div><label class="field-label">佣金率（万分之）</label><input type="number" id="cr" value="2.5" step="0.1"></div>
  <div><label class="field-label">最低佣金（元）</label><input type="number" id="mc" value="5" step="1"></div>
  <div><label class="field-label">印花税率（万分之，卖出）</label><input type="number" id="st" value="5" step="0.1"></div>
  <div><label class="field-label">过户费率（万分之，双向）</label><input type="number" id="tr" value="0.1" step="0.01"></div>
</div>
<div class="row" style="margin-top:16px"><button class="btn" onclick="calc()">计算</button></div>
<div id="msg" class="msg"></div>
<div class="stats-grid" id="stats"></div>
<div id="detail" class="content-block" style="display:none"><div class="match-list" id="detailList"></div></div>''',
  app_js=r'''
const $=id=>document.getElementById(id);
function calc(){const bp=+$("bp").value,sp=+$("sp").value,qty=+$("qty").value;
  if(!(bp>0)||!(sp>0)||!(qty>0)){$("msg").textContent="价格与股数需大于 0";$("msg").className="msg error";return;}
  const cr=+$("cr").value/10000,st=+$("st").value/10000,tr=+$("tr").value/10000,mc=+$("mc").value;
  const buyAmt=bp*qty,sellAmt=sp*qty;
  const buyComm=cr>0?Math.max(buyAmt*cr,mc):0;
  const sellComm=cr>0?Math.max(sellAmt*cr,mc):0;
  const buyTransfer=buyAmt*tr,sellTransfer=sellAmt*tr;
  const stamp=sellAmt*st;
  const buyCost=buyAmt+buyComm+buyTransfer;
  const sellNet=sellAmt-sellComm-sellTransfer-stamp;
  const pnl=sellNet-buyCost;
  const pnlRate=pnl/buyCost*100;
  const denom=qty*(1-cr-st-tr);
  const be=denom>0?buyCost/denom:NaN;
  $("stats").innerHTML=[["买入总成本",buyCost.toFixed(2)+" 元"],["卖出净额",sellNet.toFixed(2)+" 元"],
    ["净盈亏",pnl.toFixed(2)+" 元"],["收益率",pnlRate.toFixed(2)+"%"],["保本价",isFinite(be)?be.toFixed(3)+" 元":"—"]]
    .map(([k,v])=>"<div class='stat-card'><span class='k'>"+k+"</span><strong class='v'>"+v+"</strong></div>").join("");
  $("detailList").innerHTML=["买入佣金 "+buyComm.toFixed(2)+" 元 · 过户费 "+buyTransfer.toFixed(2)+" 元",
    "卖出佣金 "+sellComm.toFixed(2)+" 元 · 印花税 "+stamp.toFixed(2)+" 元 · 过户费 "+sellTransfer.toFixed(2)+" 元",
    "往返交易费用合计 "+(buyComm+buyTransfer+sellComm+sellTransfer+stamp).toFixed(2)+" 元"]
    .map(t=>"<div class='match-item'>"+t+"</div>").join("");
  $("detail").style.display="block";
  $("msg").textContent=pnl>=0?"本次交易盈利":"本次交易亏损";$("msg").className="msg "+(pnl>=0?"success":"error");}
calc();'''
)

add(
  id="annual-return", name="年化收益率", icon="↗", color="#00b42a",
  title="年化收益率计算器 - 累计收益与 CAGR 复合年增长率",
  description="在线计算累计收益率与年化收益率（CAGR），输入起止净值和天数即可得到年化复合增长，量化收益分析本地完成。",
  h1="年化收益率计算器", lead="由起止净值和持有天数，算累计收益与复合年化 CAGR。",
  intro="年化收益率（CAGR）把不同期限的收益拉到同一尺度，是比较策略表现的基础指标。同样是赚 20%，用一年和用三年完全不同。本工具用复合年增长公式：年化 = (期末/期初)^(365/天数) − 1。输入起始净值、结束净值和实际天数即可，计算全程在本地。",
  steps=["填入起始净值、结束净值和持有天数（自然日）。", "点「计算」得到累计收益率和年化收益率。", "可切换复利频率，查看不同口径下的年化结果。"],
  faq=[("用自然日还是交易日？", "默认用自然日（365 天/年）。若想按交易日口径，把天数填实际交易日数并把分母理解为对应周期即可，关键是口径一致。"),
       ("净值为负数怎么办？", "净值必须大于 0，否则复合年增长没有数学意义。量化净值一般从 1 开始。"),
       ("CAGR 能反映风险吗？", "不能。CAGR 只看起点和终点，不体现过程中的波动和回撤，需结合最大回撤一起看。")],
  app_html=r'''
<div class="two-col">
  <div><label class="field-label">起始净值</label><input type="number" id="sv" value="1" step="0.0001"></div>
  <div><label class="field-label">结束净值</label><input type="number" id="ev" value="1.35" step="0.0001"></div>
  <div><label class="field-label">持有天数（自然日）</label><input type="number" id="days" value="365" step="1"></div>
  <div><label class="field-label">每年天数</label><select id="basis" style="width:auto"><option value="365">365（自然日）</option><option value="252">252（交易日）</option></select></div>
</div>
<div class="row" style="margin-top:16px"><button class="btn" onclick="calc()">计算</button></div>
<div id="msg" class="msg"></div>
<div class="stats-grid" id="stats"></div>''',
  app_js=r'''
const $=id=>document.getElementById(id);
function calc(){const sv=+$("sv").value,ev=+$("ev").value,days=+$("days").value,basis=+$("basis").value;
  if(!(sv>0)||!(ev>0)||!(days>0)){$("msg").textContent="净值需大于 0，天数需大于 0";$("msg").className="msg error";return;}
  const total=(ev/sv-1)*100;
  const cagr=(Math.pow(ev/sv,basis/days)-1)*100;
  $("stats").innerHTML=[["累计收益率",total.toFixed(2)+"%"],["年化收益率 CAGR",cagr.toFixed(2)+"%"],
    ["净值倍数",(ev/sv).toFixed(3)+" 倍"],["持有天数",days+" 天"]]
    .map(([k,v])=>"<div class='stat-card'><span class='k'>"+k+"</span><strong class='v'>"+v+"</strong></div>").join("");
  $("msg").textContent="计算完成";$("msg").className="msg success";}
calc();'''
)

add(
  id="pipeline", name="编码流水线", icon="⇉", color="#2b5cff",
  title="编码流水线 - 串联 Base64、URL、哈希等转换一步跑完",
  description="把 Base64、URL 编码、哈希、大小写、反转等操作串成流水线一次执行，逐步查看中间结果，本地运行不上传。",
  h1="编码流水线", lead="像搭积木一样把多个转换串成一条链，一次跑完并逐步查看结果。",
  intro="真实任务往往不止一步：先 URL 解码，再 Base64 解码，最后算个哈希验证——普通工具站要你在几个页面间来回复制。编码流水线让你把常用操作拖成一条链，输入一次，逐步看到每个环节的输出。它借鉴了安全分析工具 CyberChef 的思路，但界面更简单、上手更快，全部在本地浏览器完成。",
  steps=["从「添加步骤」下拉框选择一个操作，点「+ 添加」加入流水线。", "可继续添加多个步骤，用 ↑ ↓ 调整顺序，× 删除不需要的步骤。", "在输入框填入内容，点「运行流水线」，每一步的中间结果都会展示，最终结果在最下方。"],
  faq=[("支持哪些操作？", "目前支持 Base64 编解码、URL 编解码、SHA-256/SHA-1 哈希、转大写/小写、反转、去首尾空格、去空行。后续可按需扩充。"),
       ("哈希为什么是异步的？", "哈希用浏览器原生 Web Crypto，是异步计算，所以运行时会有极短的等待，结果准确无误。"),
       ("流水线能保存吗？", "当前版本刷新后会重置。所有处理仍在本地完成，你的输入内容不会被保存或上传。")],
  app_html=r'''
<label class="field-label">添加步骤</label>
<div class="row">
  <select id="opSel" style="width:auto;min-width:200px">
    <option value="b64e">Base64 编码</option><option value="b64d">Base64 解码</option>
    <option value="urlE">URL 编码</option><option value="urlD">URL 解码</option>
    <option value="sha256">SHA-256 哈希</option><option value="sha1">SHA-1 哈希</option>
    <option value="upper">转大写</option><option value="lower">转小写</option>
    <option value="reverse">反转字符串</option><option value="trim">去首尾空格</option>
    <option value="noBlank">去空行</option>
  </select>
  <button class="btn" onclick="addStep()">+ 添加</button>
  <button class="btn btn-secondary" onclick="clearSteps()">清空步骤</button>
</div>
<label class="field-label" style="margin-top:16px">流水线步骤</label>
<div id="steps" class="match-list"></div>
<label class="field-label" style="margin-top:16px">输入内容</label>
<textarea id="in" placeholder="输入要处理的文本" spellcheck="false" style="min-height:120px">Hello 世界</textarea>
<div class="row" style="margin-top:12px"><button class="btn" onclick="runPipe()">运行流水线</button></div>
<div id="msg" class="msg"></div>
<div id="trace" class="content-block" style="display:none"><div class="match-list" id="traceList"></div></div>
<label class="field-label" style="margin-top:16px">最终结果</label>
<textarea id="out" readonly placeholder="最终结果" spellcheck="false" style="min-height:120px"></textarea>''',
  app_js=r'''
const $=id=>document.getElementById(id);
const OPS={b64e:"Base64 编码",b64d:"Base64 解码",urlE:"URL 编码",urlD:"URL 解码",sha256:"SHA-256 哈希",sha1:"SHA-1 哈希",upper:"转大写",lower:"转小写",reverse:"反转字符串",trim:"去首尾空格",noBlank:"去空行"};
let steps=[];
function esc(s){return String(s).replace(/[&<>]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;"}[c]));}
function renderSteps(){const box=$("steps");
  if(!steps.length){box.innerHTML="<span class='hint'>还没有步骤，先从上方添加一个</span>";return;}
  box.innerHTML=steps.map((op,i)=>"<div class='match-item'><span class='tag'>"+(i+1)+"</span> "+esc(OPS[op])+
    " <span style='float:right'><button class='btn btn-secondary' style='padding:2px 8px;font-size:12px' onclick='move("+i+",-1)'>↑</button> "+
    "<button class='btn btn-secondary' style='padding:2px 8px;font-size:12px' onclick='move("+i+",1)'>↓</button> "+
    "<button class='btn btn-secondary' style='padding:2px 8px;font-size:12px' onclick='remove("+i+")'>×</button></span></div>").join("");}
function addStep(){steps.push($("opSel").value);renderSteps();}
function remove(i){steps.splice(i,1);renderSteps();}
function move(i,d){const j=i+d;if(j<0||j>=steps.length)return;[steps[i],steps[j]]=[steps[j],steps[i]];renderSteps();}
function clearSteps(){steps=[];renderSteps();$("trace").style.display="none";$("out").value="";}
function toHex(buf){return Array.from(new Uint8Array(buf)).map(b=>b.toString(16).padStart(2,"0")).join("");}
async function apply(op,s){switch(op){
  case "b64e":{const bytes=new TextEncoder().encode(s);let bin="";bytes.forEach(b=>bin+=String.fromCharCode(b));return btoa(bin);}
  case "b64d":{const bin=atob(s.trim());const bytes=Uint8Array.from(bin,c=>c.charCodeAt(0));return new TextDecoder().decode(bytes);}
  case "urlE":return encodeURIComponent(s);
  case "urlD":return decodeURIComponent(s.replace(/\+/g," "));
  case "sha256":return toHex(await crypto.subtle.digest("SHA-256",new TextEncoder().encode(s)));
  case "sha1":return toHex(await crypto.subtle.digest("SHA-1",new TextEncoder().encode(s)));
  case "upper":return s.toUpperCase();
  case "lower":return s.toLowerCase();
  case "reverse":return [...s].reverse().join("");
  case "trim":return s.trim();
  case "noBlank":return s.split(/\r?\n/).filter(x=>x.trim()).join("\n");
  default:return s;}}
async function runPipe(){if(!steps.length){$("msg").textContent="请先添加至少一个步骤";$("msg").className="msg error";return;}
  let cur=$("in").value;const trace=[];
  try{
    for(let i=0;i<steps.length;i++){cur=await apply(steps[i],cur);trace.push({name:OPS[steps[i]],val:cur});}
    $("traceList").innerHTML=trace.map((t,i)=>"<div class='match-item'><span class='tag'>"+(i+1)+" "+esc(t.name)+"</span><div style='margin-top:6px;word-break:break-all'>"+esc(t.val)+"</div></div>").join("");
    $("trace").style.display="block";$("out").value=cur;
    $("msg").textContent="运行完成，共 "+steps.length+" 步";$("msg").className="msg success";
  }catch(e){$("msg").textContent="运行失败："+e.message;$("msg").className="msg error";}}
renderSteps();'''
)


# ===================== 投资资源库 =====================
RESOURCE_CATS = [
    ("data", "数据与接口", "行情、财务、宏观数据的获取渠道"),
    ("framework", "回测与框架", "本地跑策略、做研究的代码框架"),
    ("platform", "在线研究平台", "开箱即用的网页端投研环境"),
    ("trading", "实盘交易终端", "把策略接到真实账户的通道"),
    ("learn", "书籍与学习", "建立体系认知的读物与导航"),
]

def R(cat, name, meta, url, tags, audience, review, level, repo=""):
    return dict(cat=cat, name=name, meta=meta, url=url, repo=repo, tags=tags,
                audience=audience, review=review, level=level)

RESOURCES = [
    R("data", "AKShare", "免费开源的中文财经数据接口库，股票基金期货宏观全覆盖",
      "https://akshare.akfamily.xyz/", ["免费", "开源", "A股"], "个人量化、轻量研究、想零成本拿数据",
      "接口品类是免费库里最广的，更新勤、文档全。代价是免费数据源偶有波动，重要结论建议用第二个源交叉验证后再用。",
      "入门", "https://github.com/akfamily/akshare"),
    R("data", "Tushare Pro", "规范度高的中文金融数据接口，个人量化最常用之一",
      "https://tushare.pro/", ["部分付费", "规范"], "要结构化、稳定数据，愿意为高级接口付出成本",
      "数据规范度和历史沉淀好，社区活跃。基础档够学习用；高级接口需积分或付费，接入前先看清你的调用量。",
      "入门"),
    R("data", "BaoStock", "免费免注册的证券历史数据接口",
      "http://baostock.com/", ["免费", "免注册"], "做复权数据交叉验证、要稳定的日线与财务",
      "免费、无需 token、历史日线稳定，适合和 AKShare 互校验。品类和更新速度不及 AKShare，不适合盘中实时场景。",
      "入门"),
    R("data", "Wind 万得", "机构级金融数据终端，覆盖行情财务宏观全维度",
      "https://www.wind.com.cn/", ["付费", "专业"], "专业投研、机构用户、需要权威数据",
      "数据最全最权威，是机构标配。对个人用户价格偏高，除非有明确的专业需求，否则免费方案更划算。",
      "专业"),
    R("data", "东方财富 Choice", "性价比较高的专业金融数据终端",
      "https://choice.eastmoney.com/", ["付费", "专业"], "要专业数据但预算低于机构终端的个人或小团队",
      "数据质量和覆盖面都不错，价格比 Wind 友好。仍是付费产品，建议先用试用版确认你需要的字段都在。",
      "进阶"),
    R("data", "OpenBB", "开源投资研究终端，聚合多数据源、可自托管",
      "https://openbb.co/", ["开源", "多资产"], "想搭自己的研究工作台、做跨资产分析",
      "GitHub 六万多星，插件化接入多数据商，支持自托管。以海外市场为主，A 股数据要自己接，适合愿意折腾的人。",
      "进阶", "https://github.com/OpenBB-finance/OpenBB"),

    R("framework", "vnpy / VeighNa", "国内影响力最大的开源量化交易框架",
      "https://www.vnpy.com/", ["开源", "MIT", "可实盘"], "做国内期货或证券、需要对接真实账户",
      "星标数国内开源量化第一，CTP 等交易接口齐全，4.x 起带多因子机器学习模块。安装环境略折腾，Windows 下更容易上手。",
      "进阶", "https://github.com/vnpy/vnpy"),
    R("framework", "Qlib", "微软开源的 AI 量化投资平台",
      "https://github.com/microsoft/qlib", ["开源", "MIT", "AI"], "做机器学习选股、因子挖掘的研究者",
      "五万多星，数据处理到模型训练全流程，论文级实现。偏研究平台，从模型到实盘还得自己补工程。",
      "专业", "https://github.com/microsoft/qlib"),
    R("framework", "backtrader", "最经典的事件驱动回测框架",
      "https://www.backtrader.com/", ["开源", "GPL", "经典"], "第一次学回测、想搞懂事件驱动机制",
      "教程最多、上手最快，佣金滑点都能自定义，是很多人的回测启蒙。注意主仓库长期未更新，新项目先评估依赖兼容性。",
      "入门", "https://github.com/mementum/backtrader"),
    R("framework", "vectorbt", "向量化回测，一次跑上千组参数",
      "https://vectorbt.dev/", ["开源", "参数寻优"], "做参数扫描、敏感性分析、批量回测",
      "用数组运算把大量参数组合一起算，速度极快，是参数寻优利器。部分高级功能在 PRO 版，内存占用要留意。",
      "进阶", "https://github.com/polakowo/vectorbt"),
    R("framework", "RQAlpha", "米筐开源的 A 股回测与模拟交易框架",
      "https://github.com/ricequant/rqalpha", ["开源", "非商用"], "要 A 股规则还原度高、用 Mod 机制扩展",
      "A 股交易规则还原细致，Mod 机制方便扩展数据源和撮合。许可证仅限非商业使用，商用需另行授权。",
      "进阶", "https://github.com/ricequant/rqalpha"),
    R("framework", "NautilusTrader", "Rust 内核的高性能交易引擎",
      "https://nautilustrader.io/", ["开源", "LGPL", "低延迟"], "想回测与实盘共用同一套代码、追求性能",
      "三万多星，Rust 内核、Python 写策略，回测和实盘共用代码路径。性能和架构都强，学习曲线也陡。",
      "专业", "https://github.com/nautechsystems/nautilus_trader"),
    R("framework", "LEAN", "QuantConnect 的开源多资产交易引擎",
      "https://www.quantconnect.com/", ["开源", "多资产"], "做跨市场策略、想用云回测",
      "模块化设计，Python 与 C# 都能写策略，股票期权期货加密货币都支持。强项在海外市场，A 股不是其重点。",
      "专业", "https://github.com/QuantConnect/Lean"),
    R("framework", "QuantStats", "策略绩效分析与可视化工具",
      "https://github.com/quantstats/quantstats", ["开源", "MIT", "绩效"], "回测做完后要出规范的绩效报告",
      "几行代码生成夏普、回撤、月度收益等完整报告图，和各种回测框架配合用。让你的回撤分析不再靠手写表格。",
      "入门", "https://github.com/quantstats/quantstats"),

    R("platform", "聚宽 JoinQuant", "网页端 A 股研究与回测平台",
      "https://www.joinquant.com/", ["在线", "免费额度"], "入门快速验证想法、不想配环境",
      "开箱即用，社区策略多，A 股数据齐全。近期服务状态有变动传闻，使用前先看官网公告，别把生产流程压在单一平台上。",
      "入门"),
    R("platform", "米筐 RiceQuant", "网页端 Python 投研与回测平台",
      "https://www.ricequant.com/", ["在线", "部分付费"], "做多因子、系统性投研",
      "回测引擎严谨、数据质量好、多资产支持。API 变动较频繁，老策略升级时要留出改代码的时间。",
      "进阶"),
    R("platform", "BigQuant", "AI 量化投研平台，主打机器学习选股",
      "https://bigquant.com/", ["在线", "AI"], "想用 AutoML 挖因子、不搭训练环境",
      "可视化加 Python，自带 AutoML 与 NLP 因子挖掘，社区版免费。高级功能和实盘部署服务器要付费。",
      "进阶"),
    R("platform", "优矿 Uqer", "通联数据旗下的量化投研平台",
      "https://uqer.datayes.com/", ["在线", "基本面"], "做基本面量化、需要扎实财务数据",
      "券商系数据扎实，基本面因子和回测框架成熟。偏机构取向，个人用户的免费额度有限。",
      "进阶"),
    R("platform", "果仁网", "零代码可视化选股与回测",
      "https://www.guorn.com/", ["在线", "零代码"], "完全不写代码、想先建立量化思维",
      "网页拖拽就能选股回测，上手最快，适合纯新手体验策略逻辑。深度定制能力有限，进阶后要转向代码框架。",
      "入门"),

    R("trading", "迅投 QMT / miniQMT", "券商提供的本地量化交易终端",
      "https://www.thinktrader.net/", ["券商", "需门槛"], "要本地跑策略并自动下单、重视策略私密性",
      "策略和行情留在本地、自由度极高，支持 Python 和 VBA。需要保持电脑开机，通常有资产门槛（常见约十万，以开户券商为准）。",
      "进阶"),
    R("trading", "PTrade", "券商提供的云端量化交易终端",
      "", ["券商", "云端"], "不想本地常开机、要策略 7×24 自动执行",
      "策略上传云端自动运行，不用自己维护机器，是上班族友好方案。代码存在券商机房，私密性弱于本地 QMT，同样有资产门槛。",
      "入门"),
    R("trading", "CTP 接口", "国内期货程序化交易的事实标准接口",
      "http://www.shfe.com.cn/", ["期货", "接口"], "做期货策略、想对接期货公司柜台",
      "期货程序化的事实标准，vnpy 等主流框架都原生支持。只面向期货，需向期货公司申请开通，普通股票账户用不上。",
      "专业"),

    R("learn", "《主动投资组合管理》", "Grinold 与 Kahn 的组合构建经典",
      "https://search.douban.com/book/subject_search?search_text=主动投资组合管理", ["书", "组合构建"],
      "想系统理解 alpha 模型、风险模型、信息比",
      "把主动收益的来源和组合构建方法讲成一套严密框架，是进阶必读。数学门槛高，没有统计基础读起来会很吃力。",
      "专业"),
    R("learn", "《金融机器学习进展》", "López de Prado 讲量化研究里的统计陷阱",
      "https://search.douban.com/book/subject_search?search_text=金融机器学习进展", ["书", "机器学习"],
      "已经会写策略、但担心过拟合和回测失真",
      "重点讲金融数据的交叉验证、标签法和过拟合，直击量化研究最常见的坑。需要工程和统计双重基础。",
      "专业"),
    R("learn", "《打开量化投资的黑箱》", "Rishi Narang 用通俗语言讲清量化策略",
      "https://search.douban.com/book/subject_search?search_text=打开量化投资的黑箱", ["书", "入门"],
      "想建立对量化策略的整体认知",
      "不堆公式，把量化策略怎么运作、怎么评估讲得很清楚，适合入门时先建立全局视角。",
      "入门"),
    R("learn", "《量化投资：策略与技术》", "丁鹏的国内量化系统性著作",
      "https://search.douban.com/book/subject_search?search_text=量化投资策略与技术", ["书", "A股"],
      "想读一本贴合国内市场的中文系统教材",
      "国内较早系统梳理量化策略与实现技术的中文书，覆盖面广。案例基于早期 A 股市场，重点看思路而非照搬代码。",
      "入门"),
    R("learn", "AI 量化导航", "专门做量化工具对比与选型的导航站",
      "https://www.aiquantnav.com/", ["导航", "工具对比"], "想在众多平台和框架之间做选择",
      "把量化平台、回测框架按收费、许可、维护状态做了横向对比，star 数与提交状态每日更新。和本站互补：它帮你选型，本站帮你算指标。",
      "入门"),
]

LEVEL_CLASS = {"入门": "lv-begin", "进阶": "lv-mid", "专业": "lv-pro"}

def render_resources():
    ld_items = []
    for i, r in enumerate(RESOURCES, 1):
        ld_items.append({
            "@type": "ListItem", "position": i,
            "item": {"@type": "Thing", "name": r["name"], "url": r["url"] or SITE + "/resources.html"},
        })
    jsonld = {
        "@context": "https://schema.org", "@type": "CollectionPage",
        "name": "投资资源库", "description": "A股量化数据源、回测框架、研究平台、实盘终端与学习资源的精选索引，每条附原创点评。",
        "url": SITE + "/resources.html",
        "mainEntity": {"@type": "ItemList", "itemListElement": ld_items},
    }
    nav = "".join(
        '<a class="res-chip" href="#%s">%s <span>%d</span></a>'
        % (key, htmllib.escape(title), len([r for r in RESOURCES if r["cat"] == key]))
        for key, title, _ in RESOURCE_CATS
    )
    sections = []
    for key, title, desc in RESOURCE_CATS:
        items = [r for r in RESOURCES if r["cat"] == key]
        sections.append('<section class="res-section" id="%s">' % key)
        sections.append('<h2 class="cat-title">%s <span class="res-count">%d 个</span></h2>' % (htmllib.escape(title), len(items)))
        sections.append('<p class="res-cat-desc">%s</p>' % htmllib.escape(desc))
        sections.append('<div class="res-grid">')
        for r in items:
            tags = "".join('<span class="res-tag">%s</span>' % htmllib.escape(t) for t in r["tags"])
            links = '<a class="res-link primary" href="%s" target="_blank" rel="noopener">访问官网 ↗</a>' % r["url"]
            if r["repo"]:
                links += '<a class="res-link" href="%s" target="_blank" rel="noopener">GitHub ↗</a>' % r["repo"]
            haystack = htmllib.escape(r["name"] + " " + r["meta"] + " " + " ".join(r["tags"]) + " " + r["audience"])
            sections.append(
                '<article class="res-card" data-name="%s">'
                '<div class="res-head"><h3>%s</h3><span class="res-level %s">%s</span></div>'
                '<p class="res-meta">%s</p>'
                '<div class="res-tags">%s</div>'
                '<div class="res-detail"><div><span class="res-label">适合谁</span><p>%s</p></div>'
                '<div><span class="res-label">本站点评</span><p>%s</p></div></div>'
                '<div class="res-links">%s</div>'
                '</article>'
                % (haystack, htmllib.escape(r["name"]), LEVEL_CLASS[r["level"]], htmllib.escape(r["level"]),
                   htmllib.escape(r["meta"]), tags, htmllib.escape(r["audience"]),
                   htmllib.escape(r["review"]), links)
            )
        sections.append('</div></section>')
    head = ('<!DOCTYPE html>\n<html lang="zh-CN">\n<head>\n<meta charset="UTF-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1.0">\n'
            '<title>投资资源库 - A股数据源、回测框架与量化学习资源精选</title>\n'
            '<meta name="description" content="精选 %d 个 A 股量化资源：AKShare、Tushare、vnpy、Qlib、backtrader 等数据源与回测框架，聚宽、米筐等研究平台，QMT、PTrade 实盘终端，以及量化书单。每条附适合人群与原创点评。">\n'
            '<link rel="canonical" href="%s/resources.html">\n'
            '<link rel="stylesheet" href="styles.css">\n'
            '<script type="application/ld+json">%s</script>\n'
            '</head>\n<body>\n'
            '<header class="site-header"><div class="container header-inner">'
            '<a href="index.html" class="logo"><span class="logo-mark">工</span>实用工具箱</a>'
            '<span class="header-links"><a href="index.html" class="back-link">工具列表</a>'
            '<a href="resources.html" class="back-link current">投资资源库</a>'
            '<a href="articles.html" class="back-link">投资指南</a>'
            '<a href="en/index.html" class="back-link lang-switch" title="English version">EN</a></span>'
            '</div></header>\n<main class="container">\n'
            '<section class="hero">'
            '<h1>投资资源库</h1>'
            '<p>%d 个精选资源，按数据源、回测框架、研究平台、实盘终端与学习资料分类。每条都写清适合谁、亮点和坑，不是简单的链接堆砌。</p>'
            '<input type="text" id="resSearch" class="search-box" placeholder="搜索资源，例如 AKShare、回测、免费、实盘…">'
            '</section>\n'
            '<section class="trust-note">'
            '<strong>收录说明</strong>'
            '<span>本站与所列项目无合作关系，不构成投资建议。收费、许可与维护状态以各项目官方页面为准；文中星标数为 2026 年底调研快照，可能随时间变化，选型前请自行复核。</span>'
            '</section>\n'
            '<nav class="res-nav">%s</nav>\n'
            '<div id="resCatalog">%s</div>\n'
            '<div id="resEmpty" class="empty-hint" style="display:none">没有匹配的资源，换个关键词试试。</div>\n'
            '</main>\n'
            '<footer class="site-footer">实用工具箱 · 工具本地运行，资源库只做导航，不收集你的任何数据</footer>\n'
            % (len(RESOURCES), SITE, json.dumps(jsonld, ensure_ascii=False), len(RESOURCES), nav, "".join(sections))
    )
    js = r'''
<script>
const inp=document.getElementById("resSearch"),catalog=document.getElementById("resCatalog"),empty=document.getElementById("resEmpty");
inp.addEventListener("input",()=>{const kw=inp.value.trim().toLowerCase();let total=0;
  catalog.querySelectorAll(".res-card").forEach(c=>{const hit=c.dataset.name.toLowerCase().includes(kw);
    c.style.display=hit?"":"none";if(hit)total++;});
  catalog.querySelectorAll(".res-section").forEach(sec=>{const any=[...sec.querySelectorAll(".res-card")].some(c=>c.style.display!=="none");
    sec.style.display=any?"":"none";});
  document.querySelectorAll(".res-nav .res-chip").forEach(chip=>{const sec=document.getElementById(chip.getAttribute("href").slice(1));
    chip.style.display=sec&&sec.style.display!=="none"?"":"none";});
  empty.style.display=total?"none":"block";});
</script>
</body>
</html>
'''
    return head + js


# ===================== 投资指南文章（SEO 长尾内容层） =====================
ARTICLES = []

def A(**kw):
    ARTICLES.append(kw)

A(
  id="a-stock-data-sources", name="A股数据源怎么选",
  title="A股数据源怎么选（2026）：AKShare、Tushare、BaoStock、Wind 对比",
  description="做 A 股量化，数据从哪来？对比 AKShare、Tushare、BaoStock、Wind、Choice 等主流数据源的免费额度、数据质量与适用场景，并给出个人量化投资者的组合建议。",
  h1="A股数据源怎么选：主流渠道对比与组合建议",
  lead="数据是量化的地基。这篇文章把常见的 A 股数据源按免费/付费、规范度、适用场景讲清楚，帮你少走弯路。",
  keywords="A股数据源, 股票数据接口, AKShare, Tushare, BaoStock, 量化数据",
  date="2026-12-13",
  sections=[
    ("为什么数据源是量化的第一道关",
     r'''<p>回测结果可信与否，先取决于数据对不对。价格有没有复权、停牌股有没有被错误算进可交易池、财务数据的公布日期有没有用未来函数——这些问题是策略层面几乎无法补救的。换句话说，<strong>垃圾数据上的精致回测，只是更精致的垃圾</strong>。</p>
<p>新手最常见的错误，是拿一个数据源跑出的结论当真理，却没意识到这个源在除权日、ST 股、退市股处理上有自己的规则。可靠的做法，是用两个独立数据源交叉验证关键结论，尤其是涉及长期收益和个股历史的判断。</p>'''),
    ("四类数据源，各自的定位",
     r'''<p>把常见渠道按获取成本和使用门槛分成四类，选择就清晰多了：</p>
<table class="article-table"><thead><tr><th>类型</th><th>代表</th><th>适合谁</th><th>主要代价</th></tr></thead><tbody>
<tr><td>免费开源库</td><td>AKShare、BaoStock</td><td>个人量化、零成本起步</td><td>免费源偶有波动，需自己校验</td></tr>
<tr><td>规范接口</td><td>Tushare Pro</td><td>要结构化、稳定数据</td><td>高级接口需积分或付费</td></tr>
<tr><td>专业终端</td><td>Wind、Choice</td><td>机构投研、权威数据</td><td>价格高，个人不划算</td></tr>
<tr><td>在线平台</td><td>聚宽、米筐、BigQuant</td><td>不想配环境、快速验证</td><td>深度定制受限、依赖平台</td></tr>
</tbody></table>
<p>对个人投资者，我的建议是<strong>「一个免费源 + 一个校验源」起步</strong>：用 AKShare 拿数据的广度，用 BaoStock 交叉验证日线和复权，等确实需要更细的字段再考虑 Tushare 的付费档。专业终端只有在你明确需要权威口径、且能承担费用时才值得。</p>'''),
    ("三个容易踩的坑",
     r'''<ul class="article-list">
<li><strong>复权方式不统一</strong>：前复权、后复权、不复权算出的收益率完全不同。回测一律用后复权或复权因子还原真实收益，别混用。</li>
<li><strong>未来函数</strong>：财务数据要用「公告日」而不是「报告期」对齐，否则你会用还没公布的信息做交易，回测结果虚高得离谱。</li>
<li><strong>幸存者偏差</strong>：只取当前还上市的股票做回测，等于自动剔除了退市和长期停牌的输家，收益会被系统性高估。</li>
</ul>
[[TOOL:drawdown]][[TOOL:annual-return]]'''),
    ("拿到数据之后，怎么验证策略质量",
     r'''<p>数据备齐后，别只看累计收益。至少同时看三个指标：<strong>年化收益</strong>衡量赚钱效率，<strong>最大回撤</strong>衡量最坏体验，<strong>夏普比率</strong>衡量单位风险的回报。三者一起看，才不会把「靠一次重仓押中」误当成好策略。</p>'''),
  ],
  faq=[
    ("免费的 AKShare 数据够用吗？", "学习和个人研究完全够用，品类是免费库里最广的。但它依赖上游公开接口，偶尔会波动。涉及重要结论时，建议用 BaoStock 等第二个源交叉验证后再用。"),
    ("Tushare 为什么要积分？", "Tushare Pro 用积分控制高级接口的调用权限，基础数据免费。积分可通过注册、贡献、邀请等获得，高级字段则需要付费或达到积分门槛。接入前先确认你需要的字段属于哪一档。"),
    ("Wind 值得个人买吗？", "除非你有明确的专业需求且有预算，否则不值得。个人量化用免费源加校验源的组合，性价比高得多。"),
    ("回测用什么复权方式？", "回测建议用后复权或复权因子还原真实收益，保证收益率计算连续。做技术分析画图时常用前复权。关键是全程口径一致，不要混用。"),
  ],
  tool_ids=["drawdown", "annual-return"],
  res_cats=["data"],
  related=["max-drawdown-guide", "backtrader-vs-vnpy"],
)

A(
  id="max-drawdown-guide", name="最大回撤怎么算",
  title="什么是最大回撤？含义、公式与 Python 计算方法",
  description="最大回撤是量化回测最核心的风险指标。本文用通俗语言讲清最大回撤的含义、计算公式、Python 实现方法，以及它和波动率的区别。",
  h1="最大回撤是什么，为什么它比波动率更真实",
  lead="同样年化 20%，有人一路平稳，有人先亏 40% 再涨回来——最大回撤就是用来区分这两种体验的指标。",
  keywords="最大回撤, 最大回撤计算, max drawdown, 回撤率, 最大回撤 Python",
  date="2026-12-13",
  sections=[
    ("最大回撤是什么",
     r'''<p>最大回撤（Max Drawdown，简称 MDD）指净值曲线从历史最高点回落到最低点的最大跌幅。它回答一个非常实际的问题：<strong>如果我在这段时间一直持有，最坏会亏多少？</strong></p>
<p>它的计算公式是：在任意时点 t，回撤 = 净值(t) / 此前最高净值 − 1；最大回撤就是整个序列里这个值为负得最狠的那一次。注意「此前最高净值」是动态的——净值创新高后，回撤的基准也随之抬高。</p>'''),
    ("为什么它比波动率贴近真实体验",
     r'''<p>波动率衡量的是收益的离散程度，它把上涨和下跌同等看待。但投资者真正难受的只有下跌。两只基金可能有相同的年化波动率，一只最大回撤 8%，另一只 35%——后者在下跌途中几乎没人拿得住。</p>
<p>所以看策略时，最大回撤往往比波动率更能预测「你能不能坚持执行」。一个回撤 40% 的策略，即使长期年化漂亮，绝大多数人在实盘中会在底部附近割掉。</p>
[[TOOL:drawdown]]'''),
    ("Python 怎么算最大回撤",
     r'''<p>核心思路是遍历净值序列，持续记录历史峰值，并计算每个点相对峰值的回撤，取其中的最小值：</p>
<pre><code>def max_drawdown(nav):
    peak = nav[0]
    mdd = 0.0
    for x in nav:
        if x &gt; peak:
            peak = x
        dd = x / peak - 1
        if dd &lt; mdd:
            mdd = dd
    return mdd  # 负值，例如 -0.35 表示最大回撤 35%</code></pre>
<p>如果要给出回撤发生区间，只需额外记录触发最大回撤时的峰值位置和谷值位置。本站的最大回撤工具就是这么算的，还额外给出「是否已经收复前高」——这能帮你判断这次回撤是否真的结束了。</p>'''),
    ("怎么看懂回撤结果",
     r'''<p>单看最大回撤的数字意义有限，要结合三点看：<strong>持续时间</strong>（回撤了多久，越长越考验心态）、<strong>是否收复</strong>（没收复说明策略可能失效）、<strong>发生阶段</strong>（是系统性熊市还是策略自身的缺陷）。一个策略的最大回撤如果发生在市场普跌期且很快收复，通常可以接受；如果发生在震荡市且长期不收复，就要警惕。</p>
[[RES:framework]]'''),
  ],
  faq=[
    ("最大回撤越小越好吗？", "不一定。压低回撤通常要牺牲收益，关键是看「收益/回撤比」，比如 Calmar 比率（年化收益 ÷ 最大回撤）。一个年化 5%、回撤 2% 的策略未必比年化 20%、回撤 10% 的差。"),
    ("回撤和波动率有什么区别？", "波动率描述收益的离散程度，上涨下跌都算；回撤只描述从高点到低点的实际亏损幅度。相同波动率下，回撤可以差别很大。"),
    ("最大回撤能预测未来亏损吗？", "不能。它是历史统计量，代表过去发生过的最坏情况。未来可能出现更深的回撤，所以仓位管理不能只按历史最大回撤设计。"),
    ("净值序列顺序有要求吗？", "有，必须按时间从早到晚排列。顺序错了，历史峰值的关系就乱了，结果没有意义。"),
  ],
  tool_ids=["drawdown"],
  res_cats=["framework"],
  related=["cagr-explained", "a-stock-data-sources"],
)

A(
  id="a-stock-trading-fees", name="A股交易费用怎么算",
  title="A股交易费用怎么算：佣金、印花税、过户费与保本价一次讲清",
  description="A股买卖一次到底要交多少手续费？本文拆解佣金（含最低5元门槛）、印花税（单向卖出）、过户费的计算方式，并教你算出保本价。",
  h1="A股交易费用怎么算：三项费用与保本价",
  lead="费率看着只有万分之几，但高频交易或小额买单下，成本会悄悄吃掉你的收益。这篇把它算明白。",
  keywords="A股交易费用, 股票手续费怎么算, 印花税, 佣金最低5元, 过户费, 保本价",
  date="2026-12-13",
  sections=[
    ("A股交易的三项费用",
     r'''<p>多数人只知道「佣金」，实际一次完整买卖涉及三项费用：</p>
<ul class="article-list">
<li><strong>佣金</strong>：买卖双向都收，按成交额乘以佣金率。多数券商规定单笔不足 5 元按 5 元收——这就是小额交易的隐形杀手。</li>
<li><strong>印花税</strong>：只在卖出时收，当前费率是成交额的万分之 5。买入不收，这是它与佣金最大的区别。</li>
<li><strong>过户费</strong>：买卖双向都收，费率约为万分之 0.1，金额通常很小但也要计入。</li>
</ul>
<p>券商佣金率各家不同，常见在万 2.5 上下，可联系客户经理调整。费率虽小，来回一次的成本大约是成交额的万分之 6 到万分之 7，对高频策略是显著侵蚀。</p>'''),
    ("为什么小额交易的实际费率更高",
     r'''<p>假设佣金率万 2.5，买入 2000 元的股票，按比例算佣金只有 0.5 元，但因为有「最低 5 元」门槛，实际按 5 元收——等于按万 25 收，是标称费率的十倍。这就是小额频繁交易最容易被忽视的成本。</p>
<p>量化回测如果不计这笔费用，小资金、高换手策略的回测收益会明显虚高。真实核算时一定要把最低佣金门槛写进去。</p>
[[TOOL:trade-fee]]'''),
    ("保本价怎么算",
     r'''<p>保本价是让卖出净额恰好等于买入总成本的卖出价，它把买入和卖出的全部费用都算了进去。粗略估算：如果买入总成本是 C（含买入佣金和过户费），股数是 Q，往返的综合费率约为 r，那么保本价约为 C ÷ [Q × (1 − r)]。精确计算要综合考虑最低佣金门槛和印花税，本站的 A 股交易费用工具已经帮你算好了。</p>'''),
    ("对量化回测的启示",
     r'''<p>回测里设置交易成本时，别只填一个佣金率就完事。至少要：双向佣金加最低门槛、卖出印花税、双向过户费，以及买卖价差和滑点。否则高换手策略的回测结果几乎没有参考价值。做完回测后，用最大回撤工具看看扣费后的真实体验。</p>
[[TOOL:drawdown]]'''),
  ],
  faq=[
    ("印花税买卖都收吗？", "不是。A 股印花税只在卖出时按成交额的万分之 5 收取，买入不收。2023 年 8 月起税率已减半，具体以最新政策为准。"),
    ("为什么有最低 5 元佣金？", "多数券商规定单笔佣金不足 5 元按 5 元收，这是行业惯例。小额交易因此实际费率远高于标称费率。"),
    ("保本价是什么意思？", "保本价是让卖出净额恰好等于买入总成本的卖出价，已把买入和卖出的全部费用算进去。卖价高于它才真正盈利。"),
    ("费率会变吗？", "佣金率可与券商协商调整，印花税由政策决定会变动。本工具把费率做成可填参数，就是为了方便你按实际情况修改。"),
  ],
  tool_ids=["trade-fee", "drawdown"],
  res_cats=[],
  related=["max-drawdown-guide", "cagr-explained"],
)

A(
  id="cagr-explained", name="年化收益率怎么算",
  title="年化收益率 CAGR 怎么算？和累计收益率有什么区别",
  description="年化收益率（CAGR）是怎么算出来的？本文讲清 CAGR 公式、自然日与交易日口径的选择，以及它和累计收益率、最大回撤的关系。",
  h1="年化收益率 CAGR：公式、口径与误区",
  lead="同样赚 20%，用一年和用三年完全不同。年化收益就是把不同期限的收益拉到同一把尺子上。",
  keywords="年化收益率, CAGR, 复合年增长率, 年化收益率计算公式, 累计收益率",
  date="2026-12-13",
  sections=[
    ("CAGR 是什么",
     r'''<p>CAGR（Compound Annual Growth Rate，复合年增长率）表示一项投资在考虑复利的情况下，平均每年的增长率。它的公式是：</p>
<pre><code>CAGR = (期末净值 / 期初净值) ^ (年数分母 / 实际天数) − 1</code></pre>
<p>如果按自然日算，年数分母取 365；按交易日算则取 252。比如净值从 1 涨到 1.35，用了 365 天，年化就是 35%。用它可以直接比较一个三个月的策略和一个三年的策略谁更有效率。</p>'''),
    ("累计收益率和年化收益率的区别",
     r'''<p>累计收益率告诉你「一共赚了多少」，年化收益率告诉你「平均每年赚多少」。一个三年赚 60% 的策略，累计收益 60%，年化只有约 17%；另一个半年赚 30% 的策略，累计只有 30%，年化却高达约 69%。只看累计会误判策略效率。</p>
[[TOOL:annual-return]]'''),
    ("自然日还是交易日",
     r'''<p>两种口径都对，关键是<strong>全程一致</strong>。用自然日（365）计算简单直观，适合给出日历意义上的年化；用交易日（252）计算更贴合实际交易机会，做日内或高频策略时更常用。和别人比较业绩时，先确认对方用的是哪种口径，否则数字对不上。</p>'''),
    ("CAGR 的局限：它不反映风险",
     r'''<p>CAGR 只看起点和终点，完全不体现中间过程。净值可以先腰斩再涨回来，年化依然漂亮，但持有体验极差。所以看策略一定要把年化和最大回撤放在一起：年化高、回撤小才是真的好；年化高但回撤巨大，可能是靠承担极端风险换来的。</p>
[[TOOL:drawdown]][[RES:framework]]'''),
  ],
  faq=[
    ("用自然日还是交易日？", "默认用自然日（365 天/年），直观易比较。按交易日口径时把分母改为 252 并把天数填实际交易日数，关键是口径一致。"),
    ("净值可以是负数吗？", "不行。复合年增长要求净值大于 0，否则幂运算没有数学意义。量化净值一般从 1 开始。"),
    ("CAGR 能反映风险吗？", "不能。它只看起点和终点，必须结合最大回撤、波动率一起看，才能判断收益的含金量。"),
    ("年化收益率越高越好吗？", "在不考虑风险的前提下是的，但高年化往往伴随高回撤。关键看风险调整后收益，比如夏普比率和 Calmar 比率。"),
  ],
  tool_ids=["annual-return", "drawdown"],
  res_cats=["framework"],
  related=["max-drawdown-guide", "a-stock-data-sources"],
)

A(
  id="backtrader-vs-vnpy", name="backtrader 和 vnpy 怎么选",
  title="backtrader 和 vnpy 有什么区别？量化框架怎么选",
  description="backtrader 和 vnpy 是国内量化最常被提到的两个开源框架。本文对比它们的定位、上手难度、回测与实盘能力，帮你按需求选择。",
  h1="backtrader 与 vnpy：两个框架，其实不在一个赛道",
  lead="很多人问「backtrader 和 vnpy 哪个好」，其实它们解决的问题不同——选错方向，学半天也不对路。",
  keywords="backtrader vnpy 对比, 量化回测框架, vnpy backtrader 区别, 量化框架推荐",
  date="2026-12-13",
  sections=[
    ("核心定位不同",
     r'''<p><strong>backtrader 是回测框架</strong>：专注把策略在历史数据上跑起来，事件驱动机制清晰，佣金滑点都能自定义，教程极多，是很多人的回测启蒙。它的目标是「验证策略想法」。</p>
<p><strong>vnpy（VeighNa）是交易框架</strong>：目标是接真实账户做实盘，CTP 等国内交易接口齐全，覆盖期货和证券，还带多因子机器学习模块。它的目标是「把策略跑在真实市场」。</p>
<p>所以问题的正确问法不是「谁更好」，而是「你现在要做什么」：先验证想法用 backtrader，要接实盘用 vnpy。</p>'''),
    ("上手难度与维护状态",
     r'''<p>backtrader 上手最快，几十行代码就能跑一个均线策略，但要注意它的主仓库长期未更新，新项目要先评估与当前 Python 环境的兼容性。vnpy 功能强大但环境配置更折腾，Windows 下更容易上手，社区活跃、迭代也更勤。</p>
[[TOOL:drawdown]][[RES:framework]]'''),
    ("怎么选：按你的阶段来",
     r'''<ul class="article-list">
<li><strong>刚学回测</strong>：从 backtrader 或果仁网起步，先搞懂策略逻辑和事件驱动机制。</li>
<li><strong>做参数寻优</strong>：vectorbt 的向量化回测更适合批量扫描参数。</li>
<li><strong>做 AI 选股</strong>：Qlib 提供了从数据到模型训练的完整流程。</li>
<li><strong>要接实盘</strong>：vnpy 或券商提供的 QMT/PTrade，看你更看重本地自由度还是云端省心。</li>
</ul>
<p>很多人的路径是：先用 backtrader 验证策略，成熟后把逻辑迁到 vnpy 接实盘。两套都学不算重复，因为它们本来就分工不同。</p>'''),
  ],
  faq=[
    ("backtrader 还在维护吗？", "主仓库长期未更新，但代码仍可用、教程丰富。新项目要先确认它与你使用的 Python 版本和依赖兼容，必要时用社区维护的分支。"),
    ("vnpy 适合新手吗？", "功能全面但环境配置较复杂，新手可以先从回测框架入手，等要接实盘时再上 vnpy。Windows 下上手相对容易。"),
    ("回测和实盘能用同一套代码吗？", "传统做法要重写一遍。NautilusTrader 这类框架的卖点就是回测与实盘共用代码路径，但学习曲线更陡。"),
    ("一定要用框架吗？", "策略简单时可以直接用 pandas 手写回测，灵活且透明。框架的价值在数据管理、撮合规则、绩效统计和实盘对接。"),
  ],
  tool_ids=["drawdown"],
  res_cats=["framework", "trading"],
  related=["quant-backtest-frameworks", "a-stock-data-sources"],
)

A(
  id="quant-backtest-frameworks", name="量化回测框架怎么选",
  title="2026 主流量化回测框架对比：backtrader、vectorbt、Qlib、RQAlpha",
  description="backtrader、vectorbt、Qlib、RQAlpha、NautilusTrader、LEAN 六大开源量化回测框架横向对比：定位、许可、维护状态与适用场景。",
  h1="主流量化回测框架横向对比",
  lead="事件驱动还是向量化？本地研究还是实盘一体？六个框架，按你的真实需求对号入座。",
  keywords="量化回测框架, backtrader, vectorbt, Qlib, RQAlpha, 回测框架对比",
  date="2026-12-13",
  sections=[
    ("先分清两种回测范式",
     r'''<p><strong>事件驱动</strong>按时间逐根 K 线推进，逐笔撮合，贴近真实交易流程，容易处理滑点、委托、资金管理，但速度较慢。backtrader、vnpy、RQAlpha 属于这类。</p>
<p><strong>向量化回测</strong>用数组运算一次性算完整个序列，速度极快，适合参数扫描和敏感性分析，但难以精确模拟订单簿细节。vectorbt 是代表。</p>
<p>做策略逻辑验证，事件驱动更真实；做参数寻优，向量化更高效。很多人两者都用。</p>'''),
    ("六个框架横向对比",
     r'''<table class="article-table"><thead><tr><th>框架</th><th>范式</th><th>许可</th><th>适合场景</th></tr></thead><tbody>
<tr><td>backtrader</td><td>事件驱动</td><td>GPL</td><td>入门学回测，教程最多</td></tr>
<tr><td>vectorbt</td><td>向量化</td><td>开源/PRO</td><td>批量参数寻优，速度快</td></tr>
<tr><td>Qlib</td><td>研究平台</td><td>MIT</td><td>机器学习选股、因子挖掘</td></tr>
<tr><td>RQAlpha</td><td>事件驱动</td><td>非商用</td><td>A 股规则还原度高</td></tr>
<tr><td>NautilusTrader</td><td>事件驱动</td><td>LGPL</td><td>回测实盘共用代码，高性能</td></tr>
<tr><td>LEAN</td><td>事件驱动</td><td>开源</td><td>多资产、云回测，海外为主</td></tr>
</tbody></table>
<p>要特别留意<strong>许可条款</strong>：RQAlpha 仅限非商业使用，商用需另行授权；vectorbt 部分高级功能在 PRO 版。选型前先看清楚，别踩坑。</p>
[[RES:framework]]'''),
    ("我的建议路径",
     r'''<p>从 backtrader 起步理解回测机制，需要批量调参时加一个 vectorbt，做 A 股精细化规则时试 RQAlpha，做机器学习选股上 Qlib，最终要实盘再考虑 vnpy 或 NautilusTrader。别一上来就挑最复杂的框架，先让策略逻辑跑通更重要。</p>
[[TOOL:drawdown]]'''),
  ],
  faq=[
    ("量化新手该从哪个框架开始？", "backtrader 或果仁网。前者能学懂事件驱动回测机制，后者零代码先建立策略思维。等有了具体需求再换更专的框架。"),
    ("向量化回测为什么快？", "它把整个序列变成数组一次性运算，避免了逐根 K 线的 Python 循环，所以能一次跑上千组参数。代价是难以精确模拟订单细节。"),
    ("RQAlpha 能商用吗？", "其开源许可证仅限非商业使用。商业用途需要向米筐另行申请授权，使用时务必确认。"),
    ("回测结果可信吗？", "取决于数据和回测设置。要计入交易成本、滑点，避免未来函数和幸存者偏差。跑完后用最大回撤、年化等指标交叉检查。"),
  ],
  tool_ids=["drawdown"],
  res_cats=["framework"],
  related=["backtrader-vs-vnpy", "a-stock-data-sources"],
)

A(
  id="base64-chinese-garbled", name="Base64 中文乱码",
  title="Base64 中文乱码怎么解决？UTF-8 编码原理与正确做法",
  description="中文转 Base64 后解码乱码？原因是编码不一致。本文讲清 Base64 与 UTF-8 的关系，给出 JavaScript、Python 的正确处理方式。",
  h1="Base64 中文乱码的原因与解决",
  lead="「你好」编码成 Base64 再解出来变成乱码——九成是编码环节出了问题，这篇帮你彻底搞懂。",
  keywords="base64 中文乱码, base64 utf8, 中文转base64, base64编码解码",
  date="2026-12-13",
  sections=[
    ("Base64 只认字节，不认字符",
     r'''<p>Base64 的作用是把二进制字节转成 ASCII 字符串，它本身不区分「中文还是英文」。所谓中文乱码，几乎都是因为编码和解码用了不同的字符集：编码时按 UTF-8 转成字节，解码时却按 GBK 或其他方式还原，自然就乱了。</p>
<p>正确做法只有一个原则：<strong>编码和解码必须用同一种字符集，现在的事实标准是 UTF-8</strong>。一个中文字符在 UTF-8 下占 3 个字节，所以编码后长度大约是原来的三倍，这是正常的。</p>'''),
    ("正确的实现方式",
     r'''<p>JavaScript 里要先用 TextEncoder 把字符串转成 UTF-8 字节，再转 Base64；解码时反过来：</p>
<pre><code>// 编码
const bytes = new TextEncoder().encode("你好");
const b64 = btoa(String.fromCharCode(...bytes));
// 解码
const bin = atob(b64);
const text = new TextDecoder().decode(Uint8Array.from(bin, c =&gt; c.charCodeAt(0)));</code></pre>
<p>Python 里则显式指定 encoding：</p>
<pre><code>import base64
b64 = base64.b64encode("你好".encode("utf-8")).decode("ascii")
text = base64.b64decode(b64).decode("utf-8")</code></pre>
[[TOOL:base64]]'''),
    ("几个常见误区",
     r'''<ul class="article-list">
<li><strong>Base64 不是加密</strong>：任何人都能解码，别用它保护密码或敏感信息。</li>
<li><strong>URL 里要用 URL-safe 变体</strong>：标准 Base64 的 + 和 / 在 URL 中有特殊含义，传输时要换成 - 和 _，或先做 URL 编码。</li>
<li><strong>解码失败多是字符串被截断或含空格</strong>：复制时确认完整，去掉多余空白。</li>
</ul>'''),
  ],
  faq=[
    ("为什么中文编码后是一串看不懂的字符？", "这是正常的。中文经 UTF-8 编码成多个字节，再转成 Base64 就变成 ASCII 字符串，解码时会按同样的字符集还原。"),
    ("Base64 能用来加密吗？", "不能。Base64 只是编码，任何人都能解码。真正保护数据请用 AES 等加密算法。"),
    ("解码失败是什么原因？", "常见原因是字符串不完整、含非法字符或被截断。确认复制完整、去掉多余空白后再试。"),
    ("URL 参数里的 Base64 要注意什么？", "标准 Base64 含 + 和 /，在 URL 中有特殊含义。应使用 URL-safe 变体（把 + / 换成 - _），或先做一次 URL 编码。"),
  ],
  tool_ids=["base64", "url"],
  res_cats=[],
  related=["json-format-tips", "a-stock-data-sources"],
)

A(
  id="json-format-tips", name="JSON 格式化与校验",
  title="JSON 格式化与校验：常见语法错误与在线工具用法",
  description="JSON 格式化怎么做？本文列出最常见的 JSON 语法错误（多余逗号、中文引号、注释等），并介绍如何快速美化、压缩和校验 JSON。",
  h1="JSON 格式化、压缩与校验入门",
  lead="调接口时最烦的就是一行压缩的 JSON 看不清，或者报个「格式错误」却找不到错在哪。这篇帮你快速定位。",
  keywords="json格式化, json校验, json在线, json压缩, json语法错误",
  date="2026-12-13",
  sections=[
    ("为什么要格式化 JSON",
     r'''<p>JSON 是一种轻量级数据交换格式，接口返回和配置文件常用它。服务端为了省流量常把 JSON 压缩成一行，人类阅读很困难。格式化就是把缩进和换行加回去，让结构一目了然；压缩则相反，去掉所有空白变成一行。</p>
<p>格式化还有一个附带好处：<strong>校验语法</strong>。括号不匹配、引号错误、多余逗号，格式化工具会立刻报错并指出位置。</p>
[[TOOL:json]]'''),
    ("最常见的五种语法错误",
     r'''<ul class="article-list">
<li><strong>多了或少了逗号</strong>：对象最后一项后面不能有逗号，项之间要有逗号。</li>
<li><strong>用了中文引号</strong>：JSON 必须用英文半角双引号，中文引号会直接报错。</li>
<li><strong>写了注释</strong>：标准 JSON 不支持注释，// 和 /* */ 都是非法的。</li>
<li><strong>单引号</strong>：键和字符串值都必须用双引号，单引号不合法。</li>
<li><strong>控制字符未转义</strong>：字符串里的换行、制表符要写成 \n、\t。</li>
</ul>'''),
    ("处理大文件与敏感数据",
     r'''<p>在线 JSON 工具分两类：一类把数据上传到服务器处理，一类在浏览器本地处理。如果数据含敏感信息（接口密钥、个人信息），务必用本地处理的工具。本站的 JSON 格式化工具全程在浏览器内完成，打开 DevTools 的 Network 面板可以看到零上传请求。</p>'''),
  ],
  faq=[
    ("格式化会改变数据内容吗？", "不会。格式化只调整空白和缩进，不改变任何键和值。按键名排序会改变键的顺序，但数据本身完全一致。"),
    ("为什么提示格式错误？", "常见原因是逗号、引号、注释、控制字符这几类。工具会给出大致位置，按提示逐项排查即可。"),
    ("支持大文件吗？", "本地工具不受服务端上传限制，但数十 MB 的超大文件可能让浏览器短暂无响应，建议分段处理。"),
    ("JSON 和 JSONL 有什么区别？", "JSON 是一个完整对象或数组；JSONL 是每行一个独立 JSON 对象，常用于日志和数据导出。本工具处理标准 JSON。"),
  ],
  tool_ids=["json"],
  res_cats=[],
  related=["base64-chinese-garbled", "a-stock-data-sources"],
)


def _inline_refs(body):
    """把正文里的 [[TOOL:id]] / [[RES:cat]] / [[AD]] 标记替换成可点击的内链与广告位。"""
    def tool_block(tid):
        t = next((x for x in TOOLS if x["id"] == tid), None)
        if not t:
            return ""
        return ('<a class="embed-tool" href="../tools/%s.html">'
                '<span class="embed-tool-icon" style="background:%s">%s</span>'
                '<span class="embed-tool-body"><strong>试试「%s」</strong><span>%s</span></span>'
                '<span class="embed-tool-go">打开工具 →</span></a>'
                % (tid, t["color"], htmllib.escape(t["icon"]), htmllib.escape(t["name"]), htmllib.escape(t["lead"])))

    def res_block(cat):
        items = [r for r in RESOURCES if r["cat"] == cat]
        if not items:
            return ""
        title = next((c[1] for c in RESOURCE_CATS if c[0] == cat), "相关资源")
        chips = "".join('<a class="embed-res-chip" href="../resources.html#%s">%s ↗</a>' % (cat, htmllib.escape(r["name"])) for r in items[:6])
        return ('<div class="embed-res"><strong>相关资源 · %s</strong><div class="embed-res-links">%s</div>'
                '<a class="embed-res-more" href="../resources.html#%s">查看完整资源库 →</a></div>'
                % (htmllib.escape(title), chips, cat))

    ad = '<div class="ad-slot" data-ad-slot="article-inline"><span class="ad-slot-label">广告位</span></div>'
    out = body
    import re as _re
    out = _re.sub(r"\[\[TOOL:([a-z0-9\-]+)\]\]", lambda m: tool_block(m.group(1)), out)
    out = _re.sub(r"\[\[RES:([a-z]+)\]\]", lambda m: res_block(m.group(1)), out)
    out = out.replace("[[AD]]", ad)
    return out


def render_article(a):
    import re as _re
    # 目录：给每个 h2 加锚点
    toc_items, sec_html = [], []
    for i, (heading, body) in enumerate(a["sections"]):
        anchor = "s%d" % (i + 1)
        toc_items.append('<a href="#%s">%s</a>' % (anchor, htmllib.escape(heading)))
        sec_html.append('<section class="content-block" id="%s"><h2>%s</h2>%s</section>'
                        % (anchor, htmllib.escape(heading), _inline_refs(body)))
    faq_html = "".join(
        "<details class='faq-item'><summary>%s</summary><p>%s</p></details>" % (htmllib.escape(q), htmllib.escape(ans))
        for q, ans in a["faq"]
    )
    related = "".join(
        '<a class="rel-link" href="%s.html">%s →</a>'
        % (rid, htmllib.escape(next((x["name"] for x in ARTICLES if x["id"] == rid), rid)))
        for rid in a["related"]
    )
    jsonld = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "Article", "headline": a["headline"] if "headline" in a else a["h1"],
             "description": a["description"], "datePublished": a["date"], "dateModified": a["date"],
             "keywords": a["keywords"],
             "author": {"@type": "Organization", "name": "实用工具箱"},
             "mainEntityOfPage": SITE + "/articles/" + a["id"] + ".html"},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "首页", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": "投资指南", "item": SITE + "/articles.html"},
                {"@type": "ListItem", "position": 3, "name": a["name"], "item": SITE + "/articles/" + a["id"] + ".html"},
            ]},
            {"@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": ans}}
                for q, ans in a["faq"]
            ]},
        ],
    }
    return '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{description}">
<meta name="keywords" content="{keywords}">
<link rel="canonical" href="{canonical}">
<link rel="stylesheet" href="../styles.css">
<script type="application/ld+json">{jsonld}</script>
</head>
<body>
<header class="site-header"><div class="container header-inner">
  <a href="../index.html" class="logo"><span class="logo-mark">工</span>实用工具箱</a>
  <span class="header-links"><a href="../index.html" class="back-link">工具列表</a><a href="../resources.html" class="back-link">投资资源库</a><a href="articles.html" class="back-link current">投资指南</a><a href="../en/index.html" class="back-link lang-switch" title="English version">EN</a></span>
</div></header>
<main class="container">
  <nav class="breadcrumb"><a href="../index.html">首页</a><span>/</span><a href="articles.html">投资指南</a><span>/</span><span>{name}</span></nav>
  <article class="article-page">
    <div class="article-head"><h1>{h1}</h1><p class="lead">{lead}</p><p class="article-meta">更新于 {date} · 约 {mins} 分钟阅读</p></div>
    <nav class="article-toc"><strong>本文目录</strong><div>{toc}</div></nav>
    <div class="ad-slot ad-top" data-ad-slot="article-top"><span class="ad-slot-label">广告位</span></div>
    {sections}
    <section class="content-block"><h2>常见问题</h2><div class="faq">{faq}</div></section>
    <section class="content-block"><h2>相关文章</h2><div class="related">{related}</div></section>
    <div class="ad-slot ad-bottom" data-ad-slot="article-bottom"><span class="ad-slot-label">广告位</span></div>
  </article>
</main>
<footer class="site-footer">实用工具箱 · 工具本地运行，数据不上传服务器 · 本文仅供学习研究，不构成投资建议</footer>
</body>
</html>
'''.format(title=a["title"], description=a["description"], keywords=a["keywords"],
           canonical=SITE + "/articles/" + a["id"] + ".html", jsonld=json.dumps(jsonld, ensure_ascii=False),
           name=a["name"], h1=a["h1"], lead=a["lead"], date=a["date"],
           mins=max(3, sum(len(b) for _, b in a["sections"]) // 400),
           toc="".join(toc_items), sections="".join(sec_html), faq=faq_html, related=related)


def render_articles_index():
    cards = []
    for a in ARTICLES:
        cards.append(
            '<a class="post-card" href="articles/%s.html" data-name="%s">'
            '<span class="post-tag">投资指南</span><h2>%s</h2><p>%s</p>'
            '<span class="post-meta">%s · %s</span></a>'
            % (a["id"], htmllib.escape(a["name"] + " " + a["keywords"]), htmllib.escape(a["name"]),
               htmllib.escape(a["lead"]), a["date"], htmllib.escape(a["name"]))
        )
    jsonld = {"@context": "https://schema.org", "@type": "CollectionPage",
              "name": "投资指南", "description": "A 股量化与投资工具的实用长文：数据源选型、回撤分析、交易费用、年化收益、回测框架对比。",
              "url": SITE + "/articles.html"}
    return '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>投资指南 - A股量化与投资工具实用教程</title>
<meta name="description" content="A股量化与投资工具实用长文：数据源怎么选、最大回撤怎么算、交易费用与保本价、年化收益率 CAGR、回测框架对比、Base64 与 JSON 常见问题。">
<link rel="canonical" href="{site}/articles.html">
<link rel="stylesheet" href="styles.css">
<script type="application/ld+json">{jsonld}</script>
</head>
<body>
<header class="site-header"><div class="container header-inner">
  <a href="index.html" class="logo"><span class="logo-mark">工</span>实用工具箱</a>
  <span class="header-links"><a href="index.html" class="back-link">工具列表</a><a href="resources.html" class="back-link">投资资源库</a><a href="articles.html" class="back-link current">投资指南</a><a href="en/index.html" class="back-link lang-switch" title="English version">EN</a></span>
</div></header>
<main class="container">
  <section class="hero"><h1>投资指南</h1><p>{n} 篇实用长文，讲清数据源、回撤、费用、年化、框架选型这些真实问题。工具和资源已嵌入文中，边读边用。</p>
    <input type="text" id="postSearch" class="search-box" placeholder="搜索文章，例如 回撤、数据源、框架…"></section>
  <div id="postCatalog" class="post-grid">{cards}</div>
  <div id="postEmpty" class="empty-hint" style="display:none">没有匹配的文章，换个关键词试试。</div>
</main>
<footer class="site-footer">实用工具箱 · 本文内容仅供学习研究，不构成投资建议</footer>
<script>
const inp=document.getElementById("postSearch"),catalog=document.getElementById("postCatalog"),empty=document.getElementById("postEmpty");
inp.addEventListener("input",()=>{{const kw=inp.value.trim().toLowerCase();let total=0;
  catalog.querySelectorAll(".post-card").forEach(c=>{{const hit=c.dataset.name.toLowerCase().includes(kw);
    c.style.display=hit?"":"none";if(hit)total++;}});
  empty.style.display=total?"none":"block";}});
</script>
</body>
</html>
'''.format(site=SITE, jsonld=json.dumps(jsonld, ensure_ascii=False), n=len(ARTICLES), cards="".join(cards))


def related_links(tool):
    others = [t for t in TOOLS if t["id"] != tool["id"]]
    # pick tools sharing color group first, then fill
    picked = [t for t in others if t["color"] == tool["color"]][:2]
    for t in others:
        if len(picked) >= 4:
            break
        if t not in picked:
            picked.append(t)
    return "".join(
        '<a class="rel-link" href="%s.html"><span class="rel-dot" style="background:%s"></span>%s</a>'
        % (t["id"], t["color"], htmllib.escape(t["name"])) for t in picked
    )


def render_tool(t):
    jsonld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebApplication",
                "name": t["name"],
                "description": t["description"],
                "applicationCategory": "UtilitiesApplication",
                "operatingSystem": "Any",
                "url": SITE + "/tools/" + t["id"] + ".html",
                "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                    for q, a in t["faq"]
                ],
            },
        ],
    }
    steps = "".join("<li>%s</li>" % htmllib.escape(s) for s in t["steps"])
    faq = "".join(
        "<details class='faq-item'><summary>%s</summary><p>%s</p></details>" % (htmllib.escape(q), htmllib.escape(a))
        for q, a in t["faq"]
    )
    return TEMPLATE.format(
        title=t["title"], description=t["description"], canonical=SITE + "/tools/" + t["id"] + ".html",
        css_rel="../styles.css", index_rel="../index.html", res_rel="../resources.html", art_rel="../articles.html", en_rel="../en/index.html", jsonld=json.dumps(jsonld, ensure_ascii=False),
        name=t["name"], h1=t["h1"], lead=t["lead"], intro=t["intro"], app_html=t["app_html"],
        steps=steps, faq=faq, related=related_links(t), app_js=t["app_js"],
    )


def render_index():
    cats = [
        ("投资量化 · 特色工具", ["drawdown", "trade-fee", "annual-return", "pipeline"]),
        ("开发与编码", ["json", "base64", "url", "hash", "regex"]),
        ("文本与数据", ["timestamp", "uuid", "wordcount", "text"]),
        ("生活与创作", ["image", "password", "color"]),
    ]
    cards = []
    for cat, ids in cats:
        cards.append('<h2 class="cat-title">%s</h2>' % cat)
        cards.append('<div class="tool-grid">')
        for tid in ids:
            t = next(x for x in TOOLS if x["id"] == tid)
            cards.append(
                '<a class="tool-card" href="tools/%s.html" data-name="%s"><div class="tool-icon" style="background:%s">%s</div>'
                '<h2>%s</h2><p>%s</p></a>'
                % (tid, htmllib.escape(t["name"]+t["description"]), t["color"], htmllib.escape(t["icon"]),
                   htmllib.escape(t["name"]), htmllib.escape(t["description"].split("。")[0]))
            )
        cards.append('</div>')
    return '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>实用工具箱 - 投资者与开发者的本地工具箱（%d 个工具）</title>
<meta name="description" content="为投资者与开发者打造的本地工具箱：最大回撤、A股交易费用、年化收益、编码流水线等特色工具，以及 JSON、时间戳、Base64 等常用工具。全部浏览器本地运行，数据不上传。">
<link rel="canonical" href="%s/">
<link rel="stylesheet" href="styles.css">
<script type="application/ld+json">%s</script>
</head>
<body>
<header class="site-header"><div class="container header-inner">
  <a href="index.html" class="logo"><span class="logo-mark">工</span>实用工具箱</a>
  <span class="header-links"><a href="index.html" class="back-link current">工具列表</a><a href="resources.html" class="back-link">投资资源库</a><a href="articles.html" class="back-link">投资指南</a><a href="en/index.html" class="back-link lang-switch" title="English version">EN</a></span>
</div></header>
<main class="container">
  <section class="hero">
    <h1>投资者的本地工具箱</h1>
    <p>%d 个工具，主打 A 股量化计算与可编排编码流水线。全部浏览器本地运行，数据零上传，可用 DevTools Network 面板亲自验证。</p>
    <input type="text" id="search" class="search-box" placeholder="搜索工具，例如 回撤、交易费用、JSON、时间戳…">
  </section>
  <section class="trust-note">
    <strong>零上传，可亲自验证</strong>
    <span>所有工具都在你的浏览器里计算，没有任何一步把数据发到服务器。按 F12 打开开发者工具的 Network 面板再运行一次，你会看到零个上传请求——这不是一句承诺，是架构决定。</span>
  </section>
  <div class="promo-row">
  <a class="res-banner" href="resources.html">
    <div class="res-banner-icon">目</div>
    <div class="res-banner-body">
      <strong>投资资源库 · %d 个精选资源</strong>
      <span>数据源、回测框架、研究平台、实盘终端、量化书单——每条都写清适合谁、亮点和坑。</span>
    </div>
    <span class="res-banner-go">查看 →</span>
  </a>
  <a class="res-banner post-banner" href="articles.html">
    <div class="res-banner-icon">文</div>
    <div class="res-banner-body">
      <strong>投资指南 · %d 篇实用长文</strong>
      <span>数据源怎么选、最大回撤怎么算、交易费用与保本价、回测框架对比——边读边用。</span>
    </div>
    <span class="res-banner-go">阅读 →</span>
  </a>
  </div>
  <div id="catalog">%s</div>
  <div id="noResult" class="empty-hint" style="display:none">没有找到匹配的工具，换个关键词试试。</div>
</main>
<footer class="site-footer">实用工具箱 · 全部工具在浏览器本地运行，保护你的数据隐私</footer>
<script>
const q=document.getElementById("search"),catalog=document.getElementById("catalog"),noResult=document.getElementById("noResult");
q.addEventListener("input",()=>{const kw=q.value.trim().toLowerCase();let total=0;
  catalog.querySelectorAll(".tool-card").forEach(c=>{const hit=c.dataset.name.toLowerCase().includes(kw);
    c.style.display=hit?"":"none";if(hit)total++;});
  catalog.querySelectorAll(".cat-title").forEach(h=>{let n=h.nextElementSibling;
    h.style.display=n&&[...n.querySelectorAll(".tool-card")].some(c=>c.style.display!=="none")?"":"none";
    if(n)h.style.display=n.style.display;});
  catalog.querySelectorAll(".tool-grid").forEach(g=>{const any=[...g.querySelectorAll(".tool-card")].some(c=>c.style.display!=="none");
    g.style.display=any?"":"none";});
  noResult.style.display=total?"none":"block";});
</script>
</body>
</html>
''' % (len(TOOLS), SITE, json.dumps({
        "@context": "https://schema.org", "@type": "WebSite", "name": "实用工具箱",
        "url": SITE + "/", "description": "为投资者与开发者打造的本地工具箱，含最大回撤、A股交易费用、年化收益、编码流水线等特色工具",
        "potentialAction": {"@type": "SearchAction", "target": SITE + "/?q={search_term_string}",
                            "query-input": "required name=search_term_string"}}, ensure_ascii=False),
       len(TOOLS), len(RESOURCES), len(ARTICLES), "".join(cards))


def render_sitemap():
    urls = [SITE + "/", SITE + "/resources.html", SITE + "/articles.html"]
    urls += [SITE + "/tools/" + t["id"] + ".html" for t in TOOLS]
    urls += [SITE + "/articles/" + a["id"] + ".html" for a in ARTICLES]
    body = "".join("  <url><loc>%s</loc><changefreq>monthly</changefreq></url>\n" % u for u in urls)
    return '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s</urlset>\n' % body


def main():
    os.makedirs(os.path.join(BASE, "tools"), exist_ok=True)
    os.makedirs(os.path.join(BASE, "articles"), exist_ok=True)
    with open(os.path.join(BASE, "index.html"), "w", encoding="utf-8") as f:
        f.write(render_index())
    with open(os.path.join(BASE, "resources.html"), "w", encoding="utf-8") as f:
        f.write(render_resources())
    with open(os.path.join(BASE, "articles.html"), "w", encoding="utf-8") as f:
        f.write(render_articles_index())
    for t in TOOLS:
        with open(os.path.join(BASE, "tools", t["id"] + ".html"), "w", encoding="utf-8") as f:
            f.write(render_tool(t))
    for a in ARTICLES:
        with open(os.path.join(BASE, "articles", a["id"] + ".html"), "w", encoding="utf-8") as f:
            f.write(render_article(a))
    with open(os.path.join(BASE, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(render_sitemap())
    with open(os.path.join(BASE, "robots.txt"), "w", encoding="utf-8") as f:
        f.write("User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n" % SITE)
    print("generated %d tools + %d resources + %d articles + index + sitemap + robots"
          % (len(TOOLS), len(RESOURCES), len(ARTICLES)))


if __name__ == "__main__":
    main()

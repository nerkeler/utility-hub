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
    <a href="{index_rel}" class="back-link">← 返回工具列表</a>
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
        css_rel="../styles.css", index_rel="../index.html", jsonld=json.dumps(jsonld, ensure_ascii=False),
        name=t["name"], h1=t["h1"], lead=t["lead"], intro=t["intro"], app_html=t["app_html"],
        steps=steps, faq=faq, related=related_links(t), app_js=t["app_js"],
    )


def render_index():
    cats = [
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
<title>实用工具箱 - %d 个免费在线工具</title>
<meta name="description" content="免费在线实用工具集合：JSON 格式化、时间戳转换、图片压缩、Base64、URL 编码、哈希计算、UUID、密码生成、正则测试、颜色转换、字数统计、文本处理。无需注册，本地处理。">
<link rel="canonical" href="%s/">
<link rel="stylesheet" href="styles.css">
<script type="application/ld+json">%s</script>
</head>
<body>
<header class="site-header"><div class="container header-inner">
  <a href="index.html" class="logo"><span class="logo-mark">工</span>实用工具箱</a>
  <span class="hint">免费 · 免注册 · 本地处理</span>
</div></header>
<main class="container">
  <section class="hero">
    <h1>简单好用的在线工具</h1>
    <p>%d 个工具，全部在浏览器本地运行，数据不上传服务器，打开即用。</p>
    <input type="text" id="search" class="search-box" placeholder="搜索工具，例如 JSON、时间戳、压缩…">
  </section>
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
        "url": SITE + "/", "description": "免费在线实用工具集合",
        "potentialAction": {"@type": "SearchAction", "target": SITE + "/?q={search_term_string}",
                            "query-input": "required name=search_term_string"}}, ensure_ascii=False),
       len(TOOLS), "".join(cards))


def render_sitemap():
    urls = [SITE + "/"] + [SITE + "/tools/" + t["id"] + ".html" for t in TOOLS]
    body = "".join("  <url><loc>%s</loc><changefreq>monthly</changefreq></url>\n" % u for u in urls)
    return '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s</urlset>\n' % body


def main():
    os.makedirs(os.path.join(BASE, "tools"), exist_ok=True)
    with open(os.path.join(BASE, "index.html"), "w", encoding="utf-8") as f:
        f.write(render_index())
    for t in TOOLS:
        with open(os.path.join(BASE, "tools", t["id"] + ".html"), "w", encoding="utf-8") as f:
            f.write(render_tool(t))
    with open(os.path.join(BASE, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(render_sitemap())
    with open(os.path.join(BASE, "robots.txt"), "w", encoding="utf-8") as f:
        f.write("User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n" % SITE)
    print("generated %d tools + index + sitemap + robots" % len(TOOLS))


if __name__ == "__main__":
    main()

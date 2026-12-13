#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 utility-hub 的英文站（面向国际搜索流量）。运行: python3 build_en.py
输出全部落在 en/ 目录，复用根目录下的 styles.css。"""
import json, os, html as htmllib

BASE = os.path.dirname(os.path.abspath(__file__))
EN = os.path.join(BASE, "en")
SITE = "https://nerkeler.github.io/utility-hub"
EN_BASE = SITE + "/en"

# ============ 英文工具页（功能逻辑复用，UI 英文化） ============
EN_TOOLS = []

def addtool(**kw):
    EN_TOOLS.append(kw)

addtool(
  id="drawdown", name="Max Drawdown Calculator", icon="↘", color="#f53f3f",
  title="Max Drawdown Calculator - Measure Peak-to-Trough Loss",
  description="Free online max drawdown calculator. Paste an equity curve to get the maximum drawdown, the peak-to-trough period, and recovery status. Runs locally in your browser.",
  h1="Max Drawdown Calculator", lead="Paste an equity series to compute max drawdown, its date range, and whether the prior high was recovered.",
  intro="Maximum drawdown (MDD) is the largest single drop from a peak to a subsequent trough in an equity curve. It answers a practical question: if you had held through this period, how much could you have lost at worst? Unlike volatility, drawdown only counts downward moves, so it maps more closely to the actual experience of holding a strategy.",
  steps=["Paste your equity values into the box, one per line or separated by commas, in chronological order.", "Click Calculate to get the max drawdown percentage, peak and trough positions.", "The result also shows how many periods the drawdown lasted and whether the previous high was recovered."],
  faq=[("Does the order of values matter?", "Yes. Enter values from oldest to newest. The first value is your starting equity. Reversing the order produces a meaningless result."),
       ("What is the difference between drawdown and volatility?", "Volatility measures the dispersion of returns, counting both up and down moves. Drawdown measures the actual loss from a high to a low. Two strategies with identical volatility can have very different drawdowns."),
       ("Is my data uploaded?", "No. All computation happens in your browser. Your equity series never leaves your device.")],
  app_html=r'''
<label class="field-label">Equity series (one per line, or comma-separated)</label>
<textarea id="seq" placeholder="1.00&#10;1.05&#10;1.03&#10;1.18&#10;1.10&#10;1.25" spellcheck="false" style="min-height:160px">1.00
1.05
1.03
1.18
1.10
1.25</textarea>
<div class="row"><button class="btn" onclick="calc()">Calculate</button><button class="btn btn-secondary" onclick="sample()">Load example</button></div>
<div id="msg" class="msg"></div>
<div class="stats-grid" id="stats"></div>''',
  app_js=r'''
const $=id=>document.getElementById(id);
function parseSeq(){const raw=$("seq").value.trim();
  if(!raw){$("msg").textContent="Please enter an equity series";$("msg").className="msg error";return null;}
  const parts=raw.split(/[\s,，\n]+/).filter(Boolean).map(Number);
  if(parts.some(isNaN)){$("msg").textContent="Contains an invalid number";$("msg").className="msg error";return null;}
  if(parts.length<2){$("msg").textContent="At least two values are required";$("msg").className="msg error";return null;}
  return parts;}
function calc(){const a=parseSeq();if(!a)return;
  let peak=a[0],peakIdx=0,maxDD=0,ddPeak=0,ddTrough=0;
  for(let i=1;i<a.length;i++){
    if(a[i]>peak){peak=a[i];peakIdx=i;}
    const dd=a[i]/peak-1;
    if(dd<maxDD){maxDD=dd;ddPeak=peakIdx;ddTrough=i;}}
  const peakVal=a[ddPeak],troughVal=a[ddTrough];
  let recover=-1;for(let j=ddTrough+1;j<a.length;j++){if(a[j]>=peakVal){recover=j;break;}}
  $("stats").innerHTML=[["Max drawdown",(maxDD*100).toFixed(2)+"%"],["Drawdown length",(ddTrough-ddPeak)+" periods"],
    ["Peak equity",peakVal.toFixed(4)],["Trough equity",troughVal.toFixed(4)]]
    .map(([k,v])=>"<div class='stat-card'><span class='k'>"+k+"</span><strong class='v'>"+v+"</strong></div>").join("");
  $("msg").textContent="Calculated "+a.length+" equity points";$("msg").className="msg success";}
function sample(){$("seq").value=[1.00,1.05,1.03,1.18,1.10,1.25,1.20,1.32].join("\n");calc();}
calc();'''
)

addtool(
  id="annual-return", name="CAGR Calculator", icon="↗", color="#00b42a",
  title="CAGR Calculator - Compound Annual Growth Rate",
  description="Free CAGR calculator. Enter starting value, ending value and holding period to get total return and compound annual growth rate. Runs locally in your browser.",
  h1="CAGR Calculator", lead="From start value, end value and time, compute total return and compound annual growth rate.",
  intro="Compound Annual Growth Rate (CAGR) puts returns of different durations on the same scale, making it the standard metric for comparing performance. Earning 20% in one year is very different from earning 20% over three. The formula is: CAGR = (end / start)^(1 / years) - 1.",
  steps=["Enter the starting value, ending value, and holding period in days.", "Click Calculate to see total return and annualized (CAGR) return.", "Switch the basis between 365 calendar days and 252 trading days to compare conventions."],
  faq=[("Calendar days or trading days?", "Calendar days (365) are the default and most intuitive. For trading-day conventions use 252 and enter the actual number of trading days. The key is to stay consistent."),
       ("What if the value is negative?", "The start value must be greater than zero, otherwise compound growth has no mathematical meaning. Equity curves normally start at 1."),
       ("Does CAGR capture risk?", "No. CAGR only looks at the start and end points and ignores the path in between. Pair it with max drawdown to judge the quality of returns.")],
  app_html=r'''
<div class="two-col">
  <div><label class="field-label">Starting value</label><input type="number" id="sv" value="1" step="0.0001"></div>
  <div><label class="field-label">Ending value</label><input type="number" id="ev" value="1.35" step="0.0001"></div>
  <div><label class="field-label">Holding period (days)</label><input type="number" id="days" value="365" step="1"></div>
  <div><label class="field-label">Days per year</label><select id="basis" style="width:auto"><option value="365">365 (calendar)</option><option value="252">252 (trading)</option></select></div>
</div>
<div class="row" style="margin-top:16px"><button class="btn" onclick="calc()">Calculate</button></div>
<div id="msg" class="msg"></div>
<div class="stats-grid" id="stats"></div>''',
  app_js=r'''
const $=id=>document.getElementById(id);
function calc(){const sv=+$("sv").value,ev=+$("ev").value,days=+$("days").value,basis=+$("basis").value;
  if(!(sv>0)||!(ev>0)||!(days>0)){$("msg").textContent="Values must be above 0 and days above 0";$("msg").className="msg error";return;}
  const total=(ev/sv-1)*100;
  const cagr=(Math.pow(ev/sv,basis/days)-1)*100;
  $("stats").innerHTML=[["Total return",total.toFixed(2)+"%"],["CAGR",cagr.toFixed(2)+"%"],
    ["Growth multiple",(ev/sv).toFixed(3)+"x"],["Holding days",days+" days"]]
    .map(([k,v])=>"<div class='stat-card'><span class='k'>"+k+"</span><strong class='v'>"+v+"</strong></div>").join("");
  $("msg").textContent="Calculated";$("msg").className="msg success";}
calc();'''
)

addtool(
  id="trade-fee", name="Trading Fee Calculator", icon="%", color="#f7a900",
  title="Trading Fee Calculator - Commissions, Slippage and Breakeven Price",
  description="Free trading fee calculator. Factor in commissions, minimum fees and slippage to see true profit and breakeven price. Runs locally in your browser.",
  h1="Trading Fee Calculator", lead="Account for commissions, minimum fees and slippage to see real profit and breakeven price.",
  intro="Trading costs are routinely underestimated. Commissions are charged on both entry and exit, often with a per-order minimum, and slippage quietly widens the gap between expected and actual fills. Even small rates compound into a meaningful drag at high frequency. This calculator lets you set your own rates and see the true cost of a round trip.",
  steps=["Enter buy price, sell price, and share quantity.", "Set your commission rate, per-order minimum, and slippage.", "Click Calculate to see total cost, net profit, and breakeven price."],
  faq=[("Are commissions charged both ways?", "Usually yes. Most brokers charge on both entry and exit, often with a minimum per order. This tool applies the rate on both sides and honors the minimum."),
       ("What is breakeven price?", "The selling price at which your net proceeds exactly equal your total entry cost, with all fees included. Selling above it means a real profit."),
       ("How is slippage handled?", "Slippage is entered as a percentage and applied to both entry (you pay more) and exit (you receive less), making the result more conservative.")],
  app_html=r'''
<div class="two-col">
  <div><label class="field-label">Buy price</label><input type="number" id="bp" value="10" step="0.01"></div>
  <div><label class="field-label">Sell price</label><input type="number" id="sp" value="11" step="0.01"></div>
  <div><label class="field-label">Quantity</label><input type="number" id="qty" value="1000" step="100"></div>
  <div><label class="field-label">Commission rate (%)</label><input type="number" id="cr" value="0.1" step="0.01"></div>
  <div><label class="field-label">Minimum commission</label><input type="number" id="mc" value="1" step="0.5"></div>
  <div><label class="field-label">Slippage (%)</label><input type="number" id="sl" value="0.05" step="0.01"></div>
</div>
<div class="row" style="margin-top:16px"><button class="btn" onclick="calc()">Calculate</button></div>
<div id="msg" class="msg"></div>
<div class="stats-grid" id="stats"></div>''',
  app_js=r'''
const $=id=>document.getElementById(id);
function calc(){const bp=+$("bp").value,sp=+$("sp").value,qty=+$("qty").value;
  if(!(bp>0)||!(sp>0)||!(qty>0)){$("msg").textContent="Price and quantity must be above 0";$("msg").className="msg error";return;}
  const cr=+$("cr").value/100,mc=+$("mc").value,sl=+$("sl").value/100;
  const effBuy=bp*(1+sl),effSell=sp*(1-sl);
  const buyAmt=effBuy*qty,sellAmt=effSell*qty;
  const buyComm=cr>0?Math.max(buyAmt*cr,mc):0;
  const sellComm=cr>0?Math.max(sellAmt*cr,mc):0;
  const buyCost=buyAmt+buyComm;
  const sellNet=sellAmt-sellComm;
  const pnl=sellNet-buyCost;
  const pnlRate=pnl/buyCost*100;
  const denom=qty*(1-sl)*(1-cr);
  const be=denom>0?(buyCost/qty)/(1-cr)/(1-sl):NaN;
  $("stats").innerHTML=[["Total entry cost",buyCost.toFixed(2)],["Net exit proceeds",sellNet.toFixed(2)],
    ["Net P&L",pnl.toFixed(2)],["Return",pnlRate.toFixed(2)+"%"],["Breakeven price",isFinite(be)?be.toFixed(3):"—"]]
    .map(([k,v])=>"<div class='stat-card'><span class='k'>"+k+"</span><strong class='v'>"+v+"</strong></div>").join("");
  $("msg").textContent=pnl>=0?"Profitable trade":"Losing trade";$("msg").className="msg "+(pnl>=0?"success":"error");}
calc();'''
)

addtool(
  id="pipeline", name="Encoding Pipeline", icon="⇉", color="#2b5cff",
  title="Encoding Pipeline - Chain Base64, URL, Hash and Text Operations",
  description="Chain Base64, URL encoding, hashing, case conversion and reversal into one pipeline. See every intermediate result. Runs locally in your browser.",
  h1="Encoding Pipeline", lead="Stack operations into a chain, run them all at once, and inspect each intermediate result.",
  intro="Real tasks rarely take a single step: you might URL-decode, then Base64-decode, then hash to verify. Ordinary tool sites force you to copy results between pages. The Encoding Pipeline lets you build a chain of operations, enter input once, and watch the output of every step. It is inspired by CyberChef but simpler to get started with, and everything runs locally in your browser.",
  steps=["Pick an operation from the Add step dropdown and click + Add.", "Add more steps as needed, use the arrows to reorder, and X to remove.", "Enter your text and click Run pipeline. Every intermediate result is shown, with the final result at the bottom."],
  faq=[("Which operations are supported?", "Base64 encode/decode, URL encode/decode, SHA-256 and SHA-1 hashes, upper/lower case, reverse, trim whitespace, and remove blank lines. More can be added."),
       ("Why is hashing asynchronous?", "Hashing uses the browser's native Web Crypto API, which is asynchronous. There may be a very brief wait, but results are exact."),
       ("Is the pipeline saved?", "It resets on refresh in this version. All processing stays local and your input is never stored or uploaded.")],
  app_html=r'''
<label class="field-label">Add a step</label>
<div class="row">
  <select id="opSel" style="width:auto;min-width:200px">
    <option value="b64e">Base64 encode</option><option value="b64d">Base64 decode</option>
    <option value="urlE">URL encode</option><option value="urlD">URL decode</option>
    <option value="sha256">SHA-256 hash</option><option value="sha1">SHA-1 hash</option>
    <option value="upper">To uppercase</option><option value="lower">To lowercase</option>
    <option value="reverse">Reverse string</option><option value="trim">Trim whitespace</option>
    <option value="noBlank">Remove blank lines</option>
  </select>
  <button class="btn" onclick="addStep()">+ Add</button>
  <button class="btn btn-secondary" onclick="clearSteps()">Clear steps</button>
</div>
<label class="field-label" style="margin-top:16px">Pipeline steps</label>
<div id="steps" class="match-list"></div>
<label class="field-label" style="margin-top:16px">Input</label>
<textarea id="in" placeholder="Enter text to process" spellcheck="false" style="min-height:120px">Hello world</textarea>
<div class="row" style="margin-top:12px"><button class="btn" onclick="runPipe()">Run pipeline</button></div>
<div id="msg" class="msg"></div>
<div id="trace" class="content-block" style="display:none"><div class="match-list" id="traceList"></div></div>
<label class="field-label" style="margin-top:16px">Final result</label>
<textarea id="out" readonly placeholder="Final result" spellcheck="false" style="min-height:120px"></textarea>''',
  app_js=r'''
const $=id=>document.getElementById(id);
const OPS={b64e:"Base64 encode",b64d:"Base64 decode",urlE:"URL encode",urlD:"URL decode",sha256:"SHA-256 hash",sha1:"SHA-1 hash",upper:"To uppercase",lower:"To lowercase",reverse:"Reverse string",trim:"Trim whitespace",noBlank:"Remove blank lines"};
let steps=[];
function esc(s){return String(s).replace(/[&<>]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;"}[c]));}
function renderSteps(){const box=$("steps");
  if(!steps.length){box.innerHTML="<span class='hint'>No steps yet. Add one above to get started.</span>";return;}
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
async function runPipe(){if(!steps.length){$("msg").textContent="Add at least one step first";$("msg").className="msg error";return;}
  let cur=$("in").value;const trace=[];
  try{
    for(let i=0;i<steps.length;i++){cur=await apply(steps[i],cur);trace.push({name:OPS[steps[i]],val:cur});}
    $("traceList").innerHTML=trace.map((t,i)=>"<div class='match-item'><span class='tag'>"+(i+1)+" "+esc(t.name)+"</span><div style='margin-top:6px;word-break:break-all'>"+esc(t.val)+"</div></div>").join("");
    $("trace").style.display="block";$("out").value=cur;
    $("msg").textContent="Completed "+steps.length+" steps";$("msg").className="msg success";
  }catch(e){$("msg").textContent="Failed: "+e.message;$("msg").className="msg error";}}
renderSteps();'''
)

# ============ 英文文章（targeting 国际搜索词） ============
EN_ARTICLES = []

def addart(**kw):
    EN_ARTICLES.append(kw)

addart(
  id="max-drawdown", name="Maximum Drawdown",
  title="Maximum Drawdown: How to Calculate It (With Example)",
  description="Learn what maximum drawdown means, how to calculate it from an equity curve, and why it matters more than volatility. Includes a formula, Python code, and a free calculator.",
  h1="Maximum Drawdown Explained (With a Worked Example)",
  lead="Maximum drawdown measures the worst peak-to-trough loss. Here is how to calculate it and how to read it.",
  keywords="maximum drawdown, max drawdown calculation, how to calculate drawdown, drawdown vs volatility",
  sections=[
    ("What is maximum drawdown?",
     r'''<p>Maximum drawdown (MDD) is the largest decline from a historical peak to a subsequent trough in an equity curve. It answers a blunt question: <strong>if you had held through this period, how much could you have lost at worst?</strong></p>
<p>The formula is simple. At any point t, drawdown = equity(t) / previous_peak - 1. The maximum drawdown is the most negative value of that expression over the whole series. Note that the "previous peak" is dynamic: every time equity reaches a new high, the reference point moves up.</p>'''),
    ("Why it matters more than volatility",
     r'''<p>Volatility measures the dispersion of returns and treats gains and losses alike. But investors only suffer from losses. Two funds can have the same annual volatility while one has an 8% max drawdown and the other 35%. The second is far harder to hold through, and most people abandon it near the bottom.</p>
<p>That is why drawdown is often a better predictor of whether you can stick with a strategy. A strategy with a 40% drawdown may have a great long-run return, but almost nobody can execute it in practice.</p>
[[TOOL:drawdown]]'''),
    ("How to calculate it in Python",
     r'''<p>The core idea is to walk the equity series, track the running peak, and record the worst decline from it:</p>
<pre><code>def max_drawdown(nav):
    peak = nav[0]
    mdd = 0.0
    for x in nav:
        if x &gt; peak:
            peak = x
        dd = x / peak - 1
        if dd &lt; mdd:
            mdd = dd
    return mdd  # e.g. -0.35 means a 35% max drawdown</code></pre>
<p>To get the drawdown interval, also record the peak and trough indices when the worst drawdown occurs. Our calculator does exactly this and additionally reports whether the prior high was recovered.</p>'''),
    ("How to interpret the result",
     r'''<p>A single drawdown number has limited meaning. Read it alongside three things: <strong>duration</strong> (how long it lasted), <strong>recovery</strong> (whether the prior high was regained), and <strong>context</strong> (a market-wide crash versus a flaw in the strategy). A drawdown that occurs in a broad bear market and recovers quickly is usually acceptable; one that persists in a calm market deserves scrutiny.</p>'''),
  ],
  faq=[
    ("Is a smaller drawdown always better?", "Not necessarily. Lowering drawdown usually costs return. What matters is the return-to-drawdown ratio, such as the Calmar ratio (annual return divided by max drawdown)."),
    ("Can drawdown predict future losses?", "No. It is a historical statistic describing the worst that has happened. Future drawdowns can be deeper, so position sizing should not rely on historical max drawdown alone."),
    ("Does the order of equity values matter?", "Yes. Values must be in chronological order, earliest first. Otherwise the running-peak relationship breaks and the result is meaningless."),
    ("What is a good max drawdown?", "It depends on the strategy and your tolerance. Many long-term equity strategies run 15-25% drawdowns; above 30% becomes hard for most people to tolerate."),
  ],
  tool_ids=["drawdown"], related=["cagr", "position-sizing"],
)

addart(
  id="cagr", name="CAGR",
  title="CAGR Calculator: Formula, Examples and Common Mistakes",
  description="What is CAGR (compound annual growth rate), how to calculate it, how it differs from total return, and why it hides risk. Includes the formula and a free calculator.",
  h1="CAGR: Formula, Examples and Common Mistakes",
  lead="CAGR puts returns of different lengths on the same scale. Here is the formula, an example, and the traps to avoid.",
  keywords="CAGR calculator, compound annual growth rate, CAGR formula, CAGR vs total return",
  sections=[
    ("What is CAGR?",
     r'''<p>CAGR (Compound Annual Growth Rate) is the constant yearly growth rate that would take an investment from its starting value to its ending value, assuming returns are reinvested. The formula is:</p>
<pre><code>CAGR = (Ending value / Starting value) ^ (1 / years) - 1</code></pre>
<p>If an investment grows from 1 to 1.35 over three years, CAGR = (1.35)^(1/3) - 1, about 10.5% per year. It lets you compare a three-month strategy with a three-year one on equal footing.</p>'''),
    ("CAGR vs total return",
     r'''<p>Total return tells you how much you made in all. CAGR tells you how much you made per year. A strategy that returns 60% over three years has a total return of 60% but a CAGR of only about 17%. One that returns 30% in six months has a lower total return but a CAGR near 69%. Looking only at total return misjudges efficiency.</p>
[[TOOL:annual-return]]'''),
    ("Calendar days vs trading days",
     r'''<p>Both conventions are valid; consistency is what matters. Calendar days (365 per year) are intuitive and suit calendar-based reporting. Trading days (252 per year) fit strategies that only operate on market days and are common in quant work. When comparing performance with someone else, confirm which convention they use first.</p>'''),
    ("The blind spot: CAGR ignores risk",
     r'''<p>CAGR only sees the start and end points. An investment can halve and then recover, yet still show a handsome CAGR, while the ride was unbearable. Always pair CAGR with maximum drawdown and a risk-adjusted measure such as the Sharpe ratio. High CAGR with a huge drawdown often means you were paid for taking extreme risk.</p>
[[TOOL:drawdown]]'''),
  ],
  faq=[
    ("Can the starting value be negative?", "No. Compound growth requires a positive starting value. Equity curves normally start at 1."),
    ("Calendar or trading days?", "Calendar days (365) are the default. For trading-day conventions use 252 and enter the actual number of trading days. Stay consistent."),
    ("Does CAGR reflect risk?", "No. It ignores the path between start and end. Combine it with max drawdown and volatility."),
    ("Is a higher CAGR always better?", "Only before adjusting for risk. A high CAGR achieved with extreme drawdown may be a poor trade-off for most investors."),
  ],
  tool_ids=["annual-return", "drawdown"], related=["max-drawdown", "position-sizing"],
)

addart(
  id="position-sizing", name="Position Sizing",
  title="Position Sizing: Kelly Criterion vs Fixed Fractional",
  description="A practical guide to position sizing: fixed fractional, the Kelly criterion, and why most professionals use fractional Kelly. Learn how to size trades to survive drawdowns.",
  h1="Position Sizing: How Much Should You Risk per Trade?",
  lead="Position sizing matters more than entry signals. Here are the main methods and how to choose between them.",
  keywords="position sizing, kelly criterion, fixed fractional, risk per trade, money management",
  sections=[
    ("Why sizing dominates",
     r'''<p>Most traders obsess over entry signals and ignore sizing. But the same signal sequence can produce wildly different equity curves depending on how much you risk each time. Size too aggressively and a normal losing streak ruins you; too conservatively and you never compound. <strong>Sizing determines whether you survive long enough for your edge to play out.</strong></p>'''),
    ("Fixed fractional sizing",
     r'''<p>The most common approach is to risk a fixed small fraction of equity per trade, often 1-2%. Position size = (equity x risk fraction) / (entry price - stop price). This is simple, robust, and scales automatically: after a loss, your next position shrinks; after a win, it grows.</p>
<p>Its weakness is that it ignores how good the signal is. Every trade risks the same fraction, whether your edge is large or marginal.</p>'''),
    ("The Kelly criterion",
     r'''<p>Kelly sizes bets to maximize long-run log growth. For a simple binary bet, f = (p x b - q) / b, where p is win probability, q = 1 - p, and b is the net odds. Kelly is mathematically optimal if your inputs are exact — and that is the catch. Edge estimates are noisy, and full Kelly is notoriously volatile.</p>
<p>That is why most professionals use <strong>fractional Kelly</strong> (half or quarter Kelly), which keeps most of the growth with far less drawdown.</p>'''),
    ("Putting it together",
     r'''<p>A pragmatic approach: start with fixed fractional at 1% risk, and use win-rate and payoff estimates only to cap the upper bound (never betting more than a fraction of Kelly). Then check the equity curve's maximum drawdown — if it exceeds your tolerance, cut the risk fraction, not your signal rules. Tools like our drawdown calculator make that check quick.</p>
[[TOOL:drawdown]]'''),
  ],
  faq=[
    ("What is a reasonable risk per trade?", "Many professionals risk 0.5-2% of equity per trade. The right number depends on your win rate, payoff ratio, and tolerance for drawdowns."),
    ("Why not use full Kelly?", "Full Kelly assumes your win probability and odds are known exactly. In practice they are estimates, and full Kelly produces deep, uncomfortable drawdowns. Fractional Kelly is more robust."),
    ("Does sizing change the win rate?", "No. Sizing changes how much you gain or lose on each outcome, not how often you win. It changes the equity curve, not the signal quality."),
    ("What is the risk of ruin?", "The probability of losing enough capital that you can no longer continue. Even with a positive edge, over-sizing makes ruin likely over many trades."),
  ],
  tool_ids=["drawdown"], related=["max-drawdown", "cagr"],
)

addart(
  id="backtesting-frameworks", name="Backtesting frameworks",
  title="Best Python Backtesting Frameworks in 2026: A Comparison",
  description="Compare the leading Python backtesting frameworks — backtrader, vectorbt, Qlib, RQAlpha, NautilusTrader and LEAN — by paradigm, license, maintenance and best use case.",
  h1="Python Backtesting Frameworks Compared",
  lead="Event-driven or vectorized? Research platform or live trading? Pick the framework that fits what you actually do.",
  keywords="python backtesting framework, backtrader alternative, vectorbt vs backtrader, quant backtesting libraries",
  sections=[
    ("Two backtesting paradigms",
     r'''<p><strong>Event-driven</strong> frameworks advance bar by bar and simulate fills, slippage and order logic. They mirror real execution and handle portfolio mechanics well, but they are slower. backtrader, vnpy and RQAlpha belong here.</p>
<p><strong>Vectorized</strong> frameworks compute the whole series with array operations in one pass. They are extremely fast, which makes them ideal for parameter sweeps, but they cannot model order book detail precisely. vectorbt is the leading example.</p>
<p>Use event-driven for realistic logic validation and vectorized for parameter exploration. Many quants use both.</p>'''),
    ("Framework comparison",
     r'''<table class="article-table"><thead><tr><th>Framework</th><th>Paradigm</th><th>License</th><th>Best for</th></tr></thead><tbody>
<tr><td>backtrader</td><td>Event-driven</td><td>GPL</td><td>Learning backtesting, huge tutorial base</td></tr>
<tr><td>vectorbt</td><td>Vectorized</td><td>Open / PRO</td><td>Fast parameter sweeps</td></tr>
<tr><td>Qlib</td><td>Research platform</td><td>MIT</td><td>ML-based stock selection, factor research</td></tr>
<tr><td>RQAlpha</td><td>Event-driven</td><td>Non-commercial</td><td>China A-share rule fidelity</td></tr>
<tr><td>NautilusTrader</td><td>Event-driven</td><td>LGPL</td><td>Shared backtest/live code, high performance</td></tr>
<tr><td>LEAN</td><td>Event-driven</td><td>Open source</td><td>Multi-asset, cloud backtests</td></tr>
</tbody></table>
<p>Watch the <strong>license</strong>: RQAlpha is non-commercial only, and some vectorbt features are in the PRO tier. Check before you build on one.</p>'''),
    ("A practical path",
     r'''<p>Start with backtrader to learn the mechanics, add vectorbt when you need to sweep parameters, try Qlib for machine-learning research, and move to vnpy or NautilusTrader when you go live. Do not start with the most complex framework — getting your strategy logic right comes first. Whatever you choose, validate results with a max drawdown check.</p>
[[TOOL:drawdown]]'''),
  ],
  faq=[
    ("Which framework should a beginner use?", "Start with backtrader or a no-code backtesting platform. The former teaches event-driven mechanics; the latter builds intuition before code. Move to more specialized tools once you have a concrete need."),
    ("Why are vectorized backtests faster?", "They turn the series into arrays and compute in one pass instead of looping bar by bar in Python. The trade-off is less precise order simulation."),
    ("Can I use the same code for backtest and live?", "Traditionally no. Frameworks like NautilusTrader are built around sharing the code path, at the cost of a steeper learning curve."),
    ("Do I need a framework at all?", "For simple strategies, a pandas script is flexible and transparent. Frameworks earn their keep with data management, matching rules, performance stats, and live connectivity."),
  ],
  tool_ids=["drawdown"], related=["stock-data-api", "trading-costs"],
)

addart(
  id="stock-data-api", name="Stock data APIs",
  title="Free Stock Data APIs for Quantitative Analysis (2026)",
  description="A practical overview of free and low-cost market data sources for quant research — yfinance, AKShare, Tushare, Alpha Vantage, Stooq and more — with pros, cons and licensing caveats.",
  h1="Free Stock Data APIs for Quant Research",
  lead="Data is the foundation of any backtest. Here is how the common free sources compare and how to avoid bad data.",
  keywords="free stock data api, python stock data, yfinance alternative, quantitative data source",
  sections=[
    ("Your data source determines your backtest",
     r'''<p>A backtest is only as trustworthy as its data. Split-adjusted prices, delisted stocks, and the difference between a report's period and its announcement date can all distort results — and no amount of clever strategy logic fixes bad inputs. <strong>A precise backtest on bad data is still bad.</strong></p>
<p>Where possible, cross-check important conclusions against a second independent source.</p>'''),
    ("Common sources and who they suit",
     r'''<table class="article-table"><thead><tr><th>Source</th><th>Cost</th><th>Best for</th><th>Caveat</th></tr></thead><tbody>
<tr><td>yfinance</td><td>Free</td><td>Quick global data in Python</td><td>Unofficial endpoint, can break</td></tr>
<tr><td>AKShare</td><td>Free / open source</td><td>Broad China A-share coverage</td><td>Depends on public interfaces</td></tr>
<tr><td>Tushare Pro</td><td>Freemium</td><td>Structured, stable data</td><td>Advanced fields need points/payment</td></tr>
<tr><td>Alpha Vantage</td><td>Free tier</td><td>Global equities, FX, crypto</td><td>Rate limits on free tier</td></tr>
<tr><td>Stooq</td><td>Free</td><td>Historical daily data, no key</td><td>Limited metadata</td></tr>
</tbody></table>
<p>Always read the license and terms of use, especially if you plan to redistribute data.</p>'''),
    ("Three traps to avoid",
     r'''<ul class="article-list">
<li><strong>Mixed adjustment methods</strong>: forward-adjusted, back-adjusted and raw prices give different returns. Pick one convention for backtests and stick to it.</li>
<li><strong>Look-ahead bias</strong>: align fundamental data by announcement date, not report period, or you trade on information not yet public.</li>
<li><strong>Survivorship bias</strong>: using only currently listed stocks removes the losers that delisted, inflating returns.</li>
</ul>'''),
  ],
  faq=[
    ("Is yfinance reliable enough?", "Fine for research and quick exploration, but it wraps an unofficial endpoint and can break. For anything production-critical, use a documented data vendor."),
    ("Do I need a paid data source?", "For learning and personal research, free sources are usually enough. You need paid data when you require finer fields, guaranteed uptime, or redistribution rights."),
    ("Which adjustment should backtests use?", "Use back-adjusted prices or adjustment factors to reconstruct real returns, and keep the convention consistent throughout."),
    ("Can I redistribute the data?", "Check each source's license. Many free sources forbid redistribution even if personal use is allowed."),
  ],
  tool_ids=[], related=["backtesting-frameworks", "trading-costs"],
)

addart(
  id="trading-costs", name="Trading costs",
  title="How Trading Costs Affect Backtest Results",
  description="Commissions, slippage and fees quietly erode returns. Learn how to model trading costs in a backtest and why high-turnover strategies need extra scrutiny.",
  h1="How Trading Costs Erode Backtest Returns",
  lead="A backtest without realistic costs is fiction. Here is what to model and how big the drag can be.",
  keywords="trading cost calculator, backtest slippage, commission impact on returns, transaction costs",
  sections=[
    ("The costs people forget",
     r'''<p>Backtests often assume frictionless fills. Real trading has at least three costs: <strong>commission</strong> (usually both ways, often with a per-order minimum), <strong>slippage</strong> (the gap between expected and actual fill price), and exchange or regulatory fees depending on the market. Individually small, together they compound into a serious drag at high turnover.</p>'''),
    ("Why small fees hit small accounts harder",
     r'''<p>If a broker charges a 1-unit minimum commission and your order is tiny, the effective rate can be many times the headline rate. A 0.1% nominal commission on a small order that triggers a fixed minimum may actually cost 1% or more. This is the hidden tax on frequent small trades.</p>
[[TOOL:trade-fee]]'''),
    ("Modeling costs in a backtest",
     r'''<p>At minimum, apply commission on both sides with the per-order minimum, add slippage as a percentage of price, and include market-specific fees. Then compare gross versus net equity curves. If a strategy's edge disappears after costs, it was never a real edge — it was a cost modeling artifact.</p>'''),
  ],
  faq=[
    ("How much slippage should I assume?", "It depends on liquidity and order size. Liquid large-cap stocks may see a few basis points; illiquid names or large orders much more. Measure from real fills if you have them."),
    ("Do fees matter for low-turnover strategies?", "Less so, but they still matter. A strategy turning over its book once a year has negligible cost drag; one turning over daily can be destroyed by it."),
    ("What is breakeven price?", "The exit price at which net proceeds equal total entry cost including fees. It shows how far price must move just to break even."),
    ("Should I include costs during optimization?", "Yes. Optimizing on gross returns reliably selects high-turnover, cost-fragile strategies. Always optimize on net returns."),
  ],
  tool_ids=["trade-fee", "drawdown"], related=["max-drawdown", "backtesting-frameworks"],
)

addart(
  id="base64-utf8", name="Base64 and UTF-8",
  title="Base64 Encoding Explained: UTF-8 and Common Pitfalls",
  description="Why Chinese text turns into garbled characters after Base64 decoding, how UTF-8 relates to Base64, and the correct way to encode and decode text in JavaScript and Python.",
  h1="Base64 and UTF-8: Why Your Text Turns to Garbage",
  lead="Base64 works on bytes, not characters. Get the encoding right on both ends and the garbling disappears.",
  keywords="base64 utf8, base64 chinese garbled, base64 encoder, base64 encoding explained",
  sections=[
    ("Base64 works on bytes",
     r'''<p>Base64 converts binary bytes into an ASCII string. It knows nothing about "characters" or languages. Garbled output almost always means the text was encoded with one character set and decoded with another. The rule is simple: <strong>use the same character set on both ends — in practice, UTF-8.</strong></p>
<p>A Chinese character takes three bytes in UTF-8, so its Base64 form is roughly three times longer. That is normal.</p>'''),
    ("The correct way in code",
     r'''<p>In JavaScript, convert the string to UTF-8 bytes first, then to Base64; reverse the process to decode:</p>
<pre><code>// encode
const bytes = new TextEncoder().encode("你好");
const b64 = btoa(String.fromCharCode(...bytes));
// decode
const bin = atob(b64);
const text = new TextDecoder().decode(Uint8Array.from(bin, c =&gt; c.charCodeAt(0)));</code></pre>
<p>In Python, be explicit about encoding:</p>
<pre><code>import base64
b64 = base64.b64encode("你好".encode("utf-8")).decode("ascii")
text = base64.b64decode(b64).decode("utf-8")</code></pre>'''),
    ("Common pitfalls",
     r'''<ul class="article-list">
<li><strong>Base64 is not encryption</strong>: anyone can decode it. Never use it to protect secrets.</li>
<li><strong>Use URL-safe variants in URLs</strong>: the + and / characters have special meaning in URLs. Substitute - and _, or URL-encode the result.</li>
<li><strong>Decode failures are usually truncation or stray whitespace</strong>: copy the full string and strip extra whitespace.</li>
</ul>'''),
  ],
  faq=[
    ("Why does decoded text look like garbage?", "Usually the string was encoded and decoded with different character sets. Use UTF-8 consistently on both sides."),
    ("Can Base64 hide a password?", "No. Base64 is encoding, not encryption. Use a real encryption algorithm for sensitive data."),
    ("Why does decoding fail?", "Common causes are an incomplete string, illegal characters, or stray whitespace. Copy the complete value and retry."),
    ("What about Base64 in URLs?", "Standard Base64 contains + and /, which are special in URLs. Use the URL-safe variant or URL-encode the result."),
  ],
  tool_ids=["pipeline"], related=["json-formatter", "stock-data-api"],
)

addart(
  id="json-formatter", name="JSON formatter",
  title="JSON Formatter: Common Syntax Errors and How to Fix Them",
  description="A guide to formatting and validating JSON, with the five most common syntax errors — trailing commas, smart quotes, comments, single quotes and unescaped control characters.",
  h1="JSON Formatting and the Five Most Common Errors",
  lead="Formatting JSON makes it readable and catches syntax errors. Here are the mistakes that break it most often.",
  keywords="json formatter, json validator, json syntax error, format json online",
  sections=[
    ("Why format JSON?",
     r'''<p>JSON is the default format for API responses and configuration files. Servers often minify it into a single line, which is hard to read. Formatting adds indentation and line breaks; minifying removes them. Formatting also <strong>validates syntax</strong> — a missing brace or mismatched quote is reported immediately.</p>'''),
    ("Five common syntax errors",
     r'''<ul class="article-list">
<li><strong>Missing or extra commas</strong>: no comma after the last item; commas required between items.</li>
<li><strong>Smart quotes</strong>: JSON requires straight double quotes. Curly quotes cause an immediate error.</li>
<li><strong>Comments</strong>: standard JSON does not allow // or /* */ comments.</li>
<li><strong>Single quotes</strong>: keys and string values must use double quotes.</li>
<li><strong>Unescaped control characters</strong>: newlines and tabs inside strings must be written as \n and \t.</li>
</ul>'''),
    ("Sensitive data and local processing",
     r'''<p>Some online JSON tools upload your data to a server. If your JSON contains API keys or personal information, use a local tool. Everything here runs entirely in the browser — open DevTools and check the Network panel: you will see zero upload requests.</p>
[[TOOL:pipeline]]'''),
  ],
  faq=[
    ("Does formatting change the data?", "No. It only adjusts whitespace and indentation, leaving all keys and values intact. Sorting keys changes their order but not the data."),
    ("Why do I get a syntax error?", "Usually one of: commas, quotes, comments, or control characters. The tool points to the approximate location."),
    ("Can it handle large files?", "Local tools are not limited by server upload caps, but very large files (tens of MB) may briefly freeze the browser. Process in chunks if needed."),
    ("JSON vs JSONL?", "JSON is a complete object or array; JSONL has one independent JSON object per line, common in logs and exports. These tools handle standard JSON."),
  ],
  tool_ids=["pipeline"], related=["base64-utf8", "stock-data-api"],
)


# ============ 渲染辅助 ============
def esc(s):
    return htmllib.escape(s)

def inline_refs(body):
    import re
    def tool_block(tid):
        t = next((x for x in EN_TOOLS if x["id"] == tid), None)
        if not t:
            return ""
        return ('<a class="embed-tool" href="tools/%s.html">'
                '<span class="embed-tool-icon" style="background:%s">%s</span>'
                '<span class="embed-tool-body"><strong>Try the %s</strong><span>%s</span></span>'
                '<span class="embed-tool-go">Open tool →</span></a>'
                % (tid, t["color"], esc(t["icon"]), esc(t["name"]), esc(t["lead"])))
    ad = '<div class="ad-slot" data-ad-slot="article-inline"><span class="ad-slot-label">Advertisement</span></div>'
    out = re.sub(r"\[\[TOOL:([a-z0-9\-]+)\]\]", lambda m: tool_block(m.group(1)), body)
    return out.replace("[[AD]]", ad)


def nav(home_rel, current=""):
    def cls(name):
        return "back-link current" if current == name else "back-link"
    return ('<span class="header-links">'
            '<a href="%sindex.html" class="%s">Tools</a>'
            '<a href="%sarticles.html" class="%s">Guides</a>'
            '<a href="%sresources.html" class="%s">Resources</a>'
            '<a href="%s../index.html" class="back-link lang-switch" title="中文版">中文</a>'
            '</span>') % (home_rel, cls("tools"), home_rel, cls("guides"), home_rel, cls("resources"), home_rel)


def render_en_tool(t):
    jsonld = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "WebApplication", "name": t["name"], "description": t["description"],
             "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any",
             "url": EN_BASE + "/tools/" + t["id"] + ".html",
             "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}},
            {"@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                for q, a in t["faq"]]},
        ],
    }
    steps = "".join("<li>%s</li>" % esc(s) for s in t["steps"])
    faq = "".join("<details class='faq-item'><summary>%s</summary><p>%s</p></details>" % (esc(q), esc(a)) for q, a in t["faq"])
    related = "".join('<a class="rel-link" href="%s.html"><span class="rel-dot" style="background:%s"></span>%s</a>'
                      % (o["id"], o["color"], esc(o["name"])) for o in EN_TOOLS if o["id"] != t["id"])
    return '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="en" href="{canonical}">
<link rel="alternate" hreflang="zh-CN" href="{zh}">
<link rel="stylesheet" href="../styles.css">
<script type="application/ld+json">{jsonld}</script>
</head>
<body>
<header class="site-header"><div class="container header-inner">
  <a href="../index.html" class="logo"><span class="logo-mark">工</span>UtilityHub</a>
  {nav}
</div></header>
<main class="container">
  <nav class="breadcrumb"><a href="../index.html">Home</a><span>/</span><a href="index.html">Tools</a><span>/</span><span>{name}</span></nav>
  <article>
    <div class="article-head"><h1>{h1}</h1><p class="lead">{lead}</p></div>
    <div class="tool-panel">{app_html}</div>
    <section class="content-block"><h2>What is {name}?</h2><p>{intro}</p></section>
    <section class="content-block"><h2>How to use {name}</h2><ol class="steps">{steps}</ol></section>
    <section class="content-block"><h2>FAQ</h2><div class="faq">{faq}</div></section>
    <section class="content-block"><h2>Related tools</h2><div class="related">{related}</div></section>
  </article>
</main>
<footer class="site-footer">UtilityHub · All tools run locally in your browser · For education only, not investment advice</footer>
<script>{app_js}</script>
</body>
</html>
'''.format(title=esc(t["title"]), description=esc(t["description"]), canonical=EN_BASE+"/tools/"+t["id"]+".html",
           zh=SITE+"/tools/"+t["id"]+".html", jsonld=json.dumps(jsonld, ensure_ascii=False),
           nav=nav("../", "tools"), name=esc(t["name"]), h1=esc(t["h1"]), lead=esc(t["lead"]), intro=esc(t["intro"]),
           app_html=t["app_html"], steps=steps, faq=faq, related=related, app_js=t["app_js"])


def render_en_article(a):
    import re
    toc, secs = [], []
    for i, (h, body) in enumerate(a["sections"]):
        anchor = "s%d" % (i + 1)
        toc.append('<a href="#%s">%s</a>' % (anchor, esc(h)))
        secs.append('<section class="content-block" id="%s"><h2>%s</h2>%s</section>' % (anchor, esc(h), inline_refs(body)))
    faq = "".join("<details class='faq-item'><summary>%s</summary><p>%s</p></details>" % (esc(q), esc(v)) for q, v in a["faq"])
    related = "".join('<a class="rel-link" href="%s.html">%s →</a>'
                      % (rid, esc(next((x["name"] for x in EN_ARTICLES if x["id"] == rid), rid))) for rid in a["related"])
    jsonld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": a["h1"], "description": a["description"],
         "datePublished": "2026-12-13", "dateModified": "2026-12-13", "keywords": a["keywords"],
         "author": {"@type": "Organization", "name": "UtilityHub"},
         "mainEntityOfPage": EN_BASE + "/articles/" + a["id"] + ".html"},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": EN_BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Guides", "item": EN_BASE + "/articles.html"},
            {"@type": "ListItem", "position": 3, "name": a["name"], "item": EN_BASE + "/articles/" + a["id"] + ".html"}]},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": v}} for q, v in a["faq"]]},
    ]}
    return '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{description}">
<meta name="keywords" content="{keywords}">
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="en" href="{canonical}">
<link rel="alternate" hreflang="zh-CN" href="{zh}">
<link rel="stylesheet" href="../styles.css">
<script type="application/ld+json">{jsonld}</script>
</head>
<body>
<header class="site-header"><div class="container header-inner">
  <a href="../index.html" class="logo"><span class="logo-mark">工</span>UtilityHub</a>
  {nav}
</div></header>
<main class="container">
  <nav class="breadcrumb"><a href="../index.html">Home</a><span>/</span><a href="articles.html">Guides</a><span>/</span><span>{name}</span></nav>
  <article class="article-page">
    <div class="article-head"><h1>{h1}</h1><p class="lead">{lead}</p><p class="article-meta">Updated Dec 2026 · {mins} min read</p></div>
    <nav class="article-toc"><strong>In this guide</strong><div>{toc}</div></nav>
    <div class="ad-slot ad-top" data-ad-slot="article-top"><span class="ad-slot-label">Advertisement</span></div>
    {secs}
    <section class="content-block"><h2>FAQ</h2><div class="faq">{faq}</div></section>
    <section class="content-block"><h2>Related guides</h2><div class="related">{related}</div></section>
    <div class="ad-slot ad-bottom" data-ad-slot="article-bottom"><span class="ad-slot-label">Advertisement</span></div>
  </article>
</main>
<footer class="site-footer">UtilityHub · All tools run locally in your browser · For education only, not investment advice</footer>
</body>
</html>
'''.format(title=esc(a["title"]), description=esc(a["description"]), keywords=esc(a["keywords"]),
           canonical=EN_BASE+"/articles/"+a["id"]+".html", zh=SITE+"/articles.html",
           jsonld=json.dumps(jsonld, ensure_ascii=False), nav=nav("../", "guides"), name=esc(a["name"]),
           h1=esc(a["h1"]), lead=esc(a["lead"]), mins=max(3, sum(len(b) for _, b in a["sections"])//400),
           toc="".join(toc), secs="".join(secs), faq=faq, related=related)


def render_en_articles_index():
    cards = "".join(
        '<a class="post-card" href="articles/%s.html" data-name="%s"><span class="post-tag">Guide</span>'
        '<h2>%s</h2><p>%s</p><span class="post-meta">Dec 2026 · %s</span></a>'
        % (a["id"], esc(a["name"]+" "+a["keywords"]), esc(a["name"]), esc(a["lead"]), esc(a["name"]))
        for a in EN_ARTICLES
    )
    jsonld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Guides",
              "description": "Practical guides on drawdown, CAGR, position sizing, backtesting and encoding.",
              "url": EN_BASE + "/articles.html"}
    return '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Investing &amp; Coding Guides - UtilityHub</title>
<meta name="description" content="Practical guides on maximum drawdown, CAGR, position sizing, backtesting frameworks, stock data APIs, trading costs, Base64 and JSON.">
<link rel="canonical" href="{site}/articles.html"><link rel="stylesheet" href="styles.css">
<script type="application/ld+json">{jsonld}</script>
</head>
<body>
<header class="site-header"><div class="container header-inner">
  <a href="index.html" class="logo"><span class="logo-mark">工</span>UtilityHub</a>{nav}
</div></header>
<main class="container">
  <section class="hero"><h1>Guides</h1><p>{n} practical articles. Each one embeds the relevant tool so you can read and use it in one place.</p>
    <input type="text" id="postSearch" class="search-box" placeholder="Search guides, e.g. drawdown, CAGR, backtesting…"></section>
  <div id="postCatalog" class="post-grid">{cards}</div>
  <div id="postEmpty" class="empty-hint" style="display:none">No matching guides. Try another keyword.</div>
</main>
<footer class="site-footer">UtilityHub · For education only, not investment advice</footer>
<script>
const inp=document.getElementById("postSearch"),catalog=document.getElementById("postCatalog"),empty=document.getElementById("postEmpty");
inp.addEventListener("input",()=>{{const kw=inp.value.trim().toLowerCase();let total=0;
  catalog.querySelectorAll(".post-card").forEach(c=>{{const hit=c.dataset.name.toLowerCase().includes(kw);
    c.style.display=hit?"":"none";if(hit)total++;}});
  empty.style.display=total?"none":"block";}});
</script>
</body></html>
'''.format(site=EN_BASE, jsonld=json.dumps(jsonld, ensure_ascii=False), nav=nav("", "guides"), n=len(EN_ARTICLES), cards=cards)


def render_en_resources():
    # 国际向资源清单（英文描述）
    groups = [
        ("Market data", [
            ("yfinance", "Free Python access to Yahoo Finance data for global equities, ETFs and crypto.", "https://github.com/ranaroussi/yfinance"),
            ("AKShare", "Open-source Python interface with broad China A-share and macro coverage.", "https://github.com/akfamily/akshare"),
            ("Tushare Pro", "Structured, stable Chinese market data with a points-based API.", "https://tushare.pro"),
            ("Alpha Vantage", "Free-tier API for equities, FX and cryptocurrencies.", "https://www.alphavantage.co"),
            ("Stooq", "Historical daily data with no API key required.", "https://stooq.com"),
        ]),
        ("Backtesting & frameworks", [
            ("vectorbt", "Vectorized backtesting in Python, built for fast parameter sweeps.", "https://github.com/polakowo/vectorbt"),
            ("backtrader", "Event-driven framework with a large tutorial base and flexible design.", "https://github.com/mementum/backtrader"),
            ("Qlib", "Microsoft's open-source platform for ML-driven quant research.", "https://github.com/microsoft/qlib"),
            ("NautilusTrader", "High-performance platform sharing code between backtests and live trading.", "https://github.com/nautechsystems/nautilus_trader"),
            ("LEAN", "Open-source, multi-asset engine used by QuantConnect.", "https://github.com/QuantConnect/Lean"),
            ("QuantStats", "Portfolio analytics and tear sheets from return series.", "https://github.com/ranaroussi/quantstats"),
        ]),
        ("Learning", [
            ("QuantConnect", "Free online backtests and a large library of algorithm examples.", "https://www.quantconnect.com"),
            ("Coursera · Financial Engineering", "University-level courses on quantitative finance and risk.", "https://www.coursera.org"),
        ]),
    ]
    sections = []
    for title, items in groups:
        cards = "".join('<div class="res-card"><div class="res-head"><h3>%s</h3></div><p class="res-meta">%s</p>'
                        '<div class="res-links"><a class="res-link primary" href="%s" target="_blank" rel="noopener">Visit site ↗</a></div></div>'
                        % (esc(name), esc(desc), esc(url)) for name, desc, url in items)
        sections.append('<section class="res-section"><h2>%s</h2><div class="res-grid">%s</div></section>' % (esc(title), cards))
    jsonld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Quant resources",
              "url": EN_BASE + "/resources.html"}
    return '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Quant Resources - Data, Backtesting &amp; Learning - UtilityHub</title>
<meta name="description" content="A curated list of free and open-source quantitative research resources: market data APIs, backtesting frameworks and learning materials.">
<link rel="canonical" href="{site}/resources.html"><link rel="stylesheet" href="styles.css">
<script type="application/ld+json">{jsonld}</script>
</head>
<body>
<header class="site-header"><div class="container header-inner">
  <a href="index.html" class="logo"><span class="logo-mark">工</span>UtilityHub</a>{nav}
</div></header>
<main class="container">
  <section class="hero"><h1>Quant resources</h1><p>A hand-picked index of free and open-source tools for quantitative research. Each entry includes a short, honest description.</p></section>
  {sections}
  <p class="empty-hint">Listings are for reference only. Check each project's license and current status before relying on it.</p>
</main>
<footer class="site-footer">UtilityHub · For education only, not investment advice</footer>
</body></html>
'''.format(site=EN_BASE, jsonld=json.dumps(jsonld, ensure_ascii=False), nav=nav("", "resources"), sections="".join(sections))


def render_en_index():
    cards = []
    for t in EN_TOOLS:
        cards.append('<a class="tool-card" href="tools/%s.html" data-name="%s"><div class="tool-icon" style="background:%s">%s</div>'
                     '<h2>%s</h2><p>%s</p></a>'
                     % (t["id"], esc(t["name"]+" "+t["description"]), t["color"], esc(t["icon"]),
                        esc(t["name"]), esc(t["description"].split(".")[0])))
    jsonld = {"@context": "https://schema.org", "@type": "WebSite", "name": "UtilityHub",
              "url": EN_BASE + "/", "description": "Free browser-local tools for investors and developers.",
              "potentialAction": {"@type": "SearchAction", "target": EN_BASE + "/?q={search_term_string}",
                                  "query-input": "required name=search_term_string"}}
    return '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>UtilityHub - Free Browser-Local Tools for Investors</title>
<meta name="description" content="Free online tools that run entirely in your browser: max drawdown, CAGR, trading fee and encoding pipeline calculators, plus practical investing guides. No uploads, no sign-up.">
<link rel="canonical" href="{site}/">
<link rel="alternate" hreflang="en" href="{site}/">
<link rel="alternate" hreflang="zh-CN" href="{zh}/">
<link rel="stylesheet" href="../styles.css">
<script type="application/ld+json">{jsonld}</script>
</head>
<body>
<header class="site-header"><div class="container header-inner">
  <a href="index.html" class="logo"><span class="logo-mark">工</span>UtilityHub</a>{nav}
</div></header>
<main class="container">
  <section class="hero">
    <h1>Tools that never see your data</h1>
    <p>{n} free tools for investors and developers. Every calculation runs locally in your browser — verify it yourself in the DevTools Network panel.</p>
    <input type="text" id="search" class="search-box" placeholder="Search tools, e.g. drawdown, CAGR, JSON…">
  </section>
  <section class="trust-note"><strong>Verifiably zero uploads</strong>
    <span>Every tool computes in your browser. Nothing is sent to a server. Open DevTools, check the Network panel, run a tool — you will see zero upload requests. That is an architectural guarantee, not a promise.</span></section>
  <div class="promo-row">
  <a class="res-banner" href="articles.html"><div class="res-banner-icon">文</div>
    <div class="res-banner-body"><strong>{nart} practical guides</strong><span>Drawdown, CAGR, position sizing, backtesting frameworks — each guide embeds the tool it describes.</span></div>
    <span class="res-banner-go">Read →</span></a>
  <a class="res-banner post-banner" href="resources.html"><div class="res-banner-icon">目</div>
    <div class="res-banner-body"><strong>Curated quant resources</strong><span>Free market data APIs, backtesting engines and learning material, with honest one-line reviews.</span></div>
    <span class="res-banner-go">Browse →</span></a>
  </div>
  <div id="catalog"><h2 class="cat-title">Investing &amp; coding tools</h2><div class="tool-grid">{cards}</div></div>
  <div id="noResult" class="empty-hint" style="display:none">No matching tools. Try another keyword.</div>
</main>
<footer class="site-footer">UtilityHub · All tools run locally in your browser · For education only, not investment advice</footer>
<script>
const q=document.getElementById("search"),catalog=document.getElementById("catalog"),noResult=document.getElementById("noResult");
q.addEventListener("input",()=>{{const kw=q.value.trim().toLowerCase();let total=0;
  catalog.querySelectorAll(".tool-card").forEach(c=>{{const hit=c.dataset.name.toLowerCase().includes(kw);
    c.style.display=hit?"":"none";if(hit)total++;}});
  catalog.querySelectorAll(".cat-title").forEach(h=>{{const n=h.nextElementSibling;
    h.style.display=n&&[...n.querySelectorAll(".tool-card")].some(c=>c.style.display!=="none")?"":"none";
    if(n)n.style.display=h.style.display;}});
  noResult.style.display=total?"none":"block";}});
</script>
</body></html>
'''.format(site=EN_BASE, zh=SITE, jsonld=json.dumps(jsonld, ensure_ascii=False), nav=nav("", "tools"),
           n=len(EN_TOOLS), nart=len(EN_ARTICLES), cards="".join(cards))


def render_en_sitemap():
    urls = [EN_BASE + "/", EN_BASE + "/articles.html", EN_BASE + "/resources.html"]
    urls += [EN_BASE + "/tools/" + t["id"] + ".html" for t in EN_TOOLS]
    urls += [EN_BASE + "/articles/" + a["id"] + ".html" for a in EN_ARTICLES]
    body = "".join("  <url><loc>%s</loc><changefreq>monthly</changefreq></url>\n" % u for u in urls)
    return '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s</urlset>\n' % body


def main():
    os.makedirs(os.path.join(EN, "tools"), exist_ok=True)
    os.makedirs(os.path.join(EN, "articles"), exist_ok=True)
    files = {
        "index.html": render_en_index(),
        "articles.html": render_en_articles_index(),
        "resources.html": render_en_resources(),
        "sitemap.xml": render_en_sitemap(),
    }
    for name, content in files.items():
        with open(os.path.join(EN, name), "w", encoding="utf-8") as f:
            f.write(content)
    for t in EN_TOOLS:
        with open(os.path.join(EN, "tools", t["id"] + ".html"), "w", encoding="utf-8") as f:
            f.write(render_en_tool(t))
    for a in EN_ARTICLES:
        with open(os.path.join(EN, "articles", a["id"] + ".html"), "w", encoding="utf-8") as f:
            f.write(render_en_article(a))
    print("generated en/: %d tools + %d articles + index/guides/resources/sitemap"
          % (len(EN_TOOLS), len(EN_ARTICLES)))


if __name__ == "__main__":
    main()

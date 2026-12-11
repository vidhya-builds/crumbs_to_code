import json, math, random, http.server, socketserver, os, sys
random.seed(7)
NOW=1797000000000  # fixed demo clock
H=3600_000
c=[];p=64000.0
for i in range(300):
    t=NOW-(300-i)*H
    o=p; drift=math.sin(i/23)*90+ (i/300)*40
    cl=o+drift+random.gauss(0,260); hi=max(o,cl)+abs(random.gauss(0,140)); lo=min(o,cl)-abs(random.gauss(0,140))
    c.append(dict(t=t,o=round(o,2),h=round(hi,2),l=round(lo,2),c=round(cl,2),v=round(abs(random.gauss(40,15)),2))); p=cl
mk=[]
for i in range(20,300,23):
    a='BUY' if (i//23)%2==0 else 'SELL'
    mk.append(dict(t=c[i]['t'],action=a,y=c[i]['c'],confidence=round(0.6+random.random()*0.3,2)))
eq=[];e=10000.0
for i in range(120):
    e*=1+random.gauss(0.0009,0.004); eq.append([NOW-(120-i)*2*H,round(e,2)])
feed=[]
acts=['BUY','HOLD','SELL','HOLD','BUY','HOLD','SELL','BUY']
outs=['WIN','—','WIN','—','LOSS','—','WIN','—']
for i,a in enumerate(acts):
    feed.append(dict(t=NOW-i*5*H,action=a,confidence=round(0.58+0.04*((i*7)%9),2),regime=['trending','ranging'][i%2],outcome=None if outs[i]=='—' else outs[i]))
state=dict(
 meta=dict(symbols=['BTC/USDT'],timeframes=['1h','4h','1d'],symbol='BTC/USDT',timeframe='1h',markers='signals',generated_ms=NOW,db='demo',confidence_gate=0.6),
 honesty=dict(in_sample=False,data_source='demo',warning='',generated_at=NOW,model_vs_baseline=None),
 vitals=dict(risk=dict(state='NORMAL',since_ms=NOW-9*H,transitions_today=2),
   regime=dict(regime='trending',trajectory='strengthening',session='London',in_regime_minutes=135),
   equity=dict(current=eq[-1][1],day_change_pct=1.84,day_pnl_usd=round(eq[-1][1]*0.0184,2),high_water=max(v for _,v in eq),spark=eq[-40:]),
   positions=dict(count=1,unrealized_pnl=86.4,list=[dict(symbol='BTC/USDT',quantity=0.0125)])),
 market=dict(candles=c,markers=mk),
 equity_series=eq, feed=feed,
 diagnostics=dict(warnings=[dict(severity='LOW',regime='ranging',fsm_state='CAUTIOUS',session='Asia',volatility_level='low',occurrences=2)],
   executions=[dict(t=NOW-i*7*H,mode=['TWAP','LIMIT','MARKET'][i%3],price=c[-1-i*7]['c'],slippage_pct=0.012*(i+1),status=['FILLED','FILLED','PARTIAL','FILLED'][i%4]) for i in range(5)],
   failed_alerts=[]),
 fsm=dict(history=[dict(t=NOW-30*H,state='NORMAL',trigger='start'),dict(t=NOW-20*H,state='CAUTIOUS',trigger='drawdown'),dict(t=NOW-14*H,state='NORMAL',trigger='recovery'),dict(t=NOW-9*H,state='NORMAL',trigger='regime')],now_ms=NOW),
 health=dict(db_ok=True,sentiment=dict(has_data=True,stale=False,days_stale=0,last_date='2026-12-11')))
body=json.dumps(state).encode()
class Hd(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
    def do_GET(self):
        if self.path.startswith('/api/state'):
            self.send_response(200); self.send_header('Content-Type','application/json'); self.end_headers(); self.wfile.write(body)
        else: super().do_GET()
socketserver.TCPServer.allow_reuse_address=True
socketserver.TCPServer(('127.0.0.1',int(sys.argv[1])),Hd).serve_forever()

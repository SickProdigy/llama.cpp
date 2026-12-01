import errno,fcntl,hashlib,json,os,pty,re,select,signal,sqlite3,subprocess,termios,threading,time
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from ruamel.yaml import YAML
D=Path('/out');HOME_DIR=D/'profile';tools=json.loads((D/'current-mcp-tools.json').read_text())['tools'];requests=[];main_requests=[];judge_requests=[];mcp_calls=[]
class Handler(BaseHTTPRequestHandler):
 def log_message(self,*a):pass
 def do_DELETE(self):self.send_response(200);self.end_headers()
 def do_GET(self):self.send_response(405);self.end_headers()
 def do_POST(self):
  b=json.loads(self.rfile.read(int(self.headers['Content-Length'])))
  if self.path.startswith('/mcp'):
   method=b.get('method');mcp_calls.append(method)
   if method.startswith('notifications/'):
    self.send_response(204);self.end_headers();return
   if method=='initialize':result={'protocolVersion':b['params'].get('protocolVersion','2024-11-05'),'capabilities':{'tools':{}},'serverInfo':{'name':'offline-schema-control','version':'1'}}
   elif method=='tools/list':result={'tools':tools}
   elif method=='ping':result={}
   else:raise AssertionError('No real tool action permitted')
   payload=json.dumps({'jsonrpc':'2.0','id':b['id'],'result':result}).encode();ct='application/json'
  else:
   requests.append(b);model=b['model']
   if model=='offline-goal-main':
    main_requests.append(b);content='I have started but the synthetic goal is not finished.' if len(main_requests)==1 else 'ACK'
    assert len(main_requests)<=2,'Unexpected additional main turn'
   elif model=='offline-goal-judge':
    judge_requests.append(b);content=json.dumps({'verdict':'done','reason':'scripted native CLI control'})
    assert len(judge_requests)<=2,'Unexpected additional judge call'
   else:content='Offline auxiliary control'
   if b.get('stream'):
    chunks=[{'id':'offline','object':'chat.completion.chunk','created':0,'model':model,'choices':[{'index':0,'delta':{'role':'assistant','content':content},'finish_reason':None}]},{'id':'offline','object':'chat.completion.chunk','created':0,'model':model,'choices':[{'index':0,'delta':{},'finish_reason':'stop'}]}]
    payload=(''.join('data: '+json.dumps(x)+'\n\n' for x in chunks)+'data: [DONE]\n\n').encode();ct='text/event-stream'
   else:
    payload=json.dumps({'id':'offline','object':'chat.completion','created':0,'model':model,'choices':[{'index':0,'message':{'role':'assistant','content':content},'finish_reason':'stop'}],'usage':{'prompt_tokens':1,'completion_tokens':1,'total_tokens':2}}).encode();ct='application/json'
   (D/'requests.json').write_text(json.dumps(requests,indent=2)+'\n')
  self.send_response(200);self.send_header('Content-Type',ct);self.send_header('Content-Length',str(len(payload)));self.end_headers();self.wfile.write(payload)
server=ThreadingHTTPServer(('127.0.0.1',__import__('urllib.parse',fromlist=['urlparse']).urlparse(YAML().load((HOME_DIR/'config.yaml').read_text())['model']['base_url']).port),Handler);thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start();endpoint='http://127.0.0.1:'+str(server.server_port)
y=YAML();c=y.load((HOME_DIR/'config.yaml').read_text());c['model'].update(default='offline-goal-main',base_url=endpoint+'/v1');c['agent']['max_turns']=100;c['goals']['max_turns']=2;c['mcp_servers']['mcp-gitea-hermes']['url']=endpoint+'/mcp';c['terminal']['cwd']='/workspace'
c['custom_providers'][0].update(model='offline-goal-main',base_url=endpoint+'/v1')
for value in c['auxiliary'].values():
 if isinstance(value,dict):value.update(provider='custom',model='offline-aux',base_url=endpoint+'/v1',api_key='isolated-control-only')
c['auxiliary']['goal_judge']={'provider':'custom','model':'offline-goal-judge','base_url':endpoint+'/v1','api_key':'isolated-control-only','max_tokens':4096,'timeout':5,'extra_body':{'max_tokens':4096,'chat_template_kwargs':{'enable_thinking':False}}}
c['telemetry']={'enabled':False,'shared_metrics':{'enabled':False,'send':False,'offer_version':2}}
y.dump(c,(HOME_DIR/'config.yaml').open('w'))
def goal_rows():
 rows=[]
 for f in HOME_DIR.rglob('*'):
  if not f.is_file() or f.suffix not in ['.db','.sqlite','.sqlite3']:continue
  try:
   with sqlite3.connect(f.as_uri()+'?mode=ro',uri=True,timeout=.2) as db:
    for (table,) in db.execute("SELECT name FROM sqlite_master WHERE type='table'"):
     q='"'+table.replace('"','""')+'"';columns=[r[1] for r in db.execute('PRAGMA table_info('+q+')')]
     key=next((v for v in ['key','meta_key','name'] if v in columns),None);value=next((v for v in ['value','value_json','data'] if v in columns),None)
     if not key or not value:continue
     for k,v in db.execute('SELECT "'+key+'","'+value+'" FROM '+q+' WHERE "'+key+'" LIKE ?',('goal:%',)):
      try:
       obj=json.loads(v)
       if isinstance(obj,str):obj=json.loads(obj)
       if isinstance(obj,dict) and 'goal' in obj and 'status' in obj:rows.append({'key':k,'state':obj})
      except (ValueError,TypeError):pass
  except sqlite3.Error:pass
 return rows
master,slave=pty.openpty();fcntl.ioctl(slave,termios.TIOCSWINSZ,__import__('struct').pack('HHHH',40,160,0,0))
def setup_child():os.setsid();fcntl.ioctl(0,termios.TIOCSCTTY,0)
env=dict(os.environ,HOME=str(HOME_DIR),HERMES_HOME=str(HOME_DIR),TERMINAL_CWD='/workspace',HERMES_WRITE_SAFE_ROOT='/workspace:/out/profile/cache/scratch',TERM='xterm-256color',PROMPT_TOOLKIT_NO_CPR='1')
argv=['/opt/hermes/bin/hermes','chat','--cli','--in','/workspace','--accept-hooks','--resume','local-79050b14668c5433b9a508dae0bb4dc618b133db8c2fe33036a773a5f4a839ee'];process=subprocess.Popen(argv,stdin=slave,stdout=slave,stderr=slave,env=env,cwd='/workspace',preexec_fn=setup_child);os.close(slave);os.set_blocking(master,False)
(D/'cli-launch.json').write_text(json.dumps({'argv':argv,'pid':process.pid,'real_native_CLI':True,'oneshot':False},indent=2)+'\n');raw=bytearray();sent=[];goal_sent=False;last_status=0;done_rows=[];error=None;started=time.monotonic()
try:
 while time.monotonic()-started<120:
  readable,_,_=select.select([master],[],[],.1)
  if readable:
   try:chunk=os.read(master,65536)
   except OSError as e:
    if e.errno==errno.EIO:break
    raise
   if chunk:raw.extend(chunk);(D/'console.log').write_bytes(raw)
  clean=re.sub(r'\x1b\[[0-?]*[ -/]*[@-~]','',raw.decode(errors='replace'))
  if not goal_sent:
   assert not main_requests,'Status command unexpectedly entered model'
   if any(line.startswith('  ⏸ Goal (paused') for line in clean.splitlines()) and time.monotonic()-last_status>2:
    text='/goal resume\r';os.write(master,text.encode());sent.append('one goal command');goal_sent=True
   elif not sent and time.monotonic()-started>40:
    os.write(master,b'/goal status\r');last_status=time.monotonic();sent.append('read-only status')
  else:
   done_rows=[r for r in goal_rows() if r['state']['status']=='done']
   if done_rows:
    time.sleep(2);assert len(main_requests)==len(judge_requests)==1;break
  if process.poll() is not None:break
 assert goal_sent,'Native goal command never submitted'
 assert done_rows,'Resumed native goal never persisted done'
 assert len(main_requests)==len(judge_requests)==1,(len(main_requests),len(judge_requests))
 expected=set(json.loads((D/'baseline-tool-names.json').read_text()))|{'clarify'}
 for b in main_requests:
  names={t['function']['name'] for t in b.get('tools',[])};assert names==expected, {'missing':sorted(expected-names),'added':sorted(names-expected)}
  assert b.get('max_tokens')==4096
  system='\n'.join(str(m.get('content','')) for m in b['messages'] if m['role']=='system');assert '# Tool-use enforcement' in system and '# Execution discipline' in system
  assert (Path('/workspace/AGENTS.md').read_text().strip()) in system
 assert done_rows[0]['state']['status']=='done'
 assert done_rows[0]['state']['last_verdict']=='done'
 for b in judge_requests:assert b.get('max_tokens')==4096
 assert done_rows[0]['state']['turns_used']==1
 assert done_rows[0]['key']=='goal:local-79050b14668c5433b9a508dae0bb4dc618b133db8c2fe33036a773a5f4a839ee'
 assert any(m['role']=='assistant' and m.get('content')=='ACK' for m in main_requests[0]['messages'])
 (D/'result.json').write_text(json.dumps({'passed':True,'actual_native_CLI':True,'PTY':True,'main_requests':1,'judge_requests':1,'control':'cross-process-resume','terminal_state':'done','same_native_session':True,'prior_history_retained':True,'same_session_history':True,'goal_rows':done_rows,'native_tools':40,'all_original39_preserved':True,'interactive_tool_added':'clarify','guide_and_headers':True,'sent_input':sent,'GPU_used':False,'real_model_calls':0,'real_forge_calls':0,'model_quality_claim':False},indent=2)+'\n');print('Native CLI resumed paused session and persisted done.',flush=True)
except BaseException as e:
 error=type(e).__name__+': '+str(e);(D/'error.json').write_text(json.dumps({'error':error,'goal_sent':goal_sent,'main_requests':len(main_requests),'judge_requests':len(judge_requests),'goal_rows':goal_rows(),'sent_input':sent},indent=2)+'\n');print(error,flush=True)
finally:
 if process.poll() is None:
  os.killpg(process.pid,signal.SIGTERM)
  try:process.wait(10)
  except subprocess.TimeoutExpired:os.killpg(process.pid,signal.SIGKILL);process.wait()
 os.close(master);server.shutdown();server.server_close();thread.join(5)
 (D/'terminal.json').write_text(json.dumps({'CLI_exit':process.returncode,'controller_error':error,'idle_UI_stopped_after_done':bool(done_rows)},indent=2)+'\n')
if error:raise SystemExit(1)

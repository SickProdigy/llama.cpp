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
    judge_requests.append(b);content=json.dumps({'verdict':'continue' if len(judge_requests)==1 else 'done','reason':'scripted native CLI control'})
    assert len(judge_requests)<=2,'Unexpected additional judge call'
   else:content='Offline auxiliary control'
   if b.get('stream'):
    chunks=[{'id':'offline','object':'chat.completion.chunk','created':0,'model':model,'choices':[{'index':0,'delta':{'role':'assistant','content':content},'finish_reason':None}]},{'id':'offline','object':'chat.completion.chunk','created':0,'model':model,'choices':[{'index':0,'delta':{},'finish_reason':'stop'}]}]
    payload=(''.join('data: '+json.dumps(x)+'\n\n' for x in chunks)+'data: [DONE]\n\n').encode();ct='text/event-stream'
   else:
    payload=json.dumps({'id':'offline','object':'chat.completion','created':0,'model':model,'choices':[{'index':0,'message':{'role':'assistant','content':content},'finish_reason':'stop'}],'usage':{'prompt_tokens':1,'completion_tokens':1,'total_tokens':2}}).encode();ct='application/json'
   (D/'requests.json').write_text(json.dumps(requests,indent=2)+'\n')
  self.send_response(200);self.send_header('Content-Type',ct);self.send_header('Content-Length',str(len(payload)));self.end_headers();self.wfile.write(payload)
server=ThreadingHTTPServer(('127.0.0.1',0),Handler);thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start();endpoint='http://127.0.0.1:'+str(server.server_port)
y=YAML();c=y.load((HOME_DIR/'config.yaml').read_text());c['model'].update(default='offline-goal-main',base_url=endpoint+'/v1');c['agent']['max_turns']=100;c['goals']['max_turns']=4;c['mcp_servers']['mcp-gitea-hermes']['url']=endpoint+'/mcp';c['terminal']['cwd']='/workspace'
c['custom_providers'][0].update(model='offline-goal-main',base_url=endpoint+'/v1')
for value in c['auxiliary'].values():
 if isinstance(value,dict):value.update(provider='custom',model='offline-aux',base_url=endpoint+'/v1',api_key='isolated-control-only')
c['auxiliary']['goal_judge']={'provider':'custom','model':'offline-goal-judge','base_url':endpoint+'/v1','api_key':'isolated-control-only','max_tokens':4096,'timeout':5,'extra_body':{'max_tokens':4096,'chat_template_kwargs':{'enable_thinking':False}}}
c['telemetry']={'enabled':False,'shared_metrics':{'enabled':False,'send':False,'offer_version':2}}
y.dump(c,(HOME_DIR/'config.yaml').open('w'))
os.environ.update(HOME=str(HOME_DIR),HERMES_HOME=str(HOME_DIR))
from hermes_state import SessionDB
from hermes_cli import goals
parent='20261201_075959_qualification_parent';child='20261201_080000_qualification_child'
db=SessionDB(HOME_DIR/'state.db')
db.create_session(parent,'cli',model='offline-goal-main',cwd='/workspace')
manager=goals.GoalManager(parent);manager.set('Produce ACK when the synthetic qualification goal is complete.',max_turns=4)
db.end_session(parent,'compression');db.create_session(child,'cli',parent_session_id=parent,model='offline-goal-main',cwd='/workspace')
assert goals.migrate_goal_to_session(parent,child,reason='CPU qualification of observed native migration boundary')
assert goals.GoalManager(parent).state.status=='cleared'
child_manager=goals.GoalManager(child);assert child_manager.is_active();child_manager.pause(reason='qualification explicit resume')
from native_cli_episode import run_episode,goal_rows,current_goal_rows
raw=goal_rows(HOME_DIR);assert len(raw)==2;assert current_goal_rows(HOME_DIR,raw)[0]['key']=='goal:'+child
try:
 result=run_episode(profile=HOME_DIR,workspace='/workspace',output=D/'episode',observer=D/'observe_cli_episode_turn.py',resume=child,timeout=120)
 assert result['status']=='native_goal_done',result
 assert result['goal_rows'][0]['key']=='goal:'+child
 assert len(main_requests)==2 and len(judge_requests)==2
 raw=goal_rows(HOME_DIR);assert len(raw)==2 and next(v for v in raw if v['key']=='goal:'+parent)['state']['status']=='cleared'
 expected=set(json.loads((D/'baseline-tool-names.json').read_text()))|{'clarify'}
 for q in main_requests:assert {tool['function']['name'] for tool in q['tools']}==expected and q['max_tokens']==4096
 (D/'result.json').write_text(json.dumps({'passed':True,'native_SessionDB_and_goal_migration_APIs':True,'actual_native_CLI_resume_and_continuation':True,'automatic_midturn_compression_triggered':False,'driver_result':result,'raw_goals':raw,'main_requests':len(main_requests),'judge_requests':len(judge_requests),'all40tools':True,'real_model_calls':0,'GPU_used':False},indent=2)+'\n')
finally:
 server.shutdown();server.server_close();thread.join(5)

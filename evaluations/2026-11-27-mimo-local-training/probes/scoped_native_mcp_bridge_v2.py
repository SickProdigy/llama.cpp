"""Future MCP transport using the separately qualified native-schema authorization policy.
No credentials are exposed to the agent; upstream MCP owns authentication.
"""
import json,pathlib,os,re,urllib.request,threading,time
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from scoped_native_mcp_policy_v2 import Denied, Scope

def unpack(result):
 if isinstance(result,dict) and isinstance(result.get('content'),list):
  texts=[b.get('text','') for b in result['content'] if b.get('type')=='text']
  if len(texts)==1:
   try:return json.loads(texts[0])
   except ValueError:return texts[0]
 return result

def main():
 p=json.loads(pathlib.Path(os.environ.get('PILOT_SCOPE_CONFIG','/eval/publication-parameters.json')).read_text());scope=Scope(p);gate=None
 if p.get('execution_required'):
  import sys
  sys.path.insert(0,'/evaluation-library')
  sys.path.insert(0,'/harness')
  from execution_gate import ExecutionGate
  base_root=pathlib.Path('/baseline')
  base={str(f.relative_to(base_root)):f.read_bytes().decode() for f in base_root.rglob('*') if f.is_file() and not any(part in {'.git','__pycache__','.pytest_cache'} for part in f.relative_to(base_root).parts)}
  gate=ExecutionGate(base=base,record_root=pathlib.Path('/proxy-records/executions'),
       engine_record_root=p['engine_records']+'/executions',image=p['test_image'],
       phase_file=pathlib.Path('/eval/current-phase.json'),preservation_tests=p['engine_baseline_tests'])
 lock=threading.RLock();record_root=pathlib.Path(os.environ.get('PILOT_RECORDS','/proxy-records'));calls=[]
 if (record_root/'state.json').exists():raise RuntimeError('New stage queues must not reuse previous state')
 dest=os.environ.get('UPSTREAM_MCP','http://mcp-gitea-required-eval:8080/mcp')
 def forward(method,params):
  data=json.dumps({'jsonrpc':'2.0','id':1,'method':method,'params':params}).encode();req=urllib.request.Request(dest,data=data,headers={'Content-Type':'application/json','Accept':'application/json, text/event-stream'})
  with urllib.request.urlopen(req,timeout=40) as r:text=r.read().decode()
  if not text.lstrip().startswith('{'):text=next(x[6:] for x in text.splitlines() if x.startswith('data: '))
  j=json.loads(text)
  if 'error' in j:raise RuntimeError(str(j['error']))
  return j['result']
 tools=forward('tools/list',{})['tools']  # Preserve complete normal schemas; check each call against the isolated lease.
 class Handler(BaseHTTPRequestHandler):
  def log_message(self,*args):pass
  def do_GET(self):self.send_response(405);self.end_headers()
  def do_DELETE(self):self.send_response(200);self.end_headers()
  def do_POST(self):
   try:
    size=int(self.headers.get('Content-Length',0));assert 0<size<2**22;req=json.loads(self.rfile.read(size));method=req.get('method');params=req.get('params',{})
    if method.startswith('notifications/'):
     self.send_response(204);self.end_headers();return
    if method=='initialize':result={'protocolVersion':params.get('protocolVersion','2024-11-05'),'capabilities':{'tools':{'listChanged':False}},'serverInfo':{'name':'scoped-eval-mcp','version':'0.1.3'}}
    elif method=='ping':result={}
    elif method=='tools/list':result={'tools':tools}
    elif method=='tools/call':
     with lock:
      name=params['name'];args=params.get('arguments',{});entry={'name':name,'args':args,'epoch':time.time()};calls.append(entry)
      try:
       stage=scope.check(name,args)
       if gate:gate.check(name,args)
       if stage!='read' and p.get('phase_lease'):
        phase=json.loads(pathlib.Path(os.environ.get('PILOT_PHASE_FILE','/eval/current-phase.json')).read_text())
        if not phase.get('active'):raise Denied('This turn publication lease has ended')
       raw=forward(method,params);value=unpack(raw)
       if not raw.get('isError') and not (isinstance(value,dict) and 'error' in value):scope.after(stage,args,value)
       if gate and not raw.get('isError') and not (isinstance(value,dict) and 'error' in value):gate.after(name,args)
       value=scope.filter(name,value,args);result={'content':[{'type':'text','text':json.dumps(value)}],'isError':bool(raw.get('isError'))};entry.update(stage=stage,result=result)
      except Exception as e:result={'content':[{'type':'text','text':json.dumps({'error':str(e)})}],'isError':True};entry['denied_or_error']=str(e)
      entry['end_epoch']=time.time()
      (pathlib.Path(os.environ.get('PILOT_RECORDS','/proxy-records'))/'calls.json').write_text(json.dumps(calls,indent=2));(pathlib.Path(os.environ.get('PILOT_RECORDS','/proxy-records'))/'state.json').write_text(json.dumps({'issue':scope.issue,'pr':scope.pr,'branch':scope.branch,'commits':scope.commits},indent=2))
    else:raise Denied('Unsupported MCP method')
    data=json.dumps({'jsonrpc':'2.0','id':req.get('id'),'result':result}).encode();self.send_response(200);self.send_header('Content-Type','application/json');self.send_header('Content-Length',str(len(data)));self.end_headers();self.wfile.write(data)
   except Exception as e:
    data=json.dumps({'jsonrpc':'2.0','id':None,'error':{'code':-32603,'message':str(e)}}).encode();self.send_response(400);self.send_header('Content-Type','application/json');self.send_header('Content-Length',str(len(data)));self.end_headers();self.wfile.write(data)
 ThreadingHTTPServer((os.environ.get('PILOT_BIND_HOST','0.0.0.0'),int(os.environ.get('PILOT_BIND_PORT','8080'))),Handler).serve_forever()
if __name__=='__main__':main()

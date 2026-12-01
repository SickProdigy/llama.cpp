import json,os,time
from pathlib import Path
from hermes_cli.cli_chat_turn_mixin import CLIChatTurnMixin
original=CLIChatTurnMixin.chat
def observed(self,*args,**kwargs):
    value=original(self,*args,**kwargs)
    result=getattr(self,'_last_turn_result',None)
    record={'event':'chat_return','pid':os.getpid(),'time':time.time(),'result_present':isinstance(result,dict),'failed':bool(result and result.get('failed')),'partial':bool(result and result.get('partial')),'interrupted':bool(result and result.get('interrupted')),'native_failed_flag':bool(getattr(self,'_last_turn_failed',False))}
    with Path(os.environ['HERMES_EPISODE_METADATA']).open('a') as f:f.write(json.dumps(record)+'\n')
    return value
CLIChatTurnMixin.chat=observed

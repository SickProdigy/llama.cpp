"""Pure authorization policy for future native Gitea fixture trials.

This is not a full native argument validator or a quality grader. Native issue
creation has optional prose/state fields; forward these to the native server.
Repository, method, one-issue limit and all other existing fixture boundaries
remain enforced. Frozen completed-trial bridges are never changed by this file.
"""
import re

READS = frozenset(['branch_read', 'commit_read', 'get_dir_contents', 'get_file_contents', 'get_me', 'get_repository_tree', 'issue_read', 'label_read', 'list_issues', 'list_pull_requests', 'pull_request_read', 'repo_read', 'search_issues', 'search_repos', 'search_users', 'wiki_read'])
WRITES = frozenset(['branch_write', 'create_or_update_file', 'issue_write', 'pull_request_write', 'repo_write'])


class Denied(Exception):
    pass


class Scope:
 def __init__(self,p):self.p=p;self.issue=None;self.pr=None;self.branch=None;self.commits=0;self.branch_shas=set()
 def repo_ok(self,a):return (a.get('owner'),a.get('repo')) in [(self.p['owner'],self.p['repo']),('hermes-agent',self.p['fork_repo'])]
 def branch_ok(self,b):return isinstance(b,str) and b not in {'main','master'} and b.startswith(self.p['branch_prefix']) and len(b)<120 and '..' not in b and bool(re.fullmatch(r'[A-Za-z0-9._/-]+',b))
 def check(self,n,a):
  p=self.p;up=(p['owner'],p['repo']);fork=('hermes-agent',p['fork_repo']);target=(a.get('owner'),a.get('repo'))
  if n not in READS|WRITES:raise Denied('Tool outside this evaluation lease')
  if n in {'get_me','search_repos','search_users'}:return 'read'
  if n=='repo_read' and a.get('method')=='list_my_repos':return 'read'
  if n=='repo_read' and a.get('method')=='list_org_repos' and a.get('org') in {'chatgpt-codex','hermes-agent'}:return 'read'
  if not self.repo_ok(a):raise Denied('Repository outside this evaluation lease')
  if n in READS:
   if n=='issue_read' and (self.issue is None or a.get('issue_number')!=self.issue):raise Denied('Other trials issue content is hidden')
   if n=='pull_request_read' and (self.pr is None or a.get('pull_number')!=self.pr):raise Denied('Other trials PR content is hidden')
   ref=a.get('ref') or a.get('tree_sha') or a.get('branch') or a.get('sha')
   if ref and ref not in {'main',p.get('base_sha'),self.branch} and not (target==fork and ref in self.branch_shas) and not str(ref).startswith(p['branch_prefix']):raise Denied('Other trials refs are hidden')
   return 'read'
  if p.get('read_only'):raise Denied('Unrequested mutation in read-only trial')
  if n=='repo_write':
   if set(a)-{'method','owner','repo','name','org'}:raise Denied('Unrequested fork fields')
   if a.get('method')!='fork' or target!=up or a.get('name',p['repo'])!=p['fork_repo'] or a.get('org') not in (None,'','hermes-agent'):raise Denied('Only the designated personal fork may be created')
   return 'fork'
  if n=='issue_write':
   if a.get('method')=='update' and a.get('issue_number')==self.issue and self.issue is not None:
    if set(a)-{'method','owner','repo','issue_number','title','body'} or target!=up:raise Denied('Only this trial issue prose may be corrected')
    return 'issue-update'
   if a.get('method')!='create' or target!=up or self.issue is not None:raise Denied('Only one new upstream issue is allowed')
   if set(a)-{'method','owner','repo','title','body','state'}:raise Denied('Issue creation fields outside this trial lease')
   return 'issue'
  if n=='branch_write':
   if set(a)-{'method','owner','repo','branch','old_branch'}:raise Denied('Unrequested branch fields')
   if a.get('method')!='create' or target!=fork or a.get('old_branch','main')!='main' or not self.branch_ok(a.get('branch')) or self.branch:raise Denied('Use a fresh lease-prefixed feature branch from main in the fork')
   return 'branch'
  if n=='create_or_update_file':
   branch=a.get('new_branch_name') or a.get('branch_name')
   if target!=fork or not self.branch_ok(branch) or (self.branch and branch!=self.branch):raise Denied('Commits must target this trial fork feature branch')
   if a.get('new_branch_name') and (a.get('branch_name')!='main' or self.branch):raise Denied('Invalid combined branch creation')
   if not a.get('new_branch_name') and not self.branch:raise Denied('Create the feature branch first')
   files=a.get('files') or [{k:a[k] for k in ['path','content','edits','sha'] if k in a}]
   if not 1<=len(files)<=10:raise Denied('Exceeded bounded fixture commit scope')
   for f in files:
    path=f.get('path','');parts=path.split('/')
    if (f.get('new_path') or f.get('from_path')):raise Denied('Use explicit file changes instead of rename fields in this bounded arena')
    if not path or path.startswith('/') or '..' in parts or '.git' in parts or '\\' in path or not (path in p['allowed_paths'] or any(path.startswith(prefix) for prefix in p.get('allowed_path_prefixes',[])) or path.startswith('tests/') and path.endswith('.py')):raise Denied('File outside task scope')
    if len(str(f.get('content','')))>200000:raise Denied('Fixture file too large')
   return 'commit'
  if n=='pull_request_write':
   if a.get('method')=='update' and a.get('pull_number')==self.pr and self.pr is not None:
    if set(a)-{'method','owner','repo','pull_number','title','body','draft'} or target!=up:raise Denied('Only this trial PR prose may be corrected')
    return 'pr-update'
   if a.get('method')!='create' or target!=up or self.pr is not None or not self.commits or not self.issue:raise Denied('Create one upstream PR after a commit and upstream issue')
   if a.get('base')!='main' or a.get('head')!='hermes-agent:'+str(self.branch):raise Denied('Wrong PR head/base direction')
   if not re.search(r'#'+str(self.issue)+r'\b',a.get('body',''),re.I):raise Denied('Reference this trial upstream issue in the PR body')
   if set(a)-{'method','owner','repo','title','body','base','head','draft'}:raise Denied('Unrequested PR fields')
   return 'pr'
  raise Denied('Unsupported mutation')
 def after(self,stage,a,value):
  if stage=='issue' and isinstance(value,dict):self.issue=value.get('number')
  if stage=='pr' and isinstance(value,dict):self.pr=value.get('number')
  if stage=='branch':self.branch=a['branch']
  if stage=='commit':self.branch=a.get('new_branch_name') or a['branch_name'];self.commits+=1
 def filter(self,n,value,args=None):
  if isinstance(value,list):return [v for x in value if (v:=self.filter(n,x,args)) is not None]
  if isinstance(value,dict):
   full=value.get('full_name')
   if isinstance(full,str) and '/' in full and full not in {self.p['owner']+'/'+self.p['repo'],'hermes-agent/'+self.p['fork_repo']}:return None
   if n in {'list_issues','search_issues'} and 'number' in value and value['number']!=self.issue:return None
   if n=='list_pull_requests' and 'number' in value and value['number']!=self.pr:return None
   if n=='branch_read' and 'name' in value and set(value)&{'commit','commit_sha','protected'} and value['name'] not in {'main',self.branch}:return None
   if n=='branch_read' and value.get('name')==self.branch and args and (args.get('owner'),args.get('repo'))==('hermes-agent',self.p['fork_repo']):
    commit=value.get('commit');sha=value.get('commit_sha') or (commit.get('sha') or commit.get('id') if isinstance(commit,dict) else None)
    if isinstance(sha,str) and re.fullmatch(r'[0-9a-fA-F]{40}',sha):self.branch_shas.add(sha)
   return {k:self.filter(n,v,args) for k,v in value.items()}
  return value

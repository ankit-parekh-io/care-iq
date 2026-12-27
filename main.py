from context import Store,execute,Path,json,time
ROLES={'Summary':'clinical','Reconcile':'pharmacy','Accounts':'billing'}
def access(s,role,case,scope):
    if role not in ROLES or ROLES[role]!=scope:
        s.record(role,'deny',scope,case,time.perf_counter())
        return 'Denied before retrieval'
    record=s.get(role,scope,case)
    if role=='Summary':
        text=record['note']+' / '+(record['followup'] or 'Follow-up field missing')
    elif role=='Reconcile':
        conflict=sorted(set(record['listed'])&set(record['excluded']))
        text='Human review: '+', '.join(conflict) if conflict else 'No overlapping codes'
    else:text=record['invoice']+' / '+record['status']
    s.put(role,scope,case+'-result',text)
    return text
def run(s):
    records=json.loads(Path('cases.json').read_text())
    for case,parts in records.items():
        for scope,values in parts.items():s.put('Intake',scope,case,values)
    decisions=[]
    for case in records:
        for role in ROLES:
            for scope in ('clinical','pharmacy','billing'):
                start=len(s.log)
                result=access(s,role,case,scope)
                events=s.log[start:]
                allowed=ROLES[role]==scope
                assert [e['op'] for e in events]==(['read','write'] if allowed else ['deny'])
                decisions.append(dict(case=case,role=role,scope=scope,result=result,allowed=allowed,
                                      events=[e['id'] for e in events]))
    return dict(decisions=decisions,roles=ROLES)
if __name__=='__main__':execute('CareIQ',run)

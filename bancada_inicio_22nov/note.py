import sys
from activity import W,m
def note(key,text,phase,next_action,paths):
    p=m.call({'operation':'project','reference':str(m.REF)},mission=False)
    record={'id':key,'kind':'fact','statute':'REAL','text':text,'sources':[{'kind':'measurement','ref':str(W/x),'sha256':m.sha(W/x)} for x in paths]}
    r=m.call({'operation':'transition','reference':str(m.REF),'actor':{'id':m.ACTOR,'kind':'agent'},'expected_revision':p['receipt']['revision'],'event_id':key,'changes':{'records':[record],'flow':{'phase':phase,'next_action':next_action}}},mission=False)
    print({'revision':r['revision'],'event_id':r['event_id']})
if __name__=='__main__':note(*sys.argv[1:5],sys.argv[5:])

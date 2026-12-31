"""Offline session version preference prototype. No tracking or deployment."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Variant:
    id:str
    revision:int
    vertical:str
    contract:str
    qualified:bool=True
    supported:bool=True
    simplification:bool=False

@dataclass(frozen=True)
class Preference:
    current:str|None=None
    opted_in:bool=False
    accepted_contract:str|None=None
    request_simpler:bool=False
    retain_current:bool=False

def recommend(variants, vertical, preference=Preference()):
    """Preview only, not a rollout. No behavioral inference or database writes."""
    available=tuple(v for v in variants if v.vertical==vertical and v.qualified and v.supported)
    if len({v.id for v in variants})!=len(variants):raise ValueError('duplicate variant')
    if not available:return {'state':'HOLD_NO_QUALIFIED_VARIANT','variant':None,'authority':False}
    current=next((v for v in available if v.id==preference.current),None)
    if preference.current and current is None:return {'state':'HOLD_UNSUPPORTED_OR_UNKNOWN_CURRENT','variant':None,'authority':False}
    latest=max(available,key=lambda x:(x.revision,x.id))
    if current is None:return {'state':'OFFER_INITIAL','variant':latest.id,'authority':False}
    if preference.retain_current:return {'state':'KEEP_CURRENT','variant':current.id,'authority':False}
    compatible=[v for v in available if v.contract==current.contract and v.revision>current.revision]
    if preference.request_simpler:
        simpler=[v for v in compatible if v.simplification]
        if simpler:return {'state':'OFFER_SIMPLER','variant':current.id,'candidate':max(simpler,key=lambda x:x.revision).id,'authority':False}
    if latest.revision<=current.revision:return {'state':'KEEP_CURRENT','variant':current.id,'authority':False}
    if latest.contract!=current.contract and preference.accepted_contract!=latest.contract:
        return {'state':'ASK_FUNCTIONAL_CONSENT','variant':current.id,'candidate':latest.id,'authority':False}
    if preference.opted_in:return {'state':'PREVIEW_UPDATE','variant':latest.id,'previous':current.id,'authority':False}
    return {'state':'OFFER_UPDATE','variant':current.id,'candidate':latest.id,'authority':False}

def aggregate(cohorts, minimum=5):
    """Use only previously aggregated synthetic counts, not user events."""
    if type(minimum)is not int or minimum<2:raise ValueError('invalid minimum')
    result=[]
    for name,total,completed,errors in cohorts:
        if not all(type(x)is int for x in (total,completed,errors)) or not 0<=completed<=total or not 0<=errors<=total:raise ValueError('invalid count')
        if total<minimum:result.append({'variant':name,'state':'INSUFFICIENT_SAMPLE'})
        else:result.append({'variant':name,'state':'OBSERVED_AGGREGATE','sessions':total,'completion_rate':completed/total,'error_rate':errors/total})
    return result

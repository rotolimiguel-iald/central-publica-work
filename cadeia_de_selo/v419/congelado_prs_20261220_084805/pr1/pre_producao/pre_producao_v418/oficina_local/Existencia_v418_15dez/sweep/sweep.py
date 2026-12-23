"""Exact CNF by minimum-degree elimination with explicit local tables.

A raw clause forbids one assignment. A projected factor is a dictionary
of all permitted boundary tuples, with a pivot witness for each tuple.
Tables are never compressed algebraically. Both pivot bits and every
factor in the bucket are tested for every key, even on impossible inputs.
"""
from collections import Counter
from itertools import combinations, product
from operator import itemgetter


def normalize(raw, cost):
    names, clauses = set(), []
    inconsistent = False
    for row in raw:
        signs = {}
        tautology = False
        for lit in row:
            if type(lit) is not int or lit == 0:
                raise ValueError('expected nonzero signed integer literals')
            name = abs(lit)
            names.add(name)
            if name in signs:
                cost['repeated_names'] += 1
                if signs[name] != (lit < 0):
                    tautology = True
            signs[name] = lit < 0
        if tautology:
            cost['ignored_tautologies'] += 1
        elif not signs:
            cost['empty_clauses'] += 1
            inconsistent = True
        else:
            scope = tuple(sorted(signs))
            clauses.append((scope,tuple(signs[x] for x in scope)))
            cost['clause_slots'] += len(scope)
    return names,clauses,inconsistent


def plan(clauses):
    """Pay for all candidate degree inspections and all potential fill pairs."""
    adj = {}
    cost = Counter(candidate_degrees=0,input_pairs=0,fill_pair_tests=0,
                   fill_edges=0,initial_edges=0,neighbor_deletions=0)
    for scope,_ in clauses:
        for x in scope:
            adj.setdefault(x,set())
        for x,y in combinations(scope,2):
            cost['input_pairs'] += 1
            if y not in adj[x]:
                cost['initial_edges'] += 1
                adj[x].add(y)
                adj[y].add(x)
    schedule = []
    while adj:
        cost['candidate_degrees'] += len(adj)
        # The largest name wins a tie.
        x = min(adj,key=lambda v:(len(adj[v]),-v))
        neighbors = tuple(sorted(adj.pop(x)))
        for y in neighbors:
            adj[y].remove(x)
            cost['neighbor_deletions'] += 1
        for y,z in combinations(neighbors,2):
            cost['fill_pair_tests'] += 1
            if z not in adj[y]:
                cost['fill_edges'] += 1
                adj[y].add(z)
                adj[z].add(y)
        schedule.append((x,neighbors))
    return schedule,cost


def solve(formula):
    raw = [tuple(row) for row in formula]
    setup = Counter(raw_clauses=len(raw),raw_literals=sum(map(len,raw)),
                    clause_slots=0,dispatch_slots=0,compiled_slots=0)
    names,clauses,failed = normalize(raw,setup)
    schedule,order_cost = plan(clauses)
    positions = {x:j for j,(x,_) in enumerate(schedule)}
    bins = {x:[] for x in positions}
    def dispatch(scope,forbidden,allowed):
        setup['dispatch_slots'] += len(scope)
        bins[min(scope,key=positions.__getitem__)].append((scope,forbidden,allowed))
    for scope,word in clauses:
        dispatch(scope,word,None)

    # Count exact inner-loop event totals. There are no breaks on failures.
    work = Counter(keys=0,peak_keys=0,pivot_trials=0,raw_checks=0,
                   table_lookups=0,argument_bits=0,permitted_keys=0,
                   stored_bits=0,true_extensions=0,empty_tables=0)
    trace = []
    for x,neighbors in schedule:
        size = len(neighbors)
        key_count = 1 << size
        trial_count = 2*key_count
        work['keys'] += key_count
        work['peak_keys'] = max(work['peak_keys'],key_count)
        work['pivot_trials'] += trial_count
        col = {v:i for i,v in enumerate(neighbors+(x,))}
        compiled = []
        scopes = set()
        for scope,forbidden,table in bins.pop(x):
            assert x in scope
            scopes.update(scope)
            slots = tuple(col[v] for v in scope)
            # itemgetter on a singleton returns a scalar; keep uniform tuples.
            read = itemgetter(*slots) if len(slots)>1 else (lambda w,j=slots[0]:(w[j],))
            compiled.append((read,forbidden,table))
            setup['compiled_slots'] += len(scope)
            work['argument_bits'] += trial_count*len(scope)
            work['raw_checks' if table is None else 'table_lookups'] += trial_count
        assert scopes==set(col)
        allowed = {}
        for key in product((False,True),repeat=size):
            for bit in (False,True):
                row = key+(bit,)
                good = True
                for read,forbidden,table in compiled:
                    observed = read(row)
                    if table is None:
                        if observed==forbidden:
                            good = False
                    elif observed not in table:
                        good = False
                if good:
                    work['true_extensions'] += 1
                    allowed.setdefault(key,bit)
        work['permitted_keys'] += len(allowed)
        work['stored_bits'] += len(allowed)*(size+1)
        if not allowed:
            work['empty_tables'] += 1
        trace.append((x,neighbors,allowed))
        if neighbors:
            dispatch(neighbors,None,allowed)
        elif () not in allowed:
            failed = True
    hist = Counter(len(nb) for x,nb in schedule)
    width = max(hist,default=0)
    n = len(schedule)
    assert work['keys']==sum(count*2**k for k,count in hist.items())
    assert work['keys']<=n*2**width
    assert order_cost['candidate_degrees']==n*(n+1)//2
    assert work['raw_checks']+work['table_lookups']<=(len(clauses)+n)*2**(width+1)
    model = None
    if not failed:
        model = {x:False for x in names}
        for x,neighbors,table in reversed(trace):
            model[x] = table[tuple(model[y] for y in neighbors)]
        assert all(any(model[abs(lit)]==(lit>0) for lit in row) for row in raw)
        work['reconstruction_keys'] = n
        work['reconstruction_bits'] = sum(len(nb) for x,nb in schedule)
    return dict(status='UNSAT' if failed else 'SAT',n_input=len(names),n=n,
                setup=setup,order_cost=order_cost,width=width,
                width_histogram={str(i):hist[i] for i in sorted(hist)},
                sweep=work,order=[x for x,_ in schedule],witness=model)

"""Assign fictional grouped records to deterministic cross-validation folds without splitting groups."""
import argparse, json, math, re, sys
from pathlib import Path
from collections import Counter, defaultdict


def require(ok, message='invalid input'):
    if not ok: raise ValueError(message)


def ident(s):
    require(isinstance(s,str) and 0 < len(s) <= 128 and bool(re.fullmatch(r'[A-Za-z0-9_.:-]+',s)), 'invalid identifier')
    return s


def integer(n,low=0,high=10**9):
    require(type(n) is int and low<=n<=high, 'invalid integer')
    return n


def number(n,low=-10**9,high=10**9):
    require(type(n) in (float,int) and low<=n<=high, 'invalid number')
    return n


def rows(x,limit=10000):
    require(isinstance(x,list) and len(x)<=limit, 'invalid list')
    return x


def fields(x, keys):
    require(isinstance(x,dict) and set(x)==set(keys.split()), 'invalid fields')
    return x

def analyze(p):
    fields(p,'records k'); k=integer(p['k'],2,100); groups=defaultdict(list); seen=set()
    for e in rows(p['records']):
        fields(e,'id group'); key=ident(e['id']); group=ident(e['group']); require(key not in seen,'duplicate record'); seen.add(key); groups[group].append(key)
    require(len(groups)>=k,'too few groups'); folds=[[] for _ in range(k)]; loads=[0]*k
    for group,ids in sorted(groups.items(),key=lambda item:(-len(item[1]),item[0])):
        i=min(range(k),key=lambda j:(loads[j],j)); folds[i].append({'group':group,'records':sorted(ids)}); loads[i]+=len(ids)
    return {'folds':folds,'counts':loads,'imbalance':max(loads)-min(loads)}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input',type=Path)
    args=parser.parse_args()
    try:
        require(args.input.is_file(),'regular file required')
        with args.input.open('rb') as stream: data=stream.read(2_000_001)
        require(len(data)<=2_000_000,'input too large')
        print(json.dumps(analyze(json.loads(data)),indent=2,allow_nan=False))
    except (OSError,ValueError,TypeError,KeyError,OverflowError,RecursionError):
        parser.exit(2,'Invalid input\n')

if __name__=='__main__': main()

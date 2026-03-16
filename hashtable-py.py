#!/usr/bin/env python3
"""Hash table implementation with chaining."""
import argparse
class HashTable:
    def __init__(s,size=64): s.size=size;s.buckets=[[] for _ in range(size)];s.count=0
    def _hash(s,k): return hash(k)%s.size
    def set(s,k,v):
        b=s.buckets[s._hash(k)]
        for i,(ek,_) in enumerate(b):
            if ek==k: b[i]=(k,v);return
        b.append((k,v));s.count+=1
    def get(s,k):
        for ek,ev in s.buckets[s._hash(k)]:
            if ek==k: return ev
        return None
    def delete(s,k):
        b=s.buckets[s._hash(k)]
        for i,(ek,_) in enumerate(b):
            if ek==k: b.pop(i);s.count-=1;return True
        return False
    def items(s): return [(k,v) for b in s.buckets for k,v in b]
    def load_factor(s): return s.count/s.size
def main():
    p=argparse.ArgumentParser();p.add_argument("--demo",action="store_true")
    a=p.parse_args()
    if a.demo:
        h=HashTable()
        for k,v in [("hello","world"),("foo","bar"),("python","rocks")]: h.set(k,v)
        print("Items:",h.items()); print("Get 'foo':",h.get("foo")); print(f"Load: {h.load_factor():.2f}")
if __name__=="__main__": main()

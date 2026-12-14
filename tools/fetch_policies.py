#!/usr/bin/env python3
"""Refreshes tools/policies.json (the built-in copy of the Dream Cake Builder policies). Run before tools/build.py."""
import json, os, urllib.request
K = 'sb_publishable_6ruYyVr__8c65Az5WCsiaA_jD9AcOgb'
r = urllib.request.Request('https://gcorvodfcxhumesttwvj.supabase.co/rest/v1/rpc/shop_policies', data=json.dumps({'p_slug': 'sprinklemesilly'}).encode(),
                           headers={'apikey': K, 'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json'})
d = json.load(urllib.request.urlopen(r, timeout=30))
assert d and d.get('policies'), 'no policies returned'
json.dump(d, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'policies.json'), 'w', encoding='utf-8'), ensure_ascii=False)
print('saved', len(d['policies']), 'policies')

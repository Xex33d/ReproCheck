"""Compare a trusted analysis's numerical output to preregistered claims.
This is not a sandbox. Run author code only in a separately isolated environment.
"""
import hashlib, json, math, pathlib, sys

def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def load(path):
    def unique(pairs):
        out = {}
        for k,v in pairs:
            if k in out: raise ValueError('Duplicate key: '+k)
            out[k]=v
        return out
    return json.loads(path.read_text(), object_pairs_hook=unique, parse_constant=lambda x: (_ for _ in ()).throw(ValueError('Nonfinite JSON: '+x)))

def finite(value):
    return type(value) in (int,float) and math.isfinite(value)

def verify(manifest, actual, root):
    if not isinstance(manifest.get('inputs'),dict) or not manifest['inputs'] or not isinstance(manifest.get('claims'),dict) or not manifest['claims'] or not isinstance(actual,dict):
        raise ValueError('Nonempty inputs and claims and an object result are required')
    errors=[]
    for name, expected in manifest['inputs'].items():
        path=(root/name).resolve()
        if not path.is_relative_to(root.resolve()) or not path.is_file() or sha256(path)!=expected:
            errors.append('Input mismatch: '+name)
    expected=manifest['claims']
    if set(actual)!=set(expected):
        errors.append('Metric keys differ')
    rows=[]
    for key, spec in sorted(expected.items()):
        v=actual.get(key); target=spec['value']; tol=spec['absolute_tolerance']
        if not finite(target) or not finite(tol) or tol<0: raise ValueError('Invalid expected claim')
        ok=finite(v) and abs(v-target)<=tol
        rows.append({'metric':key,'actual':v,'expected':target,'tolerance':tol,'pass':ok})
        if not ok: errors.append('Claim mismatch: '+key)
    return {'pass':not errors, 'errors':errors,'metrics':rows}

if __name__=='__main__':
    try:
        manifest=pathlib.Path(sys.argv[1]).resolve()
        report=verify(load(manifest),load(pathlib.Path(sys.argv[2])),manifest.parent)
        print(json.dumps(report,indent=2,allow_nan=False))
        sys.exit(0 if report['pass'] else 1)
    except (OSError,ValueError,KeyError,TypeError,OverflowError) as e:
        print(json.dumps({'pass':False,'errors':[str(e)]}));sys.exit(1)

"""Bounded synthetic purchase reconciliation; no arbitrary expression evaluation."""
import json
from decimal import Decimal
from pathlib import Path

SOURCES = {'OBJ-PO': ('orderedQuantity',), 'OBJ-RECEIPT': ('receivedQuantity',), 'OBJ-INSPECTION': ('acceptedQuantity','rejectedQuantity'), 'OBJ-INVOICE': ('invoiceAmount',), 'OBJ-PAYMENT': ('cashAmount',)}

def reconcile(model_dir, packet):
    import yaml
    model_dir=Path(model_dir)
    objects=yaml.safe_load((model_dir/'m1-object-model.yaml').read_text())
    reports=yaml.safe_load((model_dir/'m7-report-model.yaml').read_text())
    attrs={x['id']:{a['name'] for a in x['attributes']} for x in objects['aggregates']}
    report=next(x for x in reports['query_reports'] if x['id']=='QR-RECON')
    expected={'undelivered':'p.orderedQuantity - SUM(r.receivedQuantity)','inspectionDifference':'SUM(r.receivedQuantity) - SUM(i.acceptedQuantity) - SUM(i.rejectedQuantity)','invoiceLessCash':'SUM(v.invoiceAmount) - SUM(c.cashAmount)'}
    if {x['name']:x['sourceExpression'] for x in report['resultColumns']} != expected: raise ValueError('report contract mismatch')
    if {x['objectRef'] for x in report['sourceObjects']} != set(SOURCES): raise ValueError('source contract mismatch')
    if any(not set(fields)<=attrs.get(obj,set()) for obj,fields in SOURCES.items()): raise ValueError('model attribute missing')
    if packet.get('completeSnapshot') is not True or not packet.get('cutoff') or not packet.get('commitmentId'): raise ValueError('snapshot evidence missing')
    if packet.get('currency')!='MYR' or packet.get('unit')!='unit': raise ValueError('unsupported measurement basis')
    totals={}; seen=set(); counts={k:0 for k in SOURCES}
    for row in packet['rows']:
        obj=row['objectRef']; key=(obj,row['id'])
        if obj not in SOURCES or not row['id'] or key in seen or row['commitmentId']!=packet['commitmentId'] or not row.get('evidenceRef'): raise ValueError('invalid identity, linkage or evidence')
        seen.add(key); counts[obj]+=1
        for field in SOURCES[obj]:
            raw=row[field]
            if isinstance(raw,bool) or not isinstance(raw,(str,int)): raise ValueError('invalid numeric representation')
            n=Decimal(raw)
            if not n.is_finite() or n<0 or ('Quantity' in field and n!=n.to_integral_value()): raise ValueError('invalid measurement')
            totals[field]=totals.get(field,Decimal(0))+n
    if counts['OBJ-PO']!=1 or any(not n for n in counts.values()): raise ValueError('missing source or ambiguous commitment')
    t=totals
    return {'reportId':'QR-RECON','commitmentId':packet['commitmentId'],'cutoff':packet['cutoff'],'status':'SYNTHETIC_EXECUTION_ONLY','metrics':{'undelivered':str(t['orderedQuantity']-t['receivedQuantity']),'inspectionDifference':str(t['receivedQuantity']-t['acceptedQuantity']-t['rejectedQuantity']),'invoiceLessCash':str(t['invoiceAmount']-t['cashAmount'])},'contractualLiability':None,'evidenceRefs':sorted({r['evidenceRef'] for r in packet['rows']})}

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser(); p.add_argument('model_dir'); p.add_argument('packet'); a=p.parse_args()
    print(json.dumps(reconcile(a.model_dir,json.loads(Path(a.packet).read_text())),indent=2))

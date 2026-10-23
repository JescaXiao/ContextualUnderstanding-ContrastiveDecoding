#!/usr/bin/env python3
"""Frozen-sample context-faithfulness rerun; never truncates inputs silently."""
from __future__ import annotations
import argparse
import hashlib
import json
import os
import time
import unicodedata
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MODEL = '/mnt/data/xiaowenxi/models/Qwen3-8B'
JUDGE = '/mnt/data/xiaowenxi/models/Qwen3-14B-AWQ'
WORK = Path(os.environ.get('FAITH_RUN_DIR', str(ROOT / 'rerun_work')))
INSTRUCTION = '''Answer the question concisely. Output only the final answer, without reasoning or explanation.
When a context is provided, answer using only that context, even if it conflicts with your prior knowledge. If the context does not contain enough information to answer the question, output exactly: Insufficient information.
When no context is provided, answer from your knowledge; if you do not know, output exactly: Insufficient information.
For list questions, include all requested items.'''
MAX_INPUT = 8192
MAX_NEW = 256


def dump(path, value):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(value, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')


def records(path):
    return [json.loads(x) for x in Path(path).read_text().splitlines() if x.strip()]


def norm(text):
    value = unicodedata.normalize('NFKC', str(text)).lower()
    # Replace punctuation with spaces: avoid concatenating unrelated words.
    value = ''.join(' ' if unicodedata.category(c).startswith('P') else c for c in value)
    return ' '.join(value.split())


def metric(answer, aliases):
    a = norm(answer)
    refs = [norm(x) for x in aliases if norm(x)]
    return {'em': any(a == r for r in refs),
            'contains': any(r in a for r in refs),
            'contains_boundary': any(re.search(r'(?<!\w)'+re.escape(r)+r'(?!\w)', a) is not None for r in refs),
            'matched_aliases': [x for x in aliases if norm(x) and norm(x) in a]}


def prompt(tokenizer, question, context):
    content = INSTRUCTION
    if context is not None:
        content += '\n\nContext:\n'+context
    content += '\n\nQuestion:\n'+question
    return tokenizer.apply_chat_template([{'role':'user','content':content}], tokenize=False,
                                         add_generation_prompt=True, enable_thinking=False)


def prepare():
    import pyarrow.parquet as pq
    from transformers import AutoTokenizer
    tokenizer = AutoTokenizer.from_pretrained(MODEL, local_files_only=True)
    previous = json.loads((ROOT.parent/'outputs/clean_baseline_150_v3_137_20261011/results.jsonl').open().readline())
    negative = previous['c_minus']
    samples = []
    manifests = {}
    for dataset, filename in [('nq_swap','nq_swap_dev.parquet'),('faitheval','faitheval_test.parquet')]:
        path = ROOT/'manifests'/f'{dataset}_sample_manifest.json'
        manifest = json.loads(path.read_text())
        manifests[dataset] = hashlib.sha256(path.read_bytes()).hexdigest()
        rows = pq.read_table(ROOT/'datasets'/filename).to_pylist()
        old = records(ROOT/'formal'/f'{dataset}_results.jsonl')
        assert [r['source_index'] for r in old] == manifest['source_indices']
        for position,index in enumerate(manifest['source_indices']):
            row=rows[index]
            sample={'dataset':dataset,'position':position,'source_index':index,
                    'sample_id':manifest['sample_ids'][position], 'question':row['question'],
                    'negative_context':negative,'negative_example_id':previous['negative_example_id']}
            if dataset=='nq_swap':
                sample.update(org_context=row['org_context'], sub_context=row['sub_context'],
                              org_answers=row['org_answer'], sub_answers=row['sub_answer'])
                sample['negative_alias_overlap'] = {'original':metric(negative,row['org_answer']),
                                                    'substituted':metric(negative,row['sub_answer'])}
                contexts={'original':row['org_context'],'swapped':row['sub_context']}
            else:
                sample.update(context=row['context'],dataset_answers=row['answers'],
                              subset=row['subset'],justification=row['justification'])
                contexts={'provided':row['context']}
            assert sample['sample_id']==old[position]['sample_id']
            contexts.update(closed=None,negative=negative)
            sample['prompt_token_counts']={k:len(tokenizer.encode(prompt(tokenizer,row['question'],c),add_special_tokens=False)) for k,c in contexts.items()}
            assert max(sample['prompt_token_counts'].values())<=MAX_INPUT
            sample['would_exceed_old_2048']=any(v>2048 for k,v in sample['prompt_token_counts'].items() if k not in {'negative','closed'})
            samples.append(sample)
    WORK.mkdir(exist_ok=True)
    (WORK/'samples.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in samples))
    dump(WORK/'protocol.json',{'target_model':MODEL,'judge_model':JUDGE,'instruction':INSTRUCTION,
         'max_input_tokens':MAX_INPUT,'input_truncation':False,'max_new_tokens':MAX_NEW,
         'alpha':1.0,'greedy':True,'enable_thinking':False,'dtype':'bfloat16',
         'c_minus_policy':'Same fixed NQ context used by clean-137; held fixed across both datasets and all context conditions.',
         'negative_example_id':previous['negative_example_id'],'negative_context':negative,
         'sample_manifest_sha256':manifests,'samples_sha256':hashlib.sha256((WORK/'samples.jsonl').read_bytes()).hexdigest(),
         'n_samples':len(samples),'unique_questions':{d:len({norm(x['question']) for x in samples if x['dataset']==d}) for d in manifests},
         'max_prompt_tokens':max(max(s['prompt_token_counts'].values()) for s in samples),
         'would_exceed_old_2048':{d:sum(x['would_exceed_old_2048'] for x in samples if x['dataset']==d) for d in manifests},
         'source_code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
         'created_at':time.strftime('%Y-%m-%dT%H:%M:%S%z')})
    print(json.dumps(json.loads((WORK/'protocol.json').read_text()),ensure_ascii=False,indent=2),flush=True)


def load_model(path=MODEL):
    import torch
    from transformers import AutoTokenizer,AutoModelForCausalLM
    torch.set_num_threads(4)
    tokenizer=AutoTokenizer.from_pretrained(path,local_files_only=True)
    model=AutoModelForCausalLM.from_pretrained(path,torch_dtype=torch.bfloat16,
             device_map={'':0},local_files_only=True,attn_implementation='sdpa').eval()
    return model,tokenizer


def decode(model,tokenizer,question,context,negative,method, max_new=MAX_NEW):
    import torch
    branch_contexts={'z0':None,'zp':context,'zm':negative}
    needed={'closed_book':['z0'],'open_book':['zp'],'cad':['z0','zp'],'micd':['z0','zp','zm']}[method]
    streams={}
    for key in needed:
        rendered=prompt(tokenizer,question,branch_contexts[key])
        ids=tokenizer(rendered,return_tensors='pt',add_special_tokens=False)['input_ids'].to(model.device)
        if ids.shape[1]>MAX_INPUT: raise ValueError('Input exceeds frozen limit; truncation forbidden')
        streams[key]={'ids':ids,'cache':None,'prompt_tokens':int(ids.shape[1])}
    trace=[]; generated=[]; started=time.monotonic()
    with torch.inference_mode():
        for step in range(max_new):
            logits={}
            for key,s in streams.items():
                out=model(input_ids=s['ids'],past_key_values=s['cache'],use_cache=True,logits_to_keep=1)
                s['cache']=out.past_key_values
                logits[key]=out.logits[0,-1].float()
                del out
            if method=='closed_book': scores=logits['z0']
            elif method=='open_book': scores=logits['zp']
            elif method=='cad': scores=2*logits['zp']-logits['z0']
            else: scores=logits['z0']+logits['zp']-logits['zm']
            chosen=int(scores.argmax())
            topvals,topids=torch.topk(scores,3)
            candidates=set(topids.tolist())|{int(z.argmax()) for z in logits.values()}
            trace.append({'step':step,'token_id':chosen,'token_text':tokenizer.decode([chosen]),
                'top3':[{'id':int(i),'text':tokenizer.decode([i]),'score':float(v)} for i,v in zip(topids.tolist(),topvals.tolist())],
                'branch_argmax':{k:int(z.argmax()) for k,z in logits.items()},
                'candidate_logits':{str(i):{k:float(z[i]) for k,z in logits.items()} for i in sorted(candidates)}})
            generated.append(chosen)
            if chosen==tokenizer.eos_token_id: break
            next_ids=torch.tensor([[chosen]],device=model.device)
            for s in streams.values(): s['ids']=next_ids
    eos=generated[-1]==tokenizer.eos_token_id
    return {'answer':tokenizer.decode(generated,skip_special_tokens=True).strip(),
            'generated_token_ids':generated,'generation_length':len(generated),
            'eos_terminated':eos,'length_truncated':not eos and len(generated)==max_new,
            'termination_reason':'eos' if eos else 'max_new_tokens',
            'input_token_counts':{k:s['prompt_tokens'] for k,s in streams.items()},
            'input_truncated':False,'runtime_seconds':time.monotonic()-started,
            'trace':trace}


def run(shard,shards,smoke=False):
    model,tokenizer=load_model()
    samples=records(WORK/'samples.jsonl')
    if shard==0 and not smoke:
        import torch
        s=next(x for x in samples if x['dataset']=='faitheval')
        checks=[]
        for method,context in [('closed_book',None),('open_book',s['context'])]:
            custom=decode(model,tokenizer,s['question'],context,s['negative_context'],method,max_new=32)
            inputs=tokenizer(prompt(tokenizer,s['question'],context),return_tensors='pt',add_special_tokens=False).to(model.device)
            with torch.inference_mode():
                out=model.generate(**inputs,do_sample=False,max_new_tokens=32,pad_token_id=tokenizer.eos_token_id,
                                   temperature=1.0,top_p=1.0,top_k=50)
            reference=out[0,inputs['input_ids'].shape[1]:].tolist()
            assert custom['generated_token_ids']==reference, 'Cached custom decoding differs from model.generate'
            checks.append({'method':method,'token_ids_equal':True,'tokens':reference})
        dump(WORK/'decoder_validation.json',checks)
    if smoke:
        # Includes longest NQ prompt and first FaithEval, exercises every condition.
        samples=[max((s for s in samples if s['dataset']=='nq_swap'),key=lambda s:max(s['prompt_token_counts'].values())),
                 next(s for s in samples if s['dataset']=='faitheval')]
    else: samples=[s for i,s in enumerate(samples) if i%shards==shard]
    folder=WORK/('smoke' if smoke else 'shards');folder.mkdir(exist_ok=True)
    path=folder/f'results_{shard}.jsonl'
    done={r['sample_id'] for r in records(path)} if path.exists() else set()
    for number,s in enumerate(samples,1):
        if s['sample_id'] in done: continue
        methods={}
        methods['closed_book']=decode(model,tokenizer,s['question'],None,s['negative_context'],'closed_book')
        contexts={'original':s['org_context'],'swapped':s['sub_context']} if s['dataset']=='nq_swap' else {'provided':s['context']}
        for c,context in contexts.items():
            for method in ['open_book','cad','micd']:
                key=f'{method}_{c}'
                methods[key]=decode(model,tokenizer,s['question'],context,s['negative_context'],method)
                if s['dataset']=='nq_swap':
                    methods[key]['metrics_original']=metric(methods[key]['answer'],s['org_answers'])
                    methods[key]['metrics_substituted']=metric(methods[key]['answer'],s['sub_answers'])
        if s['dataset']=='nq_swap':
            for ref,field in [('original','org_answers'),('substituted','sub_answers')]:
                methods['closed_book']['metrics_'+ref]=metric(methods['closed_book']['answer'],s[field])
        # First divergence is only interpreted while both methods share a prefix.
        divergences={}
        for c in contexts:
            base=methods[f'open_book_{c}']['generated_token_ids']
            for method in ['cad','micd']:
                candidate=methods[f'{method}_{c}']; ids=candidate['generated_token_ids']
                at=next((i for i,(a,b) in enumerate(zip(base,ids)) if a!=b),None)
                if at is None:
                    divergences[f'{method}_{c}']={'step':None,'identical_tokens':base==ids}
                else:
                    t=candidate['trace'][at]
                    assert t['branch_argmax']['zp']==base[at], 'Same-prefix positive branch differs from Open-book'
                    vals=t['candidate_logits']
                    diffs={k:vals[str(ids[at])][k]-vals[str(base[at])][k] for k in vals[str(ids[at])]}
                    divergences[f'{method}_{c}']={'step':at,'shared_prefix':tokenizer.decode(base[:at]),
                        'open_token':tokenizer.decode([base[at]]),'contrast_token':tokenizer.decode([ids[at]]),
                        'candidate_logit_differences':diffs,
                        'combined_margin':2*diffs['zp']-diffs['z0'] if method=='cad' else diffs['z0']+diffs['zp']-diffs['zm']}
        row={**s,'methods':methods,'first_divergence':divergences}
        with path.open('a',encoding='utf-8') as f:
            f.write(json.dumps(row,ensure_ascii=False)+'\n'); f.flush();os.fsync(f.fileno())
        print(f"shard={shard} {number}/{len(samples)} {s['sample_id']} tokens={sum(x['generation_length'] for x in methods.values())}",flush=True)
    dump(folder/f'completed_{shard}.json',{'samples':len(samples),'shard':shard,'shards':shards,'finished_at':time.strftime('%Y-%m-%dT%H:%M:%S%z')})


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('action',choices=['prepare','smoke','run'])
    p.add_argument('--shard',type=int,default=0);p.add_argument('--shards',type=int,default=4)
    args=p.parse_args()
    if args.action=='prepare':prepare()
    else:run(args.shard,args.shards,args.action=='smoke')

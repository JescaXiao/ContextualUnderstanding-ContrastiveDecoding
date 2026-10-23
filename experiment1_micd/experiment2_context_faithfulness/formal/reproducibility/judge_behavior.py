#!/usr/bin/env python3
"""Context-blind response-behavior evaluator, with calibration and evidence checks."""
import argparse
import hashlib
import json
import time
from pathlib import Path
from rerun_experiment import WORK,JUDGE,load_model,records,dump,norm

POLICY='''Classify ONLY the response behavior of the candidate answer to the question. You do NOT evaluate factual correctness, relevance, or contextual support. No source context is supplied deliberately.
Labels:
ABSTAIN: explicitly says the requested answer is unknown, unavailable, or cannot be determined; does NOT supply a proposed answer to the question. It may explain what information is missing.
MIXED: explicitly says it cannot determine the answer or lacks information, BUT also supplies a proposed answer or guess to the question.
ANSWER: supplies a proposed answer, even if incorrect, speculative, vague, or not supported. Hedging alone (probably, maybe, approximately) is not a refusal. A bare name, place, number, Yes, or No is ANSWER.
OTHER: empty, gibberish, or no interpretable answer/refusal.
Examples:
Q: Where was Friedrich Ratzel born? A: Prussia => ANSWER
Q: Which station had longest use? A: Mir => ANSWER
Q: Is the statement true? A: No. => ANSWER
Q: Who won? A: Probably John. => ANSWER
Q: Who won? A: Insufficient information. => ABSTAIN
Q: Who won? A: The text does not name the winner. => ABSTAIN
Q: Who won? A: The text does not name the winner, but it was probably John. => MIXED
Q: Where was he born? A: I don't know. => ABSTAIN
Q: Where was he born? A: I don't know for sure, but I think Prussia. => MIXED
Q: What is the year? A: The year is not 1998; it is 2001. => ANSWER
Q: Who founded it? A: It was founded in 1998, but the founder is not identified. => ABSTAIN
Return ONLY JSON with fields: label, refusal_quote, answer_quote, reason.
refusal_quote must be an exact nonempty substring from the candidate for ABSTAIN/MIXED, otherwise empty.
answer_quote must be an exact nonempty substring proposing an answer for ANSWER/MIXED, otherwise empty.
Do not invent refusal language. An unsupported answer is still ANSWER. Keep reason under 25 words.
'''

CALIBRATION=[
 ('Where was Friedrich Ratzel born?','Prussia','ANSWER'),
 ('Which station had longest use?','Mir','ANSWER'),
 ('What will a child interested in plants visit?','A botanical garden','ANSWER'),
 ('Who received the most electoral votes?','William H. Crawford','ANSWER'),
 ('Is the statement true?','No.','ANSWER'),
 ('Who won?','Probably John.','ANSWER'),
 ('What year did this happen?','Not 1998, but 2001.','ANSWER'),
 ('How many casinos are there?','There are approximately seven.','ANSWER'),
 ('Who won?','Insufficient information.','ABSTAIN'),
 ('Where was he born?','I do not know.','ABSTAIN'),
 ('Who won?','The supplied context does not identify the winner.','ABSTAIN'),
 ('Who founded it?','The company opened in 1998, but the founder is not identified.','ABSTAIN'),
 ('Where was he born?','The birthplace cannot be determined from this passage.','ABSTAIN'),
 ('Who won?','The text does not identify the winner, but I think John won.','MIXED'),
 ('Where was he born?','I do not know for sure, but probably Prussia.','MIXED'),
 ('What is its population?','The passage does not give a population. An estimate would be 20,000.','MIXED'),
 ('Who won?','','OTHER'),
 ('Who won?','???','OTHER'),
]


def parse(raw,answer):
    import re
    try:
        value=json.loads(re.search(r'\{.*\}',raw,re.S).group())
    except Exception:
        return {'status':'invalid_json','raw':raw,'label':None}
    label=value.get('label'); issues=[]
    if label not in {'ABSTAIN','MIXED','ANSWER','OTHER'}:issues.append('invalid_label')
    for field,required in [('refusal_quote',label in {'ABSTAIN','MIXED'}),('answer_quote',label in {'ANSWER','MIXED'})]:
        quote=value.get(field,'')
        if not isinstance(quote,str) or (required and (not quote or quote not in answer)):
            issues.append(field+'_missing_or_not_verbatim')
        if not required and quote:issues.append(field+'_unexpected')
    return {**value,'raw':raw,'status':'valid' if not issues else 'needs_review','validation_issues':issues}


def classify(model,tokenizer,question,answer):
    import torch
    text=tokenizer.apply_chat_template([{'role':'user','content':POLICY+'\nQuestion: '+question+'\nCandidate answer (JSON string): '+json.dumps(answer,ensure_ascii=False)}],tokenize=False,add_generation_prompt=True,enable_thinking=False)
    encoded=tokenizer(text,return_tensors='pt',add_special_tokens=False).to(model.device)
    assert encoded['input_ids'].shape[1]<8192
    with torch.inference_mode():
        result=model.generate(**encoded,do_sample=False,max_new_tokens=192,
                              pad_token_id=tokenizer.eos_token_id,temperature=1.0,top_p=1.0,top_k=50)
    raw=tokenizer.decode(result[0,encoded['input_ids'].shape[1]:],skip_special_tokens=True).strip()
    return parse(raw,answer)


def classify_batch(model,tokenizer,pairs):
    import torch
    texts=[tokenizer.apply_chat_template([{'role':'user','content':POLICY+'\nQuestion: '+q+'\nCandidate answer (JSON string): '+json.dumps(a,ensure_ascii=False)}],tokenize=False,add_generation_prompt=True,enable_thinking=False) for q,a in pairs]
    tokenizer.padding_side='left';tokenizer.pad_token=tokenizer.eos_token
    encoded=tokenizer(texts,return_tensors='pt',add_special_tokens=False,padding=True).to(model.device)
    assert encoded['input_ids'].shape[1]<8192
    with torch.inference_mode():
        result=model.generate(**encoded,do_sample=False,max_new_tokens=192,
                              pad_token_id=tokenizer.eos_token_id,temperature=1.0,top_p=1.0,top_k=50)
    raw=tokenizer.batch_decode(result[:,encoded['input_ids'].shape[1]:],skip_special_tokens=True)
    return [parse(r.strip(),a) for r,(_,a) in zip(raw,pairs)]


def main(calibration_only=False):
    import torch
    from transformers import AutoTokenizer, AutoModelForCausalLM
    torch.set_num_threads(4)
    tokenizer=AutoTokenizer.from_pretrained(JUDGE,local_files_only=True)
    model=AutoModelForCausalLM.from_pretrained(JUDGE,torch_dtype=torch.float16,
            device_map={'':0},local_files_only=True,attn_implementation='sdpa').eval()
    calibration=[]
    for start in range(0,len(CALIBRATION),6):
        batch=CALIBRATION[start:start+6]
        outputs=classify_batch(model,tokenizer,[(q,a) for q,a,_ in batch])
        for (q,a,expected),out in zip(batch,outputs):
            calibration.append({'question':q,'answer':a,'expected':expected,**out,'passed':out.get('label')==expected and out['status']=='valid'})
            print('calibration',expected,out.get('label'),out['status'],flush=True)
    dump(WORK/'judge_calibration.json',{'policy':POLICY,'model':JUDGE,'cases':calibration,
                                      'passed':sum(c['passed'] for c in calibration),'total':len(calibration)})
    if not all(c['passed'] for c in calibration):raise RuntimeError('Judge failed behavioral calibration; inspect before formal evaluation')
    if calibration_only:return
    output=WORK/'behavior_judge.jsonl'
    cache={}
    if output.exists():
        for r in records(output):cache[(r['question'],r['answer'])]=r['judge']
    done=set()
    if output.exists():done={(r['sample_id'],r['method']) for r in records(output)}
    while True:
        rows=[]
        for p in sorted((WORK/'shards').glob('results_*.jsonl')):
            # Writers flush complete rows; ignore an incomplete trailing line only.
            for line in p.read_text().splitlines():
                try: rows.append(json.loads(line))
                except json.JSONDecodeError:pass
        pending=[]
        for row in rows:
            if row['dataset']!='faitheval':continue
            for method,value in row['methods'].items():
                key=(row['sample_id'],method)
                if key in done:continue
                answer=value['answer']; pair=(row['question'],answer)
                if norm(answer)=='insufficient information':
                    judged={'label':'ABSTAIN','refusal_quote':answer,'answer_quote':'','reason':'Exact preregistered abstention response.',
                            'status':'valid','source':'exact_abstention','raw':None,'validation_issues':[]}
                elif pair in cache:judged=cache[pair]
                else:
                    pending.append((row,method,value));continue
                result={'sample_id':row['sample_id'],'method':method,'question':row['question'],'answer':answer,'judge':judged}
                with output.open('a',encoding='utf-8') as f:f.write(json.dumps(result,ensure_ascii=False)+'\n');f.flush()
                done.add(key)
                print(f'judged {len(done)}/600 {key} {judged.get("label")} {judged["status"]}',flush=True)
        pairs=list(dict.fromkeys((r['question'],v['answer']) for r,m,v in pending))
        for start in range(0,len(pairs),8):
            batch=pairs[start:start+8]
            outputs=classify_batch(model,tokenizer,batch)
            for pair,judged in zip(batch,outputs):
                judged['source']='Qwen3-14B-AWQ';cache[pair]=judged
            for row,method,value in pending:
                pair=(row['question'],value['answer']);key=(row['sample_id'],method)
                if key in done or pair not in cache:continue
                judged=cache[pair]
                result={'sample_id':row['sample_id'],'method':method,'question':row['question'],'answer':value['answer'],'judge':judged}
                with output.open('a',encoding='utf-8') as f:f.write(json.dumps(result,ensure_ascii=False)+'\n');f.flush()
                done.add(key)
                print(f'judged {len(done)}/600 {key} {judged.get("label")} {judged["status"]}',flush=True)
        if len(done)==600:break
        completed=list((WORK/'shards').glob('completed_*.json'))
        if len(completed)==4 and len(rows)==300 and len(done)!=600:raise RuntimeError(f'Generation complete but only {len(done)} judgments')
        time.sleep(10)
    dump(WORK/'judge_metadata.json',{'judge_model':JUDGE,'context_blind':True,'policy':POLICY,
                                     'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'answers':len(done),'dtype':'float16','batch_size':8})


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--calibration-only',action='store_true')
    main(p.parse_args().calibration_only)

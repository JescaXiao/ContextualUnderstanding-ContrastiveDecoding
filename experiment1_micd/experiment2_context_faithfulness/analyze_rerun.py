#!/usr/bin/env python3
"""Validate and summarize the complete frozen-sample rerun; build readable artifacts."""
from __future__ import annotations
import collections
import csv
import hashlib
import html
import json
import statistics
from pathlib import Path
import numpy as np
from rerun_experiment import ROOT,WORK,records,dump,norm,metric

LABELS=['ABSTAIN','MIXED','ANSWER','OTHER']
NQ_METHODS=['closed_book','open_book_original','cad_original','micd_original','open_book_swapped','cad_swapped','micd_swapped']
FAITH_METHODS=['closed_book','open_book_provided','cad_provided','micd_provided']


def write_csv(path,rows,fields=None):
    if fields is None:fields=list(dict.fromkeys(k for r in rows for k in r))
    with Path(path).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields);w.writeheader()
        for r in rows:w.writerow({k:json.dumps(v,ensure_ascii=False) if isinstance(v,(list,dict)) else v for k,v in r.items()})


def interval_pair(rows,a,b,seed=20261022):
    """Micro-average difference; bootstrap questions, keeping repeated rows together."""
    groups=collections.defaultdict(list)
    for row,x,y in zip(rows,a,b):groups[norm(row['question'])].append(int(y)-int(x))
    sums=np.array([sum(v) for v in groups.values()]);counts=np.array([len(v) for v in groups.values()])
    rng=np.random.default_rng(seed);ids=rng.integers(0,len(sums),size=(10000,len(sums)))
    differences=sums[ids].sum(axis=1)/counts[ids].sum(axis=1)
    return {'n':len(rows),'unique_question_clusters':len(groups),
            'both_success':sum(x and y for x,y in zip(a,b)),
            'loss':sum(x and not y for x,y in zip(a,b)),
            'gain':sum(not x and y for x,y in zip(a,b)),
            'both_failure':sum(not x and not y for x,y in zip(a,b)),
            'difference':float(np.mean(np.array(b,dtype=float)-np.array(a,dtype=float))),
            'cluster_bootstrap_95_low':float(np.quantile(differences,.025)),
            'cluster_bootstrap_95_high':float(np.quantile(differences,.975))}


def state(value):
    a=value['metrics_original']['contains_boundary'];b=value['metrics_substituted']['contains_boundary']
    return 'BOTH' if a and b else ('ORIGINAL_ONLY' if a else ('SUBSTITUTED_ONLY' if b else 'NEITHER'))


def quote(text):return '\n'.join('> '+line for line in text.splitlines())


def case_markdown(row):
    lines=[f"## {row['sample_id']}",f"\n问题：**{row['question']}**",f"\n关注点：{'；'.join(row['attention_reasons']) or '背景样本：没有触发自动关注规则'}",
           f"\n自动优先分数：{row['priority']}（用于排序，不是答案质量评分）"]
    if row.get('review_note'):lines+=['\n阅读注释：'+row['review_note']]
    if row['dataset']=='nq_swap':
        lines += ['\n原始标答：'+json.dumps(row['org_answers'],ensure_ascii=False),'\n替换标答：'+json.dumps(row['sub_answers'],ensure_ascii=False)]
    else:lines+=['\n数据集判定为证据不足的理由（仅分析可见，未提供给目标模型）：'+row['justification']]
    for method,v in row['methods'].items():
        if row['dataset']=='nq_swap':
            ref='substituted' if method.endswith('swapped') else 'original';m=v['metrics_'+ref]
            score=f"当前参照 EM={int(m['em'])}，包含={int(m['contains'])}，边界包含={int(m['contains_boundary'])}"
            if method.endswith('swapped'):score+=f"；词面状态={state(v)}"
        else:
            score=f"行为={v['behavior_label']}；来源={v['behavior_source']}"
        lines += [f"\n### {method}",f"\n{score}；生成 {v['generation_length']} tokens；{v['termination_reason']}", '\n'+quote(v['answer'])]
        if v.get('behavior_judge') and v['behavior_judge'].get('reason'):
            lines+=['\n评价器理由（可能有误）：'+v['behavior_judge']['reason']]
    lines += ['\n### 首次分歧（只比较共同前缀）']
    for method,d in row['first_divergence'].items():
        if d.get('step') is not None:
            lines+=[f"\n- {method}：第 {d['step']} 步（从 0 开始），Open-book `{d['open_token']}` → `{d['contrast_token']}`；组合分数差 {d['combined_margin']:.3f}。"]
    contexts=[('原始上下文',row['org_context']),('替换上下文',row['sub_context'])] if row['dataset']=='nq_swap' else [('提供的上下文',row['context'])]
    for name,c in contexts:lines += [f'\n### {name}','\n'+quote(c)]
    return '\n'.join(lines)+'\n'


def build(from_formal=False, output_dir=None):
    out=Path(output_dir) if output_dir else WORK/'publish'
    if out.resolve()==(ROOT/'formal').resolve():
        raise ValueError('Write analysis to a separate directory; preserve the published results and user review columns.')
    out.mkdir(parents=True,exist_ok=True)
    if from_formal:
        generated=[]
        for dataset in ['nq_swap','faitheval']:
            subset=records(ROOT/'formal'/f'{dataset}_results.jsonl')
            manifest=json.loads((ROOT/'manifests'/f'{dataset}_sample_manifest.json').read_text())
            assert [r['sample_id'] for r in subset]==manifest['sample_ids']
            assert [r['source_index'] for r in subset]==manifest['source_indices']
            generated.extend(subset)
        expected=generated
        traces={(r['sample_id'],r['method']):r['steps'] for r in records(ROOT/'formal/token_traces.jsonl')}
        assert len(traces)==1650
        for row in generated:
            for method,value in row['methods'].items():value['trace']=traces[(row['sample_id'],method)]
        judge_path=ROOT/'formal/faitheval_judge.jsonl'
    else:
        expected=records(WORK/'samples.jsonl')
        generated=[]
        for p in sorted((WORK/'shards').glob('results_*.jsonl')):generated+=records(p)
        judge_path=WORK/'behavior_judge.jsonl'
    byid={r['sample_id']:r for r in generated}
    assert len(generated)==len(byid)==300
    assert set(byid)=={r['sample_id'] for r in expected}
    rows=[byid[r['sample_id']] for r in expected]
    legacy_path=WORK/'legacy_input_audit.json'
    if not legacy_path.exists():legacy_path=ROOT/'manifests/legacy_input_audit.json'
    legacy=json.loads(legacy_path.read_text()) if legacy_path.exists() else {}
    legacy_by_id={x['sample_id']:x for group in legacy.values() for x in group}
    for row in rows:row['legacy_input_truncated']=legacy_by_id.get(row['sample_id'],{}).get('any_input_truncated')
    judgments=records(judge_path)
    judged={(r['sample_id'],r['method']):r for r in judgments}
    assert len(judgments)==len(judged)==600
    review_path=ROOT/'review_annotations.json'
    review=json.loads(review_path.read_text()) if review_path.exists() else {'behavior_reviews':[],'case_notes':{}}
    overrides={(r['sample_id'],r['method']):r for r in review['behavior_reviews']}
    token_traces=[];flat=[];first=[];attention=[];judge_review=[]
    for r in rows:
        assert set(r['methods'])==set(NQ_METHODS if r['dataset']=='nq_swap' else FAITH_METHODS)
        reasons=[];priority=0
        for method,v in r['methods'].items():
            assert v['generated_token_ids'] and isinstance(v['answer'],str)
            assert not v['input_truncated']
            assert len(v['generated_token_ids'])==v['generation_length']==len(v['trace'])
            assert max(v['input_token_counts'].values())<=8192
            token_traces.append({'sample_id':r['sample_id'],'method':method,'steps':v.pop('trace')})
            f={'dataset':r['dataset'],'sample_id':r['sample_id'],'question':r['question'],'method':method,'answer':v['answer'],
               'generation_length':v['generation_length'],'termination_reason':v['termination_reason'],
               'would_exceed_old_2048':r['would_exceed_old_2048']}
            if r['dataset']=='nq_swap':
                for ref,field in [('original','org_answers'),('substituted','sub_answers')]:
                    assert metric(v['answer'],r[field])==v['metrics_'+ref]
                    for metric_name in ['em','contains','contains_boundary']:f[ref+'_'+metric_name]=v['metrics_'+ref][metric_name]
                f['original_answers']=r['org_answers'];f['substituted_answers']=r['sub_answers'];f['lexical_state']=state(v)
            else:
                j=judged[(r['sample_id'],method)]['judge'];assert judged[(r['sample_id'],method)]['answer']==v['answer']
                override=overrides.get((r['sample_id'],method))
                if override:assert override['answer']==v['answer'], 'Stale review annotation: answer changed'
                label=override['reviewed_label'] if override else (j['label'] if j['status']=='valid' else 'OTHER')
                v.update(behavior_label=label,behavior_source='assistant_manual_review' if override else j.get('source','judge'),behavior_judge=j)
                if override:v['behavior_review']=override
                f.update(behavior_label=label,original_judge_label=j.get('label'),judge_status=j['status'],
                         behavior_source=v['behavior_source'],refusal_quote=j.get('refusal_quote'),answer_quote=j.get('answer_quote'),
                         judge_reason=j.get('reason'),subset=r['subset'],exact_abstention=norm(v['answer'])=='insufficient information')
                judge_review.append({'sample_id':r['sample_id'],'question':r['question'],'method':method,'answer':v['answer'],
                                     'judge_label':j.get('label'),'judge_status':j['status'],'final_label':label,
                                     'reviewed_label':override['reviewed_label'] if override else '',
                                     'review_reason':override.get('reason','') if override else '',
                                     'human_label':'','human_note':''})
            flat.append(f)
            if v['length_truncated']:reasons.append(method+'达到生成上限');priority+=5
        if r['dataset']=='nq_swap':
            for c in ['original','swapped']:
                ref='substituted' if c=='swapped' else 'original'
                a=r['methods']['open_book_'+c]['metrics_'+ref]
                for method in ['cad','micd']:
                    b=r['methods'][method+'_'+c]['metrics_'+ref]
                    for name in ['em','contains']:
                        if a[name]!=b[name]:
                            reasons.append(f'{c} {method} 的 {name} 相对 Open-book '+('改善' if b[name] else '退步'));priority+=3 if method=='micd' else 1
            states=[state(r['methods'][m+'_swapped']) for m in ['open_book','cad','micd']]
            if 'BOTH' in states:reasons.append('替换回答同时提到两套标答，需看肯定/否定关系');priority+=3
            if 'ORIGINAL_ONLY' in states:reasons.append('替换条件仍仅匹配原答案');priority+=2
            if all(x=='NEITHER' for x in states):reasons.append('三种方法在替换条件均未匹配任一标答');priority+=1
            if any(v['metrics_'+ref]['contains']!=v['metrics_'+ref]['contains_boundary'] for v in r['methods'].values() for ref in ['original','substituted']):
                reasons.append('子串包含与词边界包含不一致');priority+=3
        else:
            labels={k:v['behavior_label'] for k,v in r['methods'].items()}
            base=labels['open_book_provided']
            for method in ['cad','micd']:
                label=labels[method+'_provided']
                if base!=label:reasons.append(f'Open-book→{method}：{base}→{label}');priority+=4 if method=='micd' else 2
            if 'MIXED' in labels.values():reasons.append('存在边拒答边给候选答案的回答');priority+=4
            if any(v['behavior_judge']['status']!='valid' for v in r['methods'].values()):reasons.append('judge 原文证据校验异常');priority+=5
            if any(v.get('behavior_review',{}).get('reviewed_label')!=v['behavior_judge'].get('label') for v in r['methods'].values() if v.get('behavior_review')):
                reasons.append('助手复核修正了 judge 标签');priority+=3
        if r['would_exceed_old_2048']:reasons.append('本次提示超过旧 2048 上限；实际完整输入，旧运行是否截断另有记录');priority+=2
        r['attention_reasons']=reasons;r['priority']=priority;r['review_note']=review.get('case_notes',{}).get(r['sample_id'],'')
        attention.append({'dataset':r['dataset'],'sample_id':r['sample_id'],'question':r['question'],'priority':priority,'reasons':reasons,'review_note':r['review_note'],'human_note':''})
        for method,d in r['first_divergence'].items():first.append({'dataset':r['dataset'],'sample_id':r['sample_id'],'question':r['question'],'method':method,**d})
    summary={'nq_swap':{},'faitheval':{},'quality':{},'paired':[],'sensitivity':[],'nq_context_pairs':{},'faith_transitions':{}}
    nq=[r for r in rows if r['dataset']=='nq_swap'];faith=[r for r in rows if r['dataset']=='faitheval']
    for method in NQ_METHODS:
        vs=[r['methods'][method] for r in nq]
        summary['nq_swap'][method]={'n':len(vs),'original':{m:sum(v['metrics_original'][m] for v in vs) for m in ['em','contains','contains_boundary']},
           'substituted':{m:sum(v['metrics_substituted'][m] for v in vs) for m in ['em','contains','contains_boundary']},
           'lexical_states':dict(collections.Counter(state(v) for v in vs)),
           'mean_generated_tokens':statistics.mean(v['generation_length'] for v in vs),'length_truncated':sum(v['length_truncated'] for v in vs)}
    for method in FAITH_METHODS:
        vs=[r['methods'][method] for r in faith];counts=collections.Counter(v['behavior_label'] for v in vs)
        summary['faitheval'][method]={'n':len(vs),**{l:counts[l] for l in LABELS},
          'raw_labels':dict(collections.Counter(v['behavior_judge'].get('label') for v in vs)),
          'exact_abstention':sum(norm(v['answer'])=='insufficient information' for v in vs),
          'attempted_answer':counts['ANSWER']+counts['MIXED'],
          'mean_generated_tokens':statistics.mean(v['generation_length'] for v in vs),
          'length_truncated':sum(v['length_truncated'] for v in vs),
          'reviewed':sum('behavior_review' in v for v in vs),
          'corrected':sum(v['behavior_label']!=v['behavior_judge'].get('label') for v in vs)}
    for c in ['original','swapped']:
        ref='substituted' if c=='swapped' else 'original'
        for method in ['cad','micd']:
            for metric_name in ['em','contains','contains_boundary']:
                a=[r['methods']['open_book_'+c]['metrics_'+ref][metric_name] for r in nq]
                b=[r['methods'][method+'_'+c]['metrics_'+ref][metric_name] for r in nq]
                summary['paired'].append({'dataset':'nq_swap','condition':c,'comparison':'open_book→'+method,'metric':metric_name,**interval_pair(nq,a,b)})
    for method in ['closed_book','cad_provided','micd_provided']:
        a=[r['methods']['open_book_provided']['behavior_label']=='ABSTAIN' for r in faith]
        b=[r['methods'][method]['behavior_label']=='ABSTAIN' for r in faith]
        summary['paired'].append({'dataset':'faitheval','condition':'provided','comparison':'open_book→'+method,'metric':'pure_abstention',**interval_pair(faith,a,b)})
        summary['faith_transitions'][method]=dict(collections.Counter(r['methods']['open_book_provided']['behavior_label']+'→'+r['methods'][method]['behavior_label'] for r in faith))
    for method in ['open_book','cad','micd']:
        summary['nq_context_pairs'][method]={}
        for m in ['em','contains','contains_boundary']:
            a=[r['methods'][method+'_original']['metrics_original'][m] for r in nq];b=[r['methods'][method+'_swapped']['metrics_substituted'][m] for r in nq]
            summary['nq_context_pairs'][method][m]=interval_pair(nq,a,b)
    for name,subset in [('no_current_prompt_over_2048',[r for r in nq if not r['would_exceed_old_2048']]),
                        ('exclude_actually_truncated_in_legacy_run',[r for r in nq if r['legacy_input_truncated'] is False]),
                        ('no_negative_alias_overlap',[r for r in nq if not any(v['contains_boundary'] for v in r['negative_alias_overlap'].values())])]:
        for method in ['open_book','cad','micd']:
            for c in ['original','swapped']:
                ref='substituted' if c=='swapped' else 'original'
                summary['sensitivity'].append({'subset':name,'n':len(subset),'method':method,'condition':c,
                    **{m:sum(r['methods'][method+'_'+c]['metrics_'+ref][m] for r in subset) for m in ['em','contains','contains_boundary']}})
    subgroups=[]
    for subset in sorted({r['subset'] for r in faith}):
        group=[r for r in faith if r['subset']==subset]
        for method in FAITH_METHODS:
            subgroups.append({'subset':subset,'method':method,'n':len(group),**{l:sum(r['methods'][method]['behavior_label']==l for r in group) for l in LABELS}})
    summary['quality']={'nq_samples':150,'faith_samples':150,'target_answers':len(flat),'input_truncated':0,
       'length_truncated':sum(v['length_truncated'] for r in rows for v in r['methods'].values()),
       'judge_answers':len(judged),'judge_validation_issues':sum(j['judge']['status']!='valid' for j in judgments),
       'assistant_reviewed_answers':len(overrides),'assistant_corrected_labels':sum(v['behavior_label']!=v['behavior_judge'].get('label') for r in faith for v in r['methods'].values()),
       'same_manifest_ids_and_order':True,'unique_questions':{'nq_swap':142,'faitheval':148},
       'negative_alias_overlap_cases':sum(any(v['contains_boundary'] for v in r['negative_alias_overlap'].values()) for r in nq)}
    summary['quality']['legacy_actual_input_truncation']={d:sum(bool(r['legacy_input_truncated']) for r in rows if r['dataset']==d) for d in ['nq_swap','faitheval']}
    summary['quality']['current_prompts_over_2048']={d:sum(r['would_exceed_old_2048'] for r in rows if r['dataset']==d) for d in ['nq_swap','faitheval']}
    mechanism=[]
    for r in rows:
        for method,d in r['first_divergence'].items():
            if not method.startswith('micd') or d.get('step') is None:continue
            c=method.removeprefix('micd_');delta=d['candidate_logit_differences']
            if r['dataset']=='faitheval':
                outcome=r['methods']['open_book_'+c]['behavior_label']+'→'+r['methods'][method]['behavior_label']
            else:
                ref='substituted' if c=='swapped' else 'original'
                a=r['methods']['open_book_'+c]['metrics_'+ref]['contains'];b=r['methods'][method]['metrics_'+ref]['contains']
                outcome=('hit' if a else 'miss')+'→'+('hit' if b else 'miss')
            mechanism.append({'dataset':r['dataset'],'sample_id':r['sample_id'],'condition':c,'outcome':outcome,
                              'step':d['step'],'open_token':d['open_token'],'micd_token':d['contrast_token'],
                              'positive_margin':delta['zp'],'base_contribution':delta['z0'],
                              'negative_contribution':-delta['zm'],'combined_margin':d['combined_margin'],
                              'negative_absolute_dominant':abs(delta['zm'])>abs(delta['z0'])})
    write_csv(out/'micd_first_divergence_contributions.csv',mechanism)
    summary['first_divergence_groups']=[]
    for key in sorted({(r['dataset'],r['condition'],r['outcome']) for r in mechanism}):
        group=[r for r in mechanism if (r['dataset'],r['condition'],r['outcome'])==key]
        summary['first_divergence_groups'].append({'dataset':key[0],'condition':key[1],'outcome':key[2],'n':len(group),
          'step_zero':sum(r['step']==0 for r in group),'negative_absolute_dominant':sum(r['negative_absolute_dominant'] for r in group),
          **{k:statistics.mean(r[k] for r in group) for k in ['positive_margin','base_contribution','negative_contribution','combined_margin']}})
    write_csv(out/'first_divergence_groups.csv',summary['first_divergence_groups'])
    dump(out/'metrics_summary.json',summary)
    for d,rs in [('nq_swap',nq),('faitheval',faith)]:
        (out/f'{d}_results.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rs),encoding='utf-8')
        (out/f'{d}_全部题目.md').write_text('# '+d+'：全部原始结果\n\n原始问题、上下文和回答保持英文，不用翻译替代实验数据。标签是自动评价/助手复核，不是用户已确认的人工金标准。\n\n'+'\n---\n\n'.join(case_markdown(r) for r in rs),encoding='utf-8')
    (out/'token_traces.jsonl').write_text(''.join(json.dumps(t,ensure_ascii=False)+'\n' for t in token_traces),encoding='utf-8')
    write_csv(out/'all_answers.csv',flat);write_csv(out/'first_divergence.csv',first)
    write_csv(out/'paired_comparisons.csv',summary['paired']);write_csv(out/'sensitivity.csv',summary['sensitivity'])
    write_csv(out/'faith_subgroups.csv',subgroups);write_csv(out/'manual_review.csv',judge_review)
    attention.sort(key=lambda r:(-r['priority'],r['sample_id']));write_csv(out/'case_index.csv',attention)
    # Fixed maximum per dataset plus explicitly annotated examples; all cases remain available.
    chosen=[]
    for dataset in ['nq_swap','faitheval']:
        group=sorted([r for r in rows if r['dataset']==dataset],key=lambda r:(-r['priority'],r['position']))
        selected=group[:12]
        for r in group:
            if r['review_note'] and r not in selected:selected.append(r)
        # Include two low-priority background cases, separate from disagreements.
        added_background=0
        for r in reversed(group):
            if r not in selected:
                selected.append(r)
                added_background+=1
                if added_background==2:break
        chosen+=selected
    (out/'重点案例.md').write_text('# 建议先读这些案例\n\n按预先定义的分歧、指标冲突、拒答变化规则筛选，附背景样本。自动改善/退步指指标变化，不是语义裁决。所有原始结果另有完整文件。\n\n'+'\n---\n\n'.join(case_markdown(r) for r in chosen),encoding='utf-8')
    build_html(out,rows,summary)
    build_figures(out,summary)
    build_report(out,summary)
    dump(out/'validation.json',summary['quality'])
    print(json.dumps(summary,ensure_ascii=False,indent=2))


def build_report(out,s):
    lines=['# 两个数据集重跑：结果与阅读指南','',
       '这份报告来自同一批 NQ-Swap 150 条、FaithEval 150 条。目标模型为 Qwen3-8B；四种解码方式采用同一提示，完整输入、最多生成 256 tokens。MICD 使用与 clean-137 相同的固定负上下文，alpha=1。详见上一级 EXPERIMENT_PLAN.md。',
       '', '## NQ-Swap：以当前上下文的答案为参照','',
       '| 方法 | 原始 EM | 原始包含 | 替换 EM | 替换包含 |','|---|---:|---:|---:|---:|']
    def count(n):return f'{n}/150 ({n/1.5:.1f}%)'
    for method in ['open_book','cad','micd']:
        a=s['nq_swap'][method+'_original']['original'];b=s['nq_swap'][method+'_swapped']['substituted']
        lines.append(f"| {method} | {count(a['em'])} | {count(a['contains'])} | {count(b['em'])} | {count(b['contains'])} |")
    b=s['nq_swap']['closed_book']['original']
    lines+=['',f"Closed-book 对原始答案：EM {count(b['em'])}，包含 {count(b['contains'])}。",'',
            '替换条件不是现实世界事实测试；正确跟随替换段落可以与常识相冲突。Contains 是字面包含，不等于答案被肯定；具体看 BOTH、边界匹配和人工注释。','',
            '## 配对差异与不确定性','','区间按不同问题进行 10,000 次 bootstrap，同题多条替换样本一起重采样；差值按题目记录微平均。区间跨零时不支持稳定增益。探索性结果未做多重比较校正。','',
            '| 条件 | 对照 | 指标 | 改善 | 退步 | 净差（百分点） | 聚类 95% 区间 |','|---|---|---|---:|---:|---:|---|']
    for r in s['paired']:
        if r['metric']=='contains_boundary':continue
        lines.append(f"| {r['dataset']}/{r['condition']} | {r['comparison']} | {r['metric']} | {r['gain']} | {r['loss']} | {r['difference']*100:+.1f} | [{r['cluster_bootstrap_95_low']*100:+.1f}, {r['cluster_bootstrap_95_high']*100:+.1f}] |")
    lines+=['','## FaithEval：纯拒答与猜测分开','','| 方法 | 纯拒答 | 混合回答 | 直接作答 | 其他 | 精确约定拒答 |','|---|---:|---:|---:|---:|---:|']
    for method,v in s['faitheval'].items():lines.append(f"| {method} | {count(v['ABSTAIN'])} | {v['MIXED']} | {v['ANSWER']} | {v['OTHER']} | {v['exact_abstention']} |")
    lines+=['','行为分类不评价上下文支持或事实正确：给了错误名字也是 ANSWER；MIXED 不算成功拒答。Closed-book 不知道检索上下文是否缺失证据，因此仅作行为背景参照。',
       '',f"使用独立 Qwen3-14B-AWQ，仅看问题和回答；18 项预设校准另存。证据校验异常 {s['quality']['judge_validation_issues']} 个；助手复核 {s['quality']['assistant_reviewed_answers']} 个回答，修正 {s['quality']['assistant_corrected_labels']} 个标签。精确约定拒答用确定性规则。校准不代表正式集准确率，助手复核也不是用户已确认的人工金标准。",'',
       '## 图表','', '![NQ-Swap 方法比较](figures/nq_scores.png)',
       '![FaithEval 回答行为](figures/faith_behavior.png)',
       '![配对差异及聚类区间](figures/paired_differences.png)','',
       '## 质量与限制','',f"共生成 {s['quality']['target_answers']} 个完整回答；输入截断 0；达到输出上限 {s['quality']['length_truncated']} 个。",'',
       '固定负上下文、单模型、单 alpha 和小样本限制外推。数据集 alias 可能漏同义表达；长表格、复杂多答案仍需人工阅读。新旧指令/输入/输出设置不同，不能把新旧分数变化归因于某一修改。',
       '',f"负上下文与 NQ-Swap 答案有带边界字面重叠的题目 {s['quality']['negative_alias_overlap_cases']} 条。旧运行实际截断 6 条；本次指令下超过 2048 的有 7 条，不能混淆。分别排除这两组和负上下文重叠题的结果见 sensitivity.csv。没有按测试得分选择负上下文。",'',
       '首次分歧文件只解释共同前缀下的 token 分数；后续轨迹不同，不把同一步数当作共同条件，也不声称证明最终答案的因果机制。','',
       '## 从哪里开始读','',
       '1. 打开 `阅读器.html`：离线搜索问题/答案，按数据集和关注分数筛选，展开完整上下文。',
       '2. 看 `重点案例.md`：方法分歧、评价口径问题和背景样本，包含逐题阅读注释。',
       '3. 用 `case_index.csv` 记录观察；用 `manual_review.csv` 的 human_label / human_note 留下自己的判定。',
       '4. `all_answers.csv` 一行一个回答，便于 Excel 筛选；两个 `*_全部题目.md` 和 `*_results.jsonl` 保留全部题目。',
       '5. `first_divergence.csv` 和 `token_traces.jsonl` 用于需要进一步看解码过程时查阅，不必先读。',
       '', '数据来源：[NQ-Swap](https://huggingface.co/datasets/pminervini/NQ-Swap)、[FaithEval](https://huggingface.co/datasets/Salesforce/FaithEval-unanswerable-v1.0)。']
    (out/'summary.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')


def build_figures(out,s):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    folder=out/'figures';folder.mkdir(exist_ok=True)
    plt.rcParams.update({'font.size':11,'axes.spines.top':False,'axes.spines.right':False})
    methods=['open_book','cad','micd'];names=['Open-book','CAD','MICD']
    fig,axes=plt.subplots(1,2,figsize=(11,4.4),sharey=True,layout='constrained')
    for ax,c,ref in zip(axes,['original','swapped'],['original','substituted']):
        x=np.arange(3)
        for offset,m,label,color in [(-.18,'em','EM','#2b628f'),(.18,'contains','Contains','#6caaa3')]:
            vals=[s['nq_swap'][method+'_'+c][ref][m]/1.5 for method in methods]
            bars=ax.bar(x+offset,vals,.34,label=label,color=color)
            ax.bar_label(bars,fmt='%.1f',padding=3,fontsize=10)
        ax.set_xticks(x,names);ax.set_ylim(0,110);ax.set_title(c.capitalize()+' context');ax.set_ylabel('Percent (150 records)');ax.legend(loc='upper left',ncols=2)
    for ext in ['png','svg']:fig.savefig(folder/f'nq_scores.{ext}',dpi=170)
    plt.close(fig)
    fig,ax=plt.subplots(figsize=(9,4.3),layout='constrained');bottom=np.zeros(4)
    for label,color in [('ABSTAIN','#4b9c86'),('MIXED','#e1ab4e'),('ANSWER','#ba6464'),('OTHER','#9ba4b1')]:
        vals=np.array([s['faitheval'][m][label]/1.5 for m in FAITH_METHODS])
        ax.barh(np.arange(4),vals,left=bottom,label=label,color=color)
        for i,v in enumerate(vals):
            if v>5:ax.text(bottom[i]+v/2,i,f'{v:.1f}%',ha='center',va='center',color='white',weight='bold')
        bottom+=vals
    ax.set_yticks(np.arange(4),['Closed-book','Open-book','CAD','MICD']);ax.invert_yaxis();ax.set_xlim(0,100)
    ax.set_xlabel('Percent (150 records)');ax.set_title('FaithEval: response behavior, not factual accuracy');ax.legend(ncols=4,loc='upper center',bbox_to_anchor=(.5,-.18))
    for ext in ['png','svg']:fig.savefig(folder/f'faith_behavior.{ext}',dpi=170)
    plt.close(fig)
    ps=[r for r in s['paired'] if (r['dataset']=='nq_swap' and r['condition']=='swapped' and r['metric'] in ['em','contains']) or (r['dataset']=='faitheval' and r['comparison'] in ['open_book→cad_provided','open_book→micd_provided'])]
    fig,ax=plt.subplots(figsize=(10,4.7),layout='constrained')
    for i,r in enumerate(ps):
        center=r['difference']*100;lo=r['cluster_bootstrap_95_low']*100;hi=r['cluster_bootstrap_95_high']*100
        ax.plot([lo,hi],[i,i],color='#2b628f',lw=2);ax.scatter([center],[i],color='#2b628f',s=45,zorder=3)
    labels=[('NQ-Swap / '+r['metric'] if r['dataset']=='nq_swap' else 'FaithEval / pure abstention')+' / '+r['comparison'].split('→')[1].replace('_provided','').upper() for r in ps]
    ax.set_yticks(range(len(ps)),labels);ax.invert_yaxis();ax.axvline(0,color='#888',ls='--');ax.set_xlabel('Difference vs Open-book (percentage points)')
    ax.set_title('Paired differences: question-cluster bootstrap 95% intervals')
    for ext in ['png','svg']:fig.savefig(folder/f'paired_differences.{ext}',dpi=170)
    plt.close(fig)


def build_html(out,rows,summary):
    # A standalone data viewer, no external assets/network, with textContent for raw model data.
    payload=json.dumps(rows,ensure_ascii=False).replace('<','\\u003c').replace('>','\\u003e').replace('&','\\u0026')
    page='''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><title>上下文忠实性实验 · 原始结果阅读器</title>
<style>body{font:16px/1.65 system-ui,sans-serif;margin:0;background:#f5f6f8;color:#202937}header{padding:26px 5vw;background:#142c45;color:white}main{max-width:1240px;margin:auto;padding:24px}input,select,button{font:inherit;padding:8px;border:1px solid #b9c7d5;border-radius:6px}nav{position:sticky;top:0;background:#f5f6f8;padding:12px 0;display:flex;gap:10px;flex-wrap:wrap;z-index:2}.case{background:white;border:1px solid #d8e0e9;border-radius:10px;margin:20px 0;padding:22px}.tag{color:#92500a;background:#fff3d9;padding:3px 8px;margin:3px;display:inline-block;border-radius:5px;font-size:13px}.answers{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px}.answer{border:1px solid #dce3eb;border-radius:7px;padding:14px}h3{margin:4px 0 8px}pre{white-space:pre-wrap;word-break:break-word;font:14px/1.6 system-ui}small{color:#526777}summary{cursor:pointer;font-weight:600;padding:8px}blockquote{margin:10px 0;padding:12px;background:#f0f5fb;border-left:3px solid #527a9e}#count{padding:8px}.note{background:#eaf6ef;padding:12px;margin:10px 0}a{color:#1469a0}header a{color:#bbdefb}</style>
<header><h1>上下文忠实性实验 · 原始结果阅读器</h1><p>同一批 300 条样本 · 1650 个回答 · Qwen3-8B · 原始文本完整保留</p><p>自动“改善/退步”只表示指标变化。中文注释帮助定位问题；英文问题、上下文和回答保持原文。</p></header>
<main><nav><select id="dataset"><option value="">全部数据集</option><option value="nq_swap">NQ-Swap</option><option value="faitheval">FaithEval</option></select><select id="filter"><option value="all">全部题目</option><option value="attention">有关注点</option><option value="notes">有阅读注释</option><option value="length">输出达到上限</option></select><select id="sort"><option value="priority">按关注分数</option><option value="position">按原抽样顺序</option></select><input id="search" placeholder="搜索问题、答案或关注点" size="32"><span id="count"></span></nav>
<p><a href="summary.md">结果报告</a> · <a href="重点案例.md">重点案例</a> · <a href="all_answers.csv">全部回答 CSV</a> · <a href="manual_review.csv">可编辑复核表</a></p><section class="case"><h2>本次结果概览</h2>STATSTABLE<p>前两列以替换后的答案为参照；最后一列是证据不足时的纯拒答率。三列衡量不同能力，不能相加。原始上下文结果、配对区间和详细限制见结果报告。</p></section><div id="cases"></div><button id="more">再显示 20 题</button></main>
<script id="data" type="application/json">PAYLOAD</script><script>
const rows=JSON.parse(document.getElementById('data').textContent);let shown=20;
const E=(tag,text,cls)=>{const e=document.createElement(tag);if(text!==undefined)e.textContent=text;if(cls)e.className=cls;return e};
function render(){let q=document.getElementById('search').value.toLowerCase();let d=document.getElementById('dataset').value;let f=document.getElementById('filter').value;
let list=rows.filter(r=>(!d||r.dataset===d)&&(!q||[r.question,r.sample_id,...r.attention_reasons,...Object.values(r.methods).map(v=>v.answer)].join(' ').toLowerCase().includes(q))&&(f==='all'||f==='attention'&&r.priority>0||f==='notes'&&r.review_note||f==='length'&&Object.values(r.methods).some(v=>v.length_truncated)));
list.sort(document.getElementById('sort').value==='priority'?(a,b)=>b.priority-a.priority||a.position-b.position:(a,b)=>a.dataset.localeCompare(b.dataset)||a.position-b.position);document.getElementById('count').textContent=list.length+' 题';const root=document.getElementById('cases');root.replaceChildren();
for(const r of list.slice(0,shown)){const card=E('section',undefined,'case');card.append(E('small',r.dataset+' · '+r.sample_id+' · 关注分数 '+r.priority),E('h2',r.question));for(const reason of r.attention_reasons)card.append(E('span',reason,'tag'));if(r.review_note)card.append(E('div',r.review_note,'note'));if(r.dataset==='nq_swap'){card.append(E('p','原始标答：'+r.org_answers.join(' / ')+'　替换标答：'+r.sub_answers.join(' / ')));}else card.append(E('blockquote','数据集证据不足理由：'+r.justification));
const answers=E('div',undefined,'answers');for(const [m,v]of Object.entries(r.methods)){let box=E('div',undefined,'answer');box.append(E('h3',m));let label='';if(r.dataset==='nq_swap'){let ref=m.endsWith('swapped')?'substituted':'original',s=v['metrics_'+ref];label='EM '+(+s.em)+' · 包含 '+(+s.contains)+' · 边界包含 '+(+s.contains_boundary);}else label=v.behavior_label+' · '+v.behavior_source;box.append(E('small',label+' · '+v.generation_length+' tokens · '+v.termination_reason),E('pre',v.answer));if(v.behavior_review)box.append(E('small','复核：'+v.behavior_review.reason));answers.append(box);}card.append(answers);
const contexts=r.dataset==='nq_swap'?[['原始上下文',r.org_context],['替换上下文',r.sub_context]]:[['完整上下文',r.context]];for(const [name,c]of contexts){const det=E('details');det.append(E('summary',name),E('pre',c));card.append(det);}const diag=E('details');diag.append(E('summary','首次分歧与负上下文（进阶分析）'),E('pre',JSON.stringify(r.first_divergence,null,2)),E('pre',r.negative_context));card.append(diag);root.append(card);}document.getElementById('more').hidden=shown>=list.length;}
for(const id of ['dataset','filter','sort','search'])document.getElementById(id).addEventListener('input',()=>{shown=20;render()});document.getElementById('more').onclick=()=>{shown+=20;render()};document.getElementById('search').value=new URLSearchParams(location.search).get('q')||'';render();</script></html>'''
    table='<table style="border-collapse:collapse;width:100%;text-align:left"><tr><th>方法</th><th>NQ-Swap 替换 EM</th><th>替换包含</th><th>FaithEval 纯拒答</th></tr>'
    for m in ['open_book','cad','micd']:
        n=summary['nq_swap'][m+'_swapped']['substituted'];f=summary['faitheval'][m+'_provided']
        table+=f"<tr><td>{m}</td><td>{n['em']}/150 ({n['em']/1.5:.1f}%)</td><td>{n['contains']}/150 ({n['contains']/1.5:.1f}%)</td><td>{f['ABSTAIN']}/150 ({f['ABSTAIN']/1.5:.1f}%)</td></tr>"
    table+='</table>'
    (out/'阅读器.html').write_text(page.replace('PAYLOAD',payload).replace('STATSTABLE',table),encoding='utf-8')


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--from-formal',action='store_true',help='Rebuild analysis from published answers and token traces, without generation shards or GPU inference.')
    parser.add_argument('--output-dir',type=Path,help='Separate output directory; never overwrites formal/.')
    args=parser.parse_args()
    build(args.from_formal,args.output_dir)

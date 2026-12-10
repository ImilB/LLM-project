import sys
from run import run,model_id,rows,Path
from compare import report
def main():
    from gpu_check import gpu_check
    try:model=gpu_check()
    except OSError:sys.exit('LM Studio unavailable. Load Qwen3-8B and start the local server on port 1234.')
    print('Model:',model)
    s='data/submission/'
    for method,name in [('baseline','llm'),('agent','agent')]:
        run(method,s+'inputs.jsonl',s+name+'_raw.jsonl',model)
    report()
    root='data/robustness/'
    manifest=rows(root+'manifest.jsonl')
    if len(rows(s+'final_annotations.jsonl'))==12 and len(manifest)==16 and all(m['semantic_equivalence_checked'] and m['checked_by'] for m in manifest):
        run('agent',root+'inputs.jsonl',root+'predictions.jsonl',model)
        report()
    else:print('Robustness pending: agreed labels and checked manifest required. See README.md.')
if __name__=='__main__':main()


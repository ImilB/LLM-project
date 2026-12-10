"""Run paired variants without claiming that students have reviewed them."""
from run import run,rows
from gpu_check import gpu_check
from compare import report
if __name__=='__main__':
    for name in ('llm','agent'):
        if len(rows('data/submission/'+name+'_raw.jsonl'))!=12:
            raise ValueError('Complete primary run first')
    run('agent','data/robustness/inputs.jsonl','data/robustness/predictions.jsonl',gpu_check())
    report()

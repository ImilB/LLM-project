from urllib.request import urlopen
import json
def gpu_check():
    import lmstudio as lms
    with urlopen('http://127.0.0.1:1234/api/v1/models',timeout=8) as res:
        models=json.load(res)['models']
    active=[i for m in models if m['key']=='qwen3-8b' for i in m['loaded_instances'] if i['id']=='qwen3-8b']
    if len(active)!=1 or active[0]['config']['context_length']<16384:
        raise RuntimeError('Load qwen3-8b with --gpu max --parallel 1 -c 16384')
    cfg=lms.llm('qwen3-8b').get_load_config()
    if cfg.gpu.ratio!=1 or not active[0]['config'].get('offload_kv_cache_to_gpu'):
        raise RuntimeError('Full GPU offload and GPU KV cache required')
    print('Qwen3-8B GPU ratio:',cfg.gpu.ratio,'context:',cfg.context_length)
    return 'qwen3-8b'
if __name__=='__main__':gpu_check()

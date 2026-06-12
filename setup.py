#!/usr/bin/env python
import subprocess
import sys

# Download spacy model
subprocess.check_call([sys.executable, "-m", "spacy", "download", "en_core_web_sm"])

import subprocess
import os

env = os.environ.copy()
# mock cd-hit so that datasail.settings.CDHIT does not fail initialization
# (the settings file evaluates os.system("cd-hit -h > /dev/null") during import!)
# This is tricky without fully messing up pytest.

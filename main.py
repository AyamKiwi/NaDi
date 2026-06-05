from pathlib import Path
from pyfzf.pyfzf import FzfPrompt
import os
import subprocess

def fd() -> list[str]:
    exec: subprocess.CompletedProcess[bytes] = subprocess.run(
        ['fd', '-d', '1', '-t', 'd'], 
        capture_output=True
    )
    output: str = exec.stdout.decode()
    return ('.\n..\n' + output)\
        .replace('\\', '')\
        .replace('/', '')\
        .split()

fzf: FzfPrompt = FzfPrompt()
flags: str = ' '.join([
    '--preview=\"fd -d 1 -t d -C {r}\"',
    '--bind=\"enter:accept-non-empty\"',
    '--bind=\"backward-eof:pos(2)+accept\"',
    '+s',
    '+m'
])

result: list[str] = ['init']
while result:
    options: list[str] = fd()
    result = fzf.prompt(options, flags)
    if not result:
        quit()
    new_path: str = result[-1]
    if new_path == '.':
        print(Path(os.getcwd()))
        quit()
    os.chdir(Path(new_path))
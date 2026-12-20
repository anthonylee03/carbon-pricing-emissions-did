"""Offline by default. Run from any working directory."""
import argparse
from pathlib import Path
import subprocess
import sys

parser=argparse.ArgumentParser()
parser.add_argument('--download',action='store_true')
args=parser.parse_args()
root=Path(__file__).resolve().parent
for i in range(0 if args.download else 1,5):
    script,=sorted((root/'src').glob(f'{i:02}_*.py'))
    subprocess.run([sys.executable,script],cwd=root,check=True)
subprocess.run([sys.executable,root/"src/explore.py"],cwd=root,check=True)
subprocess.run([sys.executable,'-m','tests.test_analysis'],cwd=root,check=True)

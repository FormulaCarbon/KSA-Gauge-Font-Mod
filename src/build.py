import PyInstaller.__main__
import os, shutil

PyInstaller.__main__.run([
    f'{os.path.dirname(os.path.abspath(__file__))}/main.py',
    '--onefile',
])

#shutil.copytree('../fonts', '/dist')
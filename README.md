# KSA Gauge Font Changer

This is a tool to change the fonts of the **gauges** of the Kitten Space Agency game UI.

Credits to whoever made the fonts and made msdf-atlas-gen, both are very important to make this work

### How to use:
1. get newest release from releases menu (hopefully i made sure it works with the current version of KSA, if not, good luck)
2. extract zip, run the main.exe with admin priveleges
3. Make sure the KSA install location is correct
4. there are already some font files included. choose one or add your own with the "upload font" button. IMPORTANT: if you upload font, close the program WITH THE X IN THE TOP RIGHT and relaunch
5. Click the set character scales button, and change the character scaling if needed (try scales to see what works, sadly you will have to boot the game every time to check as the scales do not effect the preview in the tool). IMPORTANT: even if you are not changing any scales, click the button and click done
6. click ok to apply
7. launch KSA

### How to bring back old font:
Since I cant find a good ttf of the KSA font, the program just creates a backup of the changed files the first time you click 'ok'. just click 'revert to core font' to load the backup files

## Building
this uses pyinstaller to convert from .py to .exe, refer to src/build.py. After running build.py, copy paste charset.txt, the fonts folder, the temp folder, and msdf-atlas-gen.exe to the same folder as the generated main.exe

## TODO:
- [ ] Create preset scales for included fonts (rn just kinda random)
- [ ] Add folder browser to select install location
- [ ] reload font list on upload
- [ ] find a **good** ttf/otf of the ksa default font (milspec 33558 iirc)
- [ ] idiot proof the program
- [ ] proper build settings and stuff\

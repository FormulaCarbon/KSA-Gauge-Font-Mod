import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import pyglet
from fontTools import ttLib
import os, shutil, json, sys
from helpers import *

pyglet.options['win32_gdi_font'] = True

BASE_PATH = os.path.dirname(sys.executable) if getattr(sys, 'frozen', False) else os.path.dirname(os.path.abspath(__file__))

def selectFont(value):
    fontPreviewArea.config(font=(selectedFontSV.get(), 12))
    print(value)
    
def selectFontFile():
    path = filedialog.askopenfilename(
        title="Select font file",
        initialdir="/Documents",
        filetypes=(("TrueType Font Files", "*.ttf"), ("OpenType Font Files", "*.otf"))
    )
    print(path)
    shutil.copy(path, f"{BASE_PATH}/fonts/")
    
    
def scaleSelectionPopup():
    win = tk.Toplevel()
    win.wm_title("Character Scale Selection")
    
    fontJson=f'{fonts[selectedFontSV.get()].split('.')[0]}.json'
    
    if os.path.exists(f'./fonts/{fontJson}'):
        with open(f'./fonts/{fontJson}', 'r') as f:
            fontScales = json.load(f)
            f.close()
        normalCharXDV = tk.DoubleVar(win, value=fontScales['alphanumerics'][0])
        normalCharYDV = tk.DoubleVar(win, value=fontScales['alphanumerics'][1])
        dotXDV = tk.DoubleVar(win, value=fontScales['dot'][0])
        dotYDV = tk.DoubleVar(win, value=fontScales['dot'][1])
        dashXDV = tk.DoubleVar(win, value=fontScales['dash'][0])
        dashYDV = tk.DoubleVar(win, value=fontScales['dash'][1])
        slashXDV = tk.DoubleVar(win, value=fontScales['slash'][0])
        slashYDV = tk.DoubleVar(win, value=fontScales['slash'][1])
        paddingDV = tk.DoubleVar(win, value=fontScales['padding'])
        pxrangeIV = tk.IntVar(win, value=fontScales['pxrange'])
    else:
        normalCharXDV = tk.DoubleVar(win, value=1.0)
        normalCharYDV = tk.DoubleVar(win, value=1.0)
        dotXDV = tk.DoubleVar(win, value=1.0)
        dotYDV = tk.DoubleVar(win, value=1.0)
        dashXDV = tk.DoubleVar(win, value=1.0)
        dashYDV = tk.DoubleVar(win, value=1.0)
        slashXDV = tk.DoubleVar(win, value=1.0)
        slashYDV = tk.DoubleVar(win, value=1.0)
        paddingDV = tk.DoubleVar(win, value=0.050)
        pxrangeIV = tk.IntVar(win, value=15)
    
    normalCharLabel = ttk.Label(win, text="Alphanumerics")
    normalCharLabel.grid(row=0, column=0, sticky="e") 
    normalCharX = tk.Spinbox(win, format="%.1f", increment=0.1, textvariable=normalCharXDV, from_=0.0, to=3.0)
    normalCharX.grid(row=0, column=1)
    normalCharY = tk.Spinbox(win, format="%.1f", increment=0.1, textvariable=normalCharYDV, from_=0.0, to=3.0)
    normalCharY.grid(row=0,column=2)
    
    dotLabel = ttk.Label(win, text=".")
    dotLabel.grid(row=1, column=0, sticky="e")
    dotX = tk.Spinbox(win, format="%.1f", increment=0.1, textvariable=dotXDV, from_=0.0, to=3.0)
    dotX.grid(row=1, column=1)
    dotY = tk.Spinbox(win, format="%.1f", increment=0.1, textvariable=dotYDV, from_=0.0, to=3.0)
    dotY.grid(row=1,column=2)
    
    dashLabel = ttk.Label(win, text="-")
    dashLabel.grid(row=2, column=0, sticky="e")
    dashX = tk.Spinbox(win, format="%.1f", increment=0.1, textvariable=dashXDV, from_=0.0, to=3.0)
    dashX.grid(row=2, column=1)
    dashY = tk.Spinbox(win, format="%.1f", increment=0.1, textvariable=dashYDV, from_=0.0, to=3.0)
    dashY.grid(row=2,column=2)
    
    slashLabel = ttk.Label(win, text="/")
    slashLabel.grid(row=3, column=0, sticky="e")
    slashX = tk.Spinbox(win, format="%.1f", increment=0.1, textvariable=slashXDV, from_=0.0, to=3.0)
    slashX.grid(row=3, column=1)
    slashY = tk.Spinbox(win, format="%.1f", increment=0.1, textvariable=slashYDV, from_=0.0, to=3.0)
    slashY.grid(row=3,column=2)
    
    paddingLabel = ttk.Label(win, text="padding")
    paddingLabel.grid(row=4, column=0, sticky='e')
    paddingSpinbox = tk.Spinbox(win, format="%.3f", increment=0.005, textvariable=paddingDV, from_=0.000, to=1.000)
    paddingSpinbox.grid(row=4, column=1, columnspan=2, sticky="we")
    
    pxrangeLabel = ttk.Label(win, text="pxrange")
    pxrangeLabel.grid(row=5, column=0, sticky='e')
    pxrangeSpinbox = tk.Spinbox(win, increment=1, textvariable=pxrangeIV, from_=0.000, to=30.000)
    pxrangeSpinbox.grid(row=5, column=1, columnspan=2, sticky="we")
    
    def saveScales():
        with open(f'{BASE_PATH}/fonts/{fontJson}', 'w') as f:
            json.dump({
                'alphanumerics': [normalCharXDV.get(), normalCharYDV.get()],
                'dot': [dotXDV.get(), dotYDV.get()],
                'dash': [dashXDV.get(), dashYDV.get()],
                'slash': [slashXDV.get(), slashYDV.get()],
                'padding': paddingDV.get(),
                'pxrange': pxrangeIV.get()
            }, f)
            f.close()
        win.destroy()
    
    scaleButton = ttk.Button(win, text='Done', command=saveScales)
    scaleButton.grid(row=6, column=2, sticky='e')
    
def revertToCore():
    revertCoreFiles(installLocationSV.get())
    root.quit()
    
def commit():
    if not os.path.exists(installLocationSV.get()):
        messagebox.showerror("KSA Install not Found", "Please Recheck the Install Location")
        return -1
    fontJson = f'{BASE_PATH}/fonts/{fonts[selectedFontSV.get()].split('.')[0]}.json'
    with open(fontJson, 'r') as f:
        scales = json.load(f)
        f.close()
    runAtlasGen(fonts[selectedFontSV.get()], scales['padding'], scales['pxrange'])
    replaceFont(installLocationSV.get(), generateVec3(fontJson))
    root.quit()

root = tk.Tk()
root.title("KSA Gauge Font Changer")
#root.geometry("600x400")

fonts = {}
for font in os.listdir(f"{BASE_PATH}/fonts"):
    if os.path.splitext(font)[1] in ['.ttf', '.otf']:
        ttfont = ttLib.TTFont(f"{BASE_PATH}/fonts/{font}")
        pyglet.font.add_file(f"{BASE_PATH}/fonts/{font}")
        name = ttfont['name'].getDebugName(4) # type: ignore
        fonts[name] = font
    
selectedFont = next(iter(fonts))
selectedFontSV = tk.StringVar(root)
selectedFontSV.set(selectedFont)

installLocationSV = tk.StringVar(root)
installLocationSV.set("C:/Program Files/Kitten Space Agency")
           
locLabel = ttk.Label(root, text="KSA Install Location: ")
locLabel.grid(row=0, column=0, sticky="e")

locEntry = ttk.Entry(root, width=50, textvariable=installLocationSV)
locEntry.grid(row=0, column=1, columnspan=2, sticky="we")

fontLabel = ttk.Label(root, text="Font: ")
fontLabel.grid(row=1, column=0, sticky="e")

fontDropDown = ttk.OptionMenu(root, selectedFontSV, selectedFont, *list(fonts.keys()), command=selectFont)
fontDropDown.grid(row=1, column=1, sticky="we")

fontUploadButton = ttk.Button(root, text="Upload Font", command=selectFontFile)
fontUploadButton.grid(row=1, column=2, sticky="we")

fontPreviewArea = tk.Text(root, height=10, width=50, font = (selectedFont, 12))
fontPreviewArea.grid(row=2, column=0, columnspan=3, sticky = "nsew")
fontPreviewArea.insert("1.0", "the quick brown fox jumps over the lazy dog\nTHE QUICK BROWN FOX JUMPS OVER THE LAZY DOG\n1234567890-/.")

scaleSelectionButton = ttk.Button(text="Set Character Scales", command=scaleSelectionPopup)
scaleSelectionButton.grid(row=4, column=0, sticky="w")

okButton = ttk.Button(text="Ok", command=commit)
okButton.grid(row=4, column=1, sticky="e")

revertButton = ttk.Button(text="Revert to Core Font", command=revertToCore)
revertButton.grid(row=4, column=2, sticky='we')

root.mainloop()
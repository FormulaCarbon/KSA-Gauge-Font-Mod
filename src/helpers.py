import os, json, subprocess, shutil, sys
from string import Template

BASE_PATH = os.path.dirname(sys.executable) if getattr(sys, 'frozen', False) else os.path.dirname(os.path.abspath(__file__))

def runAtlasGen(fontPath, padding, pxrange):
    print(os.listdir(path=BASE_PATH))
    print(fontPath)
    subprocess.run([
        f'{BASE_PATH}/msdf-atlas-gen.exe',
        '-font', f'{BASE_PATH}/fonts/{fontPath}',
        '-charset', 'charset.txt',
        '-type', 'mtsdf',
        '-format', 'png',
        '-dimensions', '1024', '1024',
        '-imageout', f'{BASE_PATH}/temp/GaugeFontAtlas.png',
        '-json', f'{BASE_PATH}/temp/metrics.json',
        '-empadding', str(padding),
        '-pxrange', str(pxrange)
    ], cwd=BASE_PATH)
    
def generateVec3(fontJson):
    with open(f'{BASE_PATH}/temp/metrics.json', 'r') as f:
        metrics = json.load(f)
        f.close()
    with open(fontJson, 'r') as f:
        scales = json.load(f)
        f.close()
        
    width = metrics["atlas"]["width"]
    height = metrics["atlas"]["height"]
        
    charTemplate = Template("// '$char'\nGlyph(vec4($left, $v0, $right, $v1), $adv, vec2($sx, $sy))")
    spaceTemplate = Template("// ' '\nGlyph(vec4(0.), $adv, vec2($sx, $sy))")
    
    templates = []
    for glyph in metrics['glyphs']:
        char = chr(glyph['unicode'])
        if char == ' ':
            templates.append(
                spaceTemplate.substitute({
                    'adv': glyph['advance'],
                    'sx': scales['alphanumerics'][0],
                    'sy': scales['alphanumerics'][1],
                })
            )
        else:
            charScale = scales['dot' if char =='.' else 'dash' if char == '-' else 'slash' if char == '/' else 'alphanumerics']
            templates.append(
                charTemplate.substitute({
                    "char": char,
                    "left": float(glyph["atlasBounds"]["left"]) / width,
                    "v0": 1 - (float(glyph["atlasBounds"]["top"]) / height),
                    "right": float(glyph["atlasBounds"]["right"]) / width,
                    "v1": 1 - (float(glyph["atlasBounds"]["bottom"]) / height),
                    "adv": glyph["advance"],
                    "sx": charScale[0],
                    "sy": charScale[1],
                })
            )

    out = templates[4:] + templates[1:4] + [templates[0]]

    return out
    
def replaceFont(gamePath, glyphs):
    textureDir = os.path.join(gamePath, "Content", "Core", "Textures")
    shaderDir = os.path.join(gamePath, "Content", "Core", "Shaders", "Common")
    
    if not os.path.exists(f"{textureDir}/GaugeFontAtlas.png.bak"):
        shutil.copy(f"{textureDir}/GaugeFontAtlas.png", f"{textureDir}/GaugeFontAtlas.png.bak")
        
    if not os.path.exists(f"{shaderDir}/Gauges.glsl.bak"):
        shutil.copy(f"{shaderDir}/Gauges.glsl", f"{shaderDir}/Gauges.glsl.bak")
        
    shutil.copy(f"{BASE_PATH}/temp/GaugeFontAtlas.png", f"{textureDir}/GaugeFontAtlas.png")
    
    with open(f"{shaderDir}/Gauges.glsl", "r", encoding='utf-8') as f:
        lines = [line.rstrip() for line in f]
        f.close()
        
    glyphs = list(map(lambda x: x + ",", glyphs[:-1]))+[glyphs[-1]]
        
    startIndex = lines.index("const Glyph GLYPHS[40] = Glyph[](") + 1
    endIndex = lines[startIndex:].index(");") + startIndex
    lines = lines[:startIndex] + glyphs + lines[endIndex:]
    print(startIndex, endIndex)
    
    with open(f"{shaderDir}/Gauges.glsl", "w", encoding='utf-8') as f:
        f.write('\n'.join(lines))
    
        
        
    
    
def revertCoreFiles(gamePath):
    textureDir = os.path.join(gamePath, "Content", "Core", "Textures")
    shaderDir = os.path.join(gamePath, "Content", "Core", "Shaders", "Common")

    if os.path.exists(f"{textureDir}/GaugeFontAtlas.png.bak"):
        shutil.copy(f"{textureDir}/GaugeFontAtlas.png.bak", f"{textureDir}/GaugeFontAtlas.png")
        
    if os.path.exists(f"{shaderDir}/Gauges.glsl.bak"):
        shutil.copy(f"{shaderDir}/Gauges.glsl.bak", f"{shaderDir}/Gauges.glsl")
    
from PIL import Image

def merge_icons_v2():
    path_sh = 'c:/Users/kevin/Documents/LocalCoding/Projects/xpd-plus/shattered-pixel-dungeon-3.3.8/core/src/main/assets/interfaces/icons.png'
    path_ex = 'c:/Users/kevin/Documents/LocalCoding/Projects/xpd-plus/Experienced-Pixel-Dungeon-Redone-ExpPD-2.19/Experienced-Pixel-Dungeon-Redone-ExpPD-2.19/core/src/main/assets/interfaces/icons.png'
    
    # Reload original ExpPD icons from a clean state? 
    # Wait, my previous script modified path_ex! 
    # But wait, ExpPD's original was 256x128. My script made it 256x192.
    # I should just take the top 128 pixels (which is the original ExpPD) and append Shattered's 128 pixels below it!
    
    img_sh = Image.open(path_sh).convert('RGBA')
    img_ex_mod = Image.open(path_ex).convert('RGBA')
    
    # Original ExpPD is top 128 pixels
    img_ex_orig = img_ex_mod.crop((0, 0, 256, 128))
    
    # New image is 256x256
    out = Image.new('RGBA', (256, 256), (0,0,0,0))
    out.paste(img_ex_orig, (0, 0))
    out.paste(img_sh, (0, 128))
    
    out.save(path_ex)
    print("Icons merged V2. All Shattered icons are at offset +128.")

merge_icons_v2()

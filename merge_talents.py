from PIL import Image

def merge_talent_icons():
    path_sh = 'c:/Users/kevin/Documents/LocalCoding/Projects/xpd-plus/shattered-pixel-dungeon-3.3.8/core/src/main/assets/interfaces/talent_icons.png'
    path_ex = 'c:/Users/kevin/Documents/LocalCoding/Projects/xpd-plus/Experienced-Pixel-Dungeon-Redone-ExpPD-2.19/Experienced-Pixel-Dungeon-Redone-ExpPD-2.19/core/src/main/assets/interfaces/talent_icons.png'
    
    img_sh = Image.open(path_sh).convert('RGBA')
    img_ex_mod = Image.open(path_ex).convert('RGBA')
    
    # Original ExpPD is top 128 pixels
    img_ex_orig = img_ex_mod.crop((0, 0, 512, 128))
    
    # New image is 512x256
    out = Image.new('RGBA', (512, 256), (0,0,0,0))
    out.paste(img_ex_orig, (0, 0))
    out.paste(img_sh, (0, 128))
    
    out.save(path_ex)
    print("Talent Icons merged. All Shattered talents are at offset +256.")

merge_talent_icons()

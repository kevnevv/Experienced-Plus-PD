from PIL import Image

def merge_avatars():
    path_sh = 'c:/Users/kevin/Documents/LocalCoding/Projects/xpd-plus/shattered-pixel-dungeon-3.3.8/core/src/main/assets/sprites/avatars.png'
    path_ex = 'c:/Users/kevin/Documents/LocalCoding/Projects/xpd-plus/Experienced-Pixel-Dungeon-Redone-ExpPD-2.19/Experienced-Pixel-Dungeon-Redone-ExpPD-2.19/core/src/main/assets/sprites/avatars.png'
    
    img_sh = Image.open(path_sh).convert('RGBA')
    img_ex = Image.open(path_ex).convert('RGBA')
    
    # We want a 256x32 image
    out = Image.new('RGBA', (256, 32), (0,0,0,0))
    # Paste all of ExpPD's avatars
    out.paste(img_ex, (0, 0))
    # Paste the Cleric from Shattered (it's the 6th slot, so x=160, width 32)
    cleric_avatar = img_sh.crop((160, 0, 192, 32))
    # In ExpPD, the Rat King uses the 5th slot? Wait, let's just append it to the end.
    out.paste(cleric_avatar, (192, 0)) # We'll put Cleric at x=192 (index 6)
    out.save(path_ex)
    print("Avatars merged.")

def merge_items():
    path_sh = 'c:/Users/kevin/Documents/LocalCoding/Projects/xpd-plus/shattered-pixel-dungeon-3.3.8/core/src/main/assets/sprites/items.png'
    path_ex = 'c:/Users/kevin/Documents/LocalCoding/Projects/xpd-plus/Experienced-Pixel-Dungeon-Redone-ExpPD-2.19/Experienced-Pixel-Dungeon-Redone-ExpPD-2.19/core/src/main/assets/sprites/items.png'
    
    img_sh = Image.open(path_sh).convert('RGBA')
    img_ex = Image.open(path_ex).convert('RGBA')
    
    out = Image.new('RGBA', (256, 512 + 16), (0,0,0,0))
    out.paste(img_ex, (0, 0))
    
    # In Shattered, ClericArmor is at (13, 14) -> x=208, y=224
    armor_cleric = img_sh.crop((208, 224, 224, 240))
    # In Shattered, HolyTome is at (14, 16) -> x=224, y=256
    holy_tome = img_sh.crop((224, 256, 240, 272))
    
    # We will put them at the very bottom of ExpPD's items.png
    # y=512, x=0 for armor, x=16 for tome
    out.paste(armor_cleric, (0, 512))
    out.paste(holy_tome, (16, 512))
    out.save(path_ex)
    print("Items merged. (Armor at 0,32, Tome at 1,32 in 16x16 grid)")

def merge_icons():
    path_sh = 'c:/Users/kevin/Documents/LocalCoding/Projects/xpd-plus/shattered-pixel-dungeon-3.3.8/core/src/main/assets/interfaces/icons.png'
    path_ex = 'c:/Users/kevin/Documents/LocalCoding/Projects/xpd-plus/Experienced-Pixel-Dungeon-Redone-ExpPD-2.19/Experienced-Pixel-Dungeon-Redone-ExpPD-2.19/core/src/main/assets/interfaces/icons.png'
    
    img_sh = Image.open(path_sh).convert('RGBA')
    img_ex = Image.open(path_ex).convert('RGBA')
    
    out = Image.new('RGBA', (img_ex.width, img_ex.height + 64), (0,0,0,0))
    out.paste(img_ex, (0, 0))
    
    # The cleric spells are at index 40-66 in HeroIcon.java.
    # icons.png is 256x128. That's 16x8 cells. 
    # Index 40 is (40%16)*16 = 128, (40//16)*16 = 32.
    # They span from index 40 to 66 (y=32 to y=64).
    # Wait, let's just copy the entire bottom half of Shattered's icons.png?
    # Or just copy the spell block. 
    # We'll just put them at the bottom of ExpPD's icons.png (y=128)
    # The cleric spells in Shattered take up indices 40-66.
    spells = img_sh.crop((0, 32, 256, 80)) # y=32 to 80 covers index 32 to 79.
    out.paste(spells, (0, 128))
    out.save(path_ex)
    print("Icons merged. (Cleric spells offset by +128 in Y, which is +128/16 * 16 = +128 index)")

merge_avatars()
merge_items()
merge_icons()

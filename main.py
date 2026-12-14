"""Write the locked-character AI video formula to /output/entry.txt."""
import os

ENTRY = """PIP LOCK 10:round face,amber eyes,left-cheek mole,black bob+teal streak,3.5-head,mustard hoodie#E8A317,teal shorts,red sneakers,brass key;palette/proportions fixed.
1 SHEET front/3-4/profile/back,6 faces,walk/point/sit,white,seed4177;hero+face/body crops.LoRA 20imgs/1200steps/lr1e-4 pip10,else PuLID/IP-Adapter.75/.55.
2 SHOT '[pip10+anchors],[action],[place+props],[MS/CU/WS 35mm eye-level dolly],5600K window,flat2D anime' NEG'outfit/hair change,extra fingers,blur,text,3D'.Ref hero+last frame,seed/scene,denoise.35-.5,720p24,4-6s.
3 CONTINUITY bible hex/place outfit/props/bg;reuse bg;eyeline/direction fixed;cut on action,J/L.3s;last=next first.
4 VOICE clone30s,girl alto,+2st,145wpm,stability.65;audio first,<=12words,.4s pause;mouth-mask lip-sync,check p/b/m;voice-14/music-18/amb-28LUFS,SFX cuts.
5 QC reject missing mole/streak/hoodie/key;deflicker,denoise>upscale2x,RIFE48 pans;H2641080p CRF16 AAC320k.
FIX drift ref.85 denoise down;swap inpaint+LoRA;lips +-80ms;flicker lock seed/bg."""

def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()

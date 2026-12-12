import sys,json
exec(open('/home/claude/work/sapeurs/plan.py').read())
B='https://raw.githubusercontent.com/brotoldme/youtube-videos/main/so_much_info_bro/_tests/sapeurs_ref/'
PRE='Flat 2D cartoon animation exactly in the style of the reference images: thick dark navy outlines, flat colors, NOT 3D, NOT realistic. The first reference image is the background scene: keep it as the setting. The second reference image shows the characters on white: keep their exact designs and clothes, adults only. Silent clip, no speech, no text, no letters, no subtitles. The characters are always drawn in front of the background, nothing of the background is drawn over their legs or feet, and both feet stay fully visible. Smooth calm motion. '
def data(n):
    bg,ch,sec,act,h=P[n]
    return {'ref1':B+f'bg_{bg}.jpg','ref2':B+f'ch_{n:02d}.jpg','prompt':PRE+f'About {sec} seconds. '+act,'out':f'so_much_info_bro/_tests/omni_sapeurs_s{n:02d}.mp4'}
if __name__=='__main__': print(json.dumps(data(int(sys.argv[1]))))

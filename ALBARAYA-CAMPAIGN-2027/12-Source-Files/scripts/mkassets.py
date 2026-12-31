from PIL import Image;import numpy as np
A='/tmp/claude-0/s/912731435180/scratchpad/claude-0/a/00000000-0000-0000-0000-000000000000/scratchpad/artifact-files/5e554152-8b0b-4fca-ab82-3bbeb2250230/media/'
for n in('logo','mark'):
    im=Image.open(A+n+'.png').convert('RGBA');im=im.crop(im.getchannel('A').getbbox());print(n,im.size)
    a=np.asarray(im)[...,3]
    for k,c in(('orange',(242,100,25)),('white',(255,255,255)),('black',(28,27,26))):
        o=np.zeros(a.shape+(4,),np.uint8);o[...,:3]=c;o[...,3]=a;Image.fromarray(o).save(f'assets/{n}_{k}.png')

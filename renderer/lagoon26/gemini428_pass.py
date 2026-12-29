"""Two existing glints on the static puppy chart, after shore21_scene.

The white star over the near eye answers the gaze. The gold star at the
collar follows before the ink dries. No extra stars or changes to the pose,
chords, coat exposure, lyric timing, meteor flight or leaf handoff.
"""
from copy import copy
from functools import wraps

import ns_sky
from paper import S,lerp
from relay import pool


# Frame of onset, peak, release, end, ray radius, halo, gain, opacity carry.
EYE=(8500.84,8513.37,8516.69,8537.27,28.32,116.,.492,.0)
BADGE=(8518.64,8532.78,8533.4,8544.5,31.26,92.,.532,.526)


def install():
    previous=ns_sky.CAST
    if getattr(previous,'_gemini428',False):
        return
    if not getattr(previous,'_shore21',False):
        raise RuntimeError('gemini428_pass requires shore21_scene')

    # Own a private reading. The other shots retain their original painters.
    view=copy(previous)
    reading=copy(view.reading)
    plate=copy(reading.sky)
    chart=copy(plate.bear)
    eye=chart.pattern.curves[1]
    badge=chart.detail['bib'][1]
    draw=chart.part

    @wraps(draw)
    def sweep(v,u):
        n=v.t*60.
        if not EYE[0]<n<BADGE[3]:
            return draw(v,u)
        page=copy(v)

        def shape_light(x,y,rad,c,a=1.,r=0.,thin=.95):
            point=complex(x,y)
            if point==eye:
                cue,hue=EYE,0xffc8e0ff
            elif point==badge:
                cue,hue=BADGE,0xffffd679
            else:
                return v.star(x,y,rad,c,a,r,thin)
            start,peak,hold,release,radius,halo,light,stay=cue
            f=S(n,start,peak)*(1.-S(n,hold,release))
            if f>0.:
                # stitchsky.bright_star draws an outer ray and a .463 core.
                # Preserve the original ratio, centre, orientation and hue.
                outer=rad>12.
                rad=lerp(rad,radius if outer else radius*.463,f)
                a=lerp(a,.9 if outer else 1.,stay*f)
                if outer:
                    pool(v,x,y,halo,.974*halo,hue,.617*light*a*f)
                    pool(v,x,y,.427*halo,.434*halo,hue,.826*light*a*f)
            return v.star(x,y,rad,c,a,r,thin)

        page.star=shape_light
        return draw(page,u)

    object.__setattr__(chart,'part',sweep)
    object.__setattr__(plate,'bear',chart)
    object.__setattr__(reading,'sky',plate)
    object.__setattr__(view,'reading',reading)
    object.__setattr__(view,'_gemini428',True)
    ns_sky.CAST=view

"""At dusk, a round portrait becomes the moon, with one warm point
lighting the heroine's flower, the kitten, then the lip of the glass.
Predecessor nightquay; all variations return to that plate by 131.328.
The original timebase, text, action cues and sound are untouched."""
def parts():
 import harbor6_album as photo,harbor6_honey as gild
 return tuple((part.A,part.B,part) for part in (photo,gild))
def install():
 for a,b,m in parts():m.install()

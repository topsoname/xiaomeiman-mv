"""Night light over the bay. The cool cheek keeps its original colour."""
import dogrose35 as d
RAY=d.Film(False,1.183,.718,.876,.729,.309,.261,1.141,.945)
def install():
 d.lights=RAY
 d.install()

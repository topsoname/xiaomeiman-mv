"""Ink the crossing left arcs of the bob as two locked loops, then
let the end of the outer one rest behind the inward-turning cheek."""
from paper import *
import rivulet29 as r
import trails29 as d
import arcade29
import silvers29
from slantstep import knots,PEN
from dataclasses import dataclass
import sunblink as draw
import numpy as np
@dataclass(frozen=True)
class Style:
 route:int=0
 eyebrow:int=0
 tip:int=0
 gaze:int=0
 pr:float=1.
 extra:float=1.
 def middle(self):
  return ['C216 643 235 707 306 724 C236 729 193 672 260 518 C252 548 237 597 254 603 C246 596 236 547 264 479',
          'C219 649 235 707 306 724 C219 723 205 645 259 521 C242 542 232 591 253 602 C233 585 238 527 265 479',
          'C224 649 235 707 306 724 C219 723 210 645 258 520 C253 544 236 578 255 600 C248 583 237 538 264 479',
          'C230 640 233 697 306 724 C237 724 193 666 262 521 C260 538 237 577 259 595 C248 577 242 525 263 480'][self.route]
 def atEar(self):
  return ['Q247 432 286 354 Q258 436 251 518',
          'Q244 426 281 355 Q251 446 251 518',
          'Q247 408 283 360 Q254 435 251 518',
          'Q241 412 283 360 Q252 428 251 518'][self.eyebrow]
 def arc(self):
  return ['M247 504 C178 455 212 403 276 335 C340 267 396 212 421 174 C369 264 323 297 283 335 C224 401 200 451 247 504 Z',
          'M247 504 C182 457 212 410 279 335 C345 264 395 215 421 174 C354 270 317 291 285 335 C226 406 202 447 247 504 Z',
          'M247 504 C187 462 202 412 276 335 C340 267 389 223 421 174 C364 256 316 300 282 335 C228 403 199 453 247 504 Z'][self.tip]
 def brace(self):
  return ['M218 603 C165.5 560 224.8 495 274 409 C226 495 172 560 218 603 Z',
          'M221 603 C156 579 241 471 272 425 C236 480 166 574 221 603 Z',
          'M217 602 C162 569 228 490 282 413 C250 469 167 575 217 602 Z'][self.gaze]
 def chord(self):
  return ['M276.5 409 C227.2 495 173.1 560 217 603',
          'M278 407 C224 496 168 559 218 604',
          'M275 409 C221 509 173 549 218 603'][self.gaze]
def wire(a,b,u):
 if a.startswith('M130 511'):
  b=b.replace('C219 649 235 707 306 724 C214 723 211 645 249 518 C220 553 168 589 223 600 C169 597 178 541 243 479',style.middle())
  b=b.replace('Q199 441 276 350 Q211 444 251 518',style.atEar())
  b=b.replace('M251 518 C234 465 298 309 368 235','M251 518 C243 448 303 321 368 235')
 return knots(a,b,u)
def steer(layer):
 def corrected(v,u,n=PEN):
  original=layer(v,u,n)
  def paint(a,b,*args,**kk):
   if a.startswith('M129 418'):
    a='M129 418 C88.5 381 142.25 358.75 212.875 329.125 C283.5 299.5 371 262.5 398 196 C357 248 270.75 284.5 204.25 317.5 C137.75 350.5 91 380 129 418 Z'
    b=style.arc()
   if a.startswith('M179 494'):
    b='M227 634 C215 560 248 514 268 435 C241 513 215 603 227 634 Z'
   if a.startswith('M109 510'):
    b=style.brace()
   if a.startswith('M386 302'):
    b=b.replace('C234 603 196 666 249 716 C198 682 208 625 248 519','C238 607 214 677 246 712 C208 693 240 601 251 524')
   return original(a,b,*args,**kk)
  return paint
 return corrected
def thread(v,x,a,b,width,height=.0,sway=.0):
 if a.startswith('M187 513'):
  return d.tail(v,x,a,style.chord(),[(0.,0.),(.12,4.26),(.62,4.25),(1.,0.)],
   [(0.,0.),(.35,2.31),(.535,3.22),(.74,4.46),(.887,2.88),(1.,0.)],.06,2.,3.1)
 if a.startswith('M198 511'):
  return d.tail(v,x,a,'M274 469 C208 563 207 693 301 666',[(0.,0.),(.23,3.4),(.7,2.),(1.,0.)],
   [(0.,0.),(.36,1.77),(.57,2.3),(.81,1.48),(1.,0.)],.079,1.4,1.71)
 return d.locks(v,x,a,b,width,height,sway)
def paper(s):
 global style
 style=s
 r.knots=wire
 arcade29.install()
 draw.layer=r.hold(steer(r.init))
 draw.silk=thread
 silvers29.install()
def install():paper(Style(2,0,1,0))

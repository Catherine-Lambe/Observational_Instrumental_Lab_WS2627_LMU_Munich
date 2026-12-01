"""Below is the code I modified from the CD Spectrograph Lab Manual.
- Catherine Lambe, Group 6, Observational & Instrumentational Lab WS26/27."""

import cadquery as cq

radius = 20 # mm
height = 250 # mm # (increased spectrograph height)

outer_body = ( cq.Workplane("XY")
.circle(radius)
.extrude(height) ) 

inner_body = ( cq.Workplane("XY")
.circle(radius-3)
.extrude(height)
.translate((0,0,2)) )
model = outer_body.cut(inner_body)

# slit
slit = ( cq.Workplane("XY")
.box(20,1.5,5)
.translate((0,0,1.5))
.rotate((0,0,0),(0,0,1),200) ) 
model = model.cut(slit)

# top
top = ( cq.Workplane("XY")
.circle(radius*4)
.extrude(4)
.rotate((0,0,1.5),(0,1,1.5),59.2)
.translate((0,0,217)) ) # (modified angle & position of CD holder)
top = top.intersect(outer_body)
model = model.union(top)

# now need to add own code to add the viewing hole / "window"
window = ( cq.Workplane("XY")
            .rect(2*radius, radius*4/5)
            .extrude(10)
           .rotate((0,0,0),(0,1,0),90)
            .translate((-radius,0,213)) ) # (created viewing window => this version is rectangular instead of circular or ellipsoid)
model = model.cut(window)

cq.exporters.export(model,"test_spectrograph_CLambe_gr06.stl")
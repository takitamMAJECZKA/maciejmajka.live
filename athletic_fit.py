# Fitted jersey. Interpolate the torso, then shape the drape over the chest.
def fitted_shirt():
    sections = [
        (-.019,.175,.119),(-.012,.186,.126),(.007,.187,.128),
        (.024,.18,.124),(.052,.185,.127),(.088,.171,.124),
        (.113,.176,.129),(.15,.16,.12),(.201,.165,.124),
        (.265,.188,.141),(.321,.212,.147),(.379,.236,.153),
        (.442,.247,.134),(.485,.223,.111),(.512,.165,.095),
        (.528,.105,.083),(.531,.079,.072)
    ]
    widths=[(z,w) for z,w,d in sections]
    depths=[(z,d) for z,w,d in sections]
    def jersey_point(theta,z):
        width=curve(widths,z)
        depth=curve(depths,z)
        x=width*cos(theta)
        front=max(0,-sin(theta))
        pectoral=exp(-((abs(x)-.099)/.091)**2-((z-.377)/.068)**2)
        tension=exp(-((z-.096)/.112)**2)
        wrinkle=.005*tension*sin(109*z+3*sin(3*theta)+.5*sin(9*theta))
        y=(depth+wrinkle)*sin(theta)-.034*front*pectoral
        neckline=.013*front**3*exp(-((z-.533)/.035)**2)
        return V((x+wrinkle*cos(theta),y,z-neckline))
    grid([[jersey_point(a,-.019+.55*u) for a in angles(64)] for u in steps(68)],shirt,True)
    # Ribbed neckband and turned hem.
    for z,r in [(.53,.009),(.528,.003),(-.013,.002),(-.008,.001)]:
        tube([jersey_point(a,z) for a in angles(72)+[0]],r,shirt,6)
    for k in [-1,1]:
        tube([jersey_point(.06 if k>0 else pi-.06,.005+.317*u) for u in steps(26)],.0014,shirt,6)
    if shop:
        for k in [-1,1]:
            points=[(k*.009,-.094,.504),(k*.09,-.063,.531),(k*.137,-.094,.475),(k*.077,-.145,.435)]
            mesh(points,[(0,1,2,3)],'1b3828')
        for z,y in [(.456,-.13),(.43,-.14)]:
            cyl((0,y,z),(0,y-.006,z),.006,'d7d4be',12)
fitted_shirt()

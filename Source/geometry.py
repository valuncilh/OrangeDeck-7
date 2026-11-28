# Common geometry, millimetres. CQ backend used for validated exports;
# native FreeCAD backend used by the accompanying macro.
import math
from markings import engrave

def build(p, B):
    box, rr, cyl = B.box, B.rr, B.cyl
    def union(a,*bs):
        for b in bs: a=B.fuse(a,b)
        return a
    def cut(a,*bs):
        for b in bs: a=B.cut(a,b)
        return a
    ox,oy,cx,r,w=[p[k] for k in ('outer_x','outer_y','outer_cx','outer_radius','wall')]
    z0=p['front_z']; lip=p['front_lip']; ztray=p['lcd_stack']; zbase=ztray+p['tray_t'];
    sx,sy=p['sbc_x'],p['sbc_y']; bl,bw=p['sbc_base_l'],p['sbc_base_w']; bt=p['sbc_base_t'];
    zp=zbase+p['pcb_bottom_offset']; zfan=zbase+p['sbc_height']; zlid=zfan+p['fan_gap']; ztop=zlid+p['lid_t'];
    xmin=cx-ox/2; xmax=cx+ox/2; ymin=-oy/2; ymax=oy/2
    # Smooth rounded outer silhouette, screen recessed 1.4 mm, no load on active glass.
    front=cut(rr(ox,oy,zbase-z0,r,cx,0,z0),
              rr(ox-2*w,oy-2*w,zbase-z0+2,max(1,r-w),cx,0,z0+lip),
              rr(p['lcd_window_x'],p['lcd_window_y'],lip+2,1.6,0,0,z0-1))
    frontfix=[(x,y) for x in (-25,20) for y in (-60.5,60.5)]
    rearfix=[(x,y) for x in (-62,65) for y in (-58.8,58.8)]
    # Bosses join side walls with 0.6+ mm overlap. Screw holes are pilot bores.
    for x,y in frontfix:
        front=union(front,cyl(4.5,ztray-1.2,x,y,1.2))
        front=cut(front,cyl(1.25,8.2,x,y,ztray-8.0))
    # Recess for backlight switch: actual switch is internal, access from side.
    front=cut(front,box(25,15,9,xmin+7,p['lcd_switch_y'],8))
    # Decorative recessed lines on wide bezel's left side.
    for yy in (-28,-23,-18):
        front=cut(front,rr(8,1.2,0.65,0.55,xmin+9,yy,z0-0.1))
    # Recessed retro identity: no protruding letters. Mirror X for front view.
    front=engrave(B,front,'ORANGEDECK 7',25,-55,0.95,z0-0.1,0.65,True)
    front=engrave(B,front,'ARM64',-54,-55,0.68,z0-0.1,0.65,True)
    for i in range(3):
        front=cut(front,rr(14,1.5,0.65,0.7,-68,52+i*2.8,z0-0.1))
    # Thin structural tray, split away LCD connector pocket and central LCD circuitry.
    tray=rr(ox-2*w-0.6,oy-2*w-0.6,p['tray_t'],max(1,r-w-0.3),cx,0,ztray)
    # Separate apertures leave perimeter and structural crossbeams.
    for lx,ly,xx,yy in [(70,94,-51,0),(70,35,38,35),(20,25,-1,38)]:
        tray=cut(tray,rr(lx,ly,p['tray_t']+2,3,xx,yy,ztray-1))
    # Open passages from LCD connectors to the rear cable plane.
    for yy,ww in [(p['lcd_hdmi_y'],16),(p['lcd_touch_y'],12)]:
        tray=cut(tray,box(13,ww,p['tray_t']+2,xmin+10.5,yy,ztray-1))
    # Four LCD screws through tray into stock brass standoffs; clearance for M2.5/M3.
    for x in (-p['lcd_pitch_x']/2,p['lcd_pitch_x']/2):
        for y in (-p['lcd_pitch_y']/2,p['lcd_pitch_y']/2):
            tray=cut(tray,cyl((p['lcd_hole']+0.4)/2,p['tray_t']+2,x,y,ztray-1))
    for x,y in frontfix:
        tray=cut(tray,cyl(1.65,p['tray_t']+2,x,y,ztray-1))
    for x,y in rearfix:
        # M3 insert seats in raised lugs. Screw from rear, no external tabs.
        tray=union(tray,cyl(4.3,5.0,x,y,zbase-0.1))
        tray=cut(tray,cyl(2.0,4.8,x,y,zbase+0.2))
    # Cradle uses measured base plate, not PCB hole pattern. Retaining bars have removable M3 screws.
    clamps=[]
    for sign in (-1,1):
        yy=sy+sign*(bw/2+p['base_clear']+2.5)
        # lower rail integrated in tray; top of metal plate zbase+bt.
        rail=box(p['clamp_l'],5,bt+0.25,sx-2,yy,zbase-0.05)
        tray=union(tray,rail)
        bar=box(p['clamp_l'],8,2.6,sx-2,yy-sign*1.5,zbase+bt+0.2)
        # two screws per clamp, outside plate edge; pilot down through rail and tray.
        for xx in (sx-20,sx+16):
            bar=cut(bar,cyl(1.65,4,xx,yy,zbase+bt-0.1))
            tray=cut(tray,cyl(1.25,5,xx,yy,ztray-0.1))
        clamps.append(bar)
    # Positive end stops keep the measured metal base from sliding along the clamps.
    # Bridge the existing left aperture so the left stop is supported by the tray.
    tray=union(tray,box(17,12,p['tray_t'],sx-bl/2-0.5+6,sy,ztray))
    for sign in (-1,1):
        tray=union(tray,box(4,10,bt+0.2,sx+sign*(bl/2+p['base_clear']+2),sy,zbase-0.05))
    # Back shell. Recessed port bay cut only through outer wall; opening shared to allow fingers.
    rear=cut(rr(ox,oy,ztop-zbase,r,cx,0,zbase),
             rr(ox-2*w,oy-2*w,zlid-zbase+1,max(1,r-w),cx,0,zbase-1))
    # USB-A x2 + RJ45 bank from transformed STEP. Port bay includes clearance for plug shells.
    # Conceal upper socket of the middle USB stack (blue USB 3.0 on owner photo).
    rear=cut(rear,box(18,20,21,xmax-1,sy-17.5,zp-0.2),
             box(18,15.5,9.0,xmax-1,sy+1.1,zp-0.2),
             box(18,15.5,21,xmax-1,sy+18.7,zp-0.2))
    # Power USB-C (STEP solid 18), audio (STEP solid 14); full-height plug access from bottom.
    rear=cut(rear,box(17,26,12,sx-29.47,ymin+3,zp-2.2),
             box(15,24,12,sx+12.85,ymin+3,zp-1.5))
    # Right side cooling outlet, away from USB bay. Left and upper perimeter outlets.
    for yy in (15,23,31,39,47):
        rear=cut(rear,box(8,4.0,12,xmax,yy,zfan-12))
    for yy in (-37,-27,-17,-7,3,13,23,33,43):
        rear=cut(rear,box(8,4,12,xmin,yy,zfan-12))
    # Back fan intake: round-ended slot array 3.2 mm wide prevents fingers entering.
    fx=sx+p['fan_x']; fy=sy+p['fan_y']; half=p['fan_size']/2+5
    for j in range(-4,5):
        yy=fy+j*4.0
        length=2*math.sqrt(max(0,half*half-(yy-fy)**2))
        if length>4: rear=cut(rear,rr(length,3.0,p['lid_t']+2,1.45,fx,yy,zlid-1))
    # Extra exhaust slots over opposite side of board, and rear cable area.
    for yy in (-35,-28,-21,-14,-7,0,7):
        rear=cut(rear,rr(28,3,p['lid_t']+2,1.45,-28,yy,zlid-1))
    # Long screws from recessed rear heads into tray inserts; hollow support columns.
    for x,y in rearfix:
        rear=union(rear,cyl(4.25,ztop-zbase-5.0,x,y,zbase+5.0))
        rear=cut(rear,cyl(1.7,ztop-zbase+1,x,y,zbase),cyl(3.15,2.0,x,y,ztop-1.8))
    # Rear nameplate in free area, 0.55 mm deep.
    rear=engrave(B,rear,'ORANGEDECK R3',-7,46,0.95,ztop-0.55,0.75)
    rear=engrave(B,rear,'ARM64 TERMINAL',-7,35,0.65,ztop-0.55,0.75)
    rear=engrave(B,rear,'5V USB-C',-8,-48,0.68,ztop-0.55,0.75)
    # LCD reference envelope: not intended for printing.
    glass=box(p['lcd_x'],p['lcd_glass_y'],p['lcd_glass_thickness'],0,0,0)
    board=box(p['lcd_x'],p['lcd_y'],p['lcd_pcb_thickness'],0,0,p['lcd_glass_thickness'])
    for x in (-p['lcd_pitch_x']/2,p['lcd_pitch_x']/2):
        for y in (-p['lcd_pitch_y']/2,p['lcd_pitch_y']/2):
            board=union(board,box(10,abs(y)-p['lcd_y']/2+5, p['lcd_pcb_thickness'],x,(y+math.copysign(p['lcd_y']/2-2,y))/2,p['lcd_glass_thickness']),cyl(4.4,p['lcd_pcb_thickness'],x,y,p['lcd_glass_thickness']))
            board=cut(board,cyl(p['lcd_hole']/2,3,x,y,p['lcd_glass_thickness']-0.5))
    standoffs=[]
    for x in (-p['lcd_pitch_x']/2,p['lcd_pitch_x']/2):
        for y in (-p['lcd_pitch_y']/2,p['lcd_pitch_y']/2):
            standoffs.append(cut(cyl(3.0,ztray-p['lcd_glass_thickness']-p['lcd_pcb_thickness'],x,y,p['lcd_glass_thickness']+p['lcd_pcb_thickness']),cyl(p['lcd_hole']/2,ztray,x,y,0)))
    lz=p['lcd_glass_thickness']+p['lcd_pcb_thickness']
    lcdports=[box(11,15,6.5,-p['lcd_x']/2+5.5,p['lcd_hdmi_y'],lz),box(7,8,3.4,-p['lcd_x']/2+3.5,p['lcd_touch_y'],lz),box(7,8,3.4,-p['lcd_x']/2+3.5,p['lcd_power_y'],lz),box(8,9,5,-p['lcd_x']/2+4,p['lcd_switch_y'],lz)]
    # Measured cooling envelope; underside/fin details are a visual approximation.
    base=rr(bl,bw,bt,2,sx,sy,zbase)
    hs_z=zp+3.1; hs_top=zfan-p['fan_height'];
    heat=box(54,39,2.0,sx-5,sy+3,hs_z)
    for yy in range(-14,24,4):
        heat=union(heat,box(54,1.3,hs_top-hs_z-0.5,sx-5,sy+yy,hs_z+1.5))
    fan=cut(rr(p['fan_size'],p['fan_size'],p['fan_height'],2,fx,fy,hs_top),cyl(p['fan_size']/2-2,p['fan_height']+2,fx,fy,hs_top-1))
    rotor=cyl(5.5,3.5,fx,fy,hs_top+3)
    # Two internal cables. Planning volumes, not exact purchased plug geometry.
    lx=-p['lcd_x']/2; hx=sx-8.8; hy=sy-28; uy=sy+1.1; ux=sx+46.9
    plug_hdmi_lcd=box(14,15,7,lx-7,p['lcd_hdmi_y'],lz-0.1)
    plug_touch_lcd=box(14,10,6,lx-7,p['lcd_touch_y'],lz-0.1)
    plug_hdmi_sbc=box(16,12,7,hx,hy-6,zp+0.3)
    plug_usb=box(14,12,8,ux+7,uy,zp+9.0)
    def route(points,width,thick):
        seg=[]
        for a,b in zip(points,points[1:]):
            dx,dy,dz=[abs(b[i]-a[i]) for i in range(3)]
            x,y,z=[(a[i]+b[i])/2 for i in range(3)]
            if dx>0: seg.append(box(dx+thick,width,thick,x,y,z-thick/2))
            elif dy>0: seg.append(box(width,dy+thick,thick,x,y,z-thick/2))
            else: seg.append(box(thick,width,dz+thick,x,y,z-(dz+thick)/2))
        return B.compound(seg)
    cable_x=lx-9.5; hdmi_z=40.; usb_z=49.5; usb_x=ux+10.; bottom_y=hy-7.
    hdmi_points=[(cable_x,p['lcd_hdmi_y'],lz+3.4),(cable_x,p['lcd_hdmi_y'],hdmi_z),(-42.,p['lcd_hdmi_y'],hdmi_z),(-42.,bottom_y,hdmi_z),(hx,bottom_y,hdmi_z),(hx,bottom_y,zp+3.8)]
    usb_points=[(cable_x,p['lcd_touch_y'],lz+2.9),(cable_x,p['lcd_touch_y'],usb_z),(usb_x,p['lcd_touch_y'],usb_z),(usb_x,uy,usb_z),(usb_x,uy,zp+13.)]
    cable_hdmi=route(hdmi_points,11.,1.4)
    cable_usb=route(usb_points,4.,3.)
    access=B.compound([box(12,25,9,sx-29.47,ymin+6,zp-1),box(10,24,10,sx+12.85,ymin+6,zp-1)])
    def route_len(pts): return sum(sum(abs(b[i]-a[i]) for i in range(3)) for a,b in zip(pts,pts[1:]))
    # fan guard modeled in rear shell, not on fan itself.
    parts={'Front_Bezel':front,'Mounting_Tray':tray,'Rear_Shell':rear,'Clamp_L':clamps[0],'Clamp_R':clamps[1]}
    refs={'LCD_Glass':glass,'LCD_PCB':board,'LCD_Standoffs':B.compound(standoffs),'LCD_Connectors':B.compound(lcdports),'SBC_Base':base,'Heatsink_Approx':heat,'Fan_Approx':B.compound([fan,rotor]),'Connector_Keepouts':B.compound([plug_usb,plug_hdmi_sbc,plug_hdmi_lcd,plug_touch_lcd]),'Cable_HDMI':cable_hdmi,'Cable_TOUCH':cable_usb,'External_Plug_Access':access}
    return parts,refs,{'pcb_origin':[sx,sy,zp], 'outer':[ox,oy,ztop-z0], 'z_fan':zfan,'z_lid':zlid,'z_base':zbase,'route_mm':{'HDMI':route_len(hdmi_points),'TOUCH':route_len(usb_points)},'route_points':{'HDMI':hdmi_points,'TOUCH':usb_points}}

from pathlib import Path
import cadquery as cq, vtk, math
ROOT=Path(__file__).resolve().parent.parent
colors={'Front_Bezel':(.78,.72,.59),'Mounting_Tray':(.34,.35,.34),'Rear_Shell':(.19,.21,.22),'Clamp_L':(.28,.30,.31),'Clamp_R':(.28,.30,.31),'LCD_Glass':(.045,.07,.08),'LCD_PCB':(.09,.29,.48),'LCD_Standoffs':(.70,.48,.18),'LCD_Connectors':(.65,.67,.69),'SBC_Base':(.13,.14,.15),'Heatsink_Approx':(.14,.15,.16),'Fan_Approx':(.19,.2,.21),'OrangePi_V21':(.12,.38,.48),'Cable_HDMI':(.95,.68,.18),'Cable_TOUCH':(.16,.65,.95),'Connector_Keepouts':(.78,.78,.76)}
meshes={}
for name in colors:
    ss=cq.importers.importStep(str(ROOT/'CAD'/f'{name}.step')).vals()
    if name=='OrangePi_V21': ss=[v for s in ss for v in s.Solids()]
    for i,s in enumerate(ss):
        vv,tt=s.tessellate(.12)
        pts=vtk.vtkPoints(); cells=vtk.vtkCellArray()
        for v in vv:pts.InsertNextPoint(v.x,v.y,v.z)
        for t in tt:
            cells.InsertNextCell(3)
            for j in t:cells.InsertCellPoint(j)
        poly=vtk.vtkPolyData();poly.SetPoints(pts);poly.SetPolys(cells)
        norms=vtk.vtkPolyDataNormals();norms.SetInputData(poly);norms.SetFeatureAngle(35);norms.SplittingOn();norms.ConsistencyOn();norms.Update()
        meshes[(name,i)]=norms.GetOutput()
def render(fname,pos,up,hide=(),offsets=None,scale=108,focus=(-6,0,24)):
    ren=vtk.vtkRenderer();ren.SetBackground(.93,.92,.89);ren.SetBackground2(.75,.78,.80);ren.GradientBackgroundOn()
    for (n,i),poly in meshes.items():
        if n in hide:continue
        m=vtk.vtkPolyDataMapper();m.SetInputData(poly);a=vtk.vtkActor();a.SetMapper(m)
        c=colors[n]
        if n=='OrangePi_V21' and i in (8,9,10,17,18):c=(.65,.67,.69)
        a.GetProperty().SetColor(c);a.GetProperty().SetAmbient(.28);a.GetProperty().SetDiffuse(.72);a.GetProperty().SetSpecular(.22);a.GetProperty().SetSpecularPower(30)
        if offsets and n in offsets:a.SetPosition(*offsets[n])
        ren.AddActor(a)
    cam=ren.GetActiveCamera();cam.SetPosition(*pos);cam.SetFocalPoint(*focus);cam.SetViewUp(*up);cam.ParallelProjectionOn();cam.SetParallelScale(scale)
    for loc,intensity in [((100,240,-300),.85),((-200,-70,250),.55),((200,100,200),.65)]:
        l=vtk.vtkLight();l.SetPosition(*loc);l.SetFocalPoint(*focus);l.SetIntensity(intensity);ren.AddLight(l)
    ren.ResetCameraClippingRange()
    win=vtk.vtkRenderWindow();win.SetOffScreenRendering(1);win.SetSize(1400,1000);win.SetMultiSamples(8);win.AddRenderer(ren);win.Render()
    img=vtk.vtkWindowToImageFilter();img.SetInput(win);img.Update();wr=vtk.vtkPNGWriter();wr.SetFileName(str(ROOT/'Preview'/fname));wr.SetInputConnection(img.GetOutputPort());wr.Write();win.Finalize()
render('01_front.png',(-210,-150,-360),(0,1,0),scale=93,hide=('Connector_Keepouts',))
render('02_back.png',(225,-170,330),(0,1,0),scale=96,hide=('Connector_Keepouts',))
render('03_internal.png',(180,-125,360),(0,1,0),hide=('Rear_Shell',),scale=100)

render('04_wiring.png',(-8,0,360),(0,1,0),hide=('Rear_Shell',),scale=83,focus=(-8,0,24))

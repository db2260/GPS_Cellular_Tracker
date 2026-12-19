import pcbnew

pcb_path = ".copperpilot/tmp/staging/pcb-unit1/candidate/gps_tracker.kicad_pcb"
b = pcbnew.LoadBoard(pcb_path)
nets = {n.GetNetname(): n for n in b.GetNetsByName().values()}

for t in list(b.GetTracks()):
    if t.GetNetname() in ("/ANT_GNSS", "/ANT_MAIN_M", "/ANT_GNSS_M"):
        b.Remove(t)

def add_seg(netname, layer_id, x1, y1, x2, y2, w=0.38):
    t = pcbnew.PCB_TRACK(b)
    t.SetNet(nets[netname])
    t.SetLayer(layer_id)
    t.SetStart(pcbnew.VECTOR2I(pcbnew.FromMM(x1), pcbnew.FromMM(y1)))
    t.SetEnd(pcbnew.VECTOR2I(pcbnew.FromMM(x2), pcbnew.FromMM(y2)))
    t.SetWidth(pcbnew.FromMM(w))
    b.Add(t)

def add_via(netname, x, y, size=0.45, drill=0.20):
    v = pcbnew.PCB_VIA(b)
    v.SetNet(nets[netname])
    v.SetPosition(pcbnew.VECTOR2I(pcbnew.FromMM(x), pcbnew.FromMM(y)))
    v.SetWidth(pcbnew.FromMM(size))
    v.SetDrill(pcbnew.FromMM(drill))
    v.SetViaType(pcbnew.VIATYPE_THROUGH)
    b.Add(v)

# 1. /ANT_GNSS on F.Cu
add_seg("/ANT_GNSS", pcbnew.F_Cu, 64.025, 16.8, 64.025, 18.0)
add_seg("/ANT_GNSS", pcbnew.F_Cu, 64.025, 18.0, 65.875, 18.0)
add_seg("/ANT_GNSS", pcbnew.F_Cu, 63.975, 18.8, 64.025, 18.8)
add_seg("/ANT_GNSS", pcbnew.F_Cu, 64.025, 18.8, 64.025, 18.0)

# 2. /ANT_MAIN_M on In2.Cu (detouring around GND via at 65.300, 20.876)
add_seg("/ANT_MAIN_M", pcbnew.F_Cu, 71.75, 31.9, 73.65, 31.9)
add_via("/ANT_MAIN_M", 73.65, 31.9)
add_seg("/ANT_MAIN_M", pcbnew.In2_Cu, 73.65, 31.9, 73.65, 21.4)
add_seg("/ANT_MAIN_M", pcbnew.In2_Cu, 73.65, 21.4, 66.575, 21.4)
add_via("/ANT_MAIN_M", 66.575, 21.4)
add_seg("/ANT_MAIN_M", pcbnew.In2_Cu, 66.575, 21.4, 66.575, 22.0)
add_seg("/ANT_MAIN_M", pcbnew.In2_Cu, 66.575, 22.0, 62.425, 22.0)
add_seg("/ANT_MAIN_M", pcbnew.In2_Cu, 62.425, 22.0, 62.425, 20.8)
add_via("/ANT_MAIN_M", 62.425, 20.8)

# 3. /ANT_GNSS_M on B.Cu (x=68.3 clears all vias)
add_seg("/ANT_GNSS_M", pcbnew.F_Cu, 71.75, 37.6, 73.65, 37.6)
add_via("/ANT_GNSS_M", 73.65, 37.6)
add_seg("/ANT_GNSS_M", pcbnew.B_Cu, 73.65, 37.6, 73.65, 35.0)
add_seg("/ANT_GNSS_M", pcbnew.B_Cu, 73.65, 35.0, 68.3, 35.0)
add_seg("/ANT_GNSS_M", pcbnew.B_Cu, 68.3, 35.0, 68.3, 17.8)
add_seg("/ANT_GNSS_M", pcbnew.B_Cu, 68.3, 17.8, 62.375, 16.8)
add_via("/ANT_GNSS_M", 62.375, 16.8)
add_seg("/ANT_GNSS_M", pcbnew.F_Cu, 62.375, 16.8, 62.425, 15.1)

pcbnew.SaveBoard(pcb_path, b)
print("Saved all 3 RF routes")

import bpy, mathutils
def view():
    o=bpy.data.objects.get('SM_GiaoVong')
    for w in bpy.context.window_manager.windows:
        for a in w.screen.areas:
            if a.type=='VIEW_3D':
                r=a.spaces.active.region_3d; r.view_perspective='PERSP'; r.view_location=(0,0,.38); r.view_distance=1.7; r.view_rotation=mathutils.Euler((1.45,0,-.45)).to_quaternion(); a.spaces.active.shading.type='MATERIAL'; a.spaces.active.clip_start=.005
    if o: o.select_set(True); bpy.context.view_layer.objects.active=o
bpy.app.timers.register(view, first_interval=2)

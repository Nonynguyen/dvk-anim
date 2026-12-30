"""a10_export.py -- blend chua action AS_* -> anims/kiem/fbx/goc/*.fbx (armature, moi xuong, 30 fps, don vi cm). Khong luu blend.  -- <thu muc ra> [ten clip,...]"""
import bpy, sys, os
from mathutils import Matrix
_a = sys.argv[sys.argv.index('--') + 1:]; OUT = _a[0].rstrip('/') + '/'; ONLY = _a[1].split(',') if len(_a) > 1 else None; os.makedirs(OUT, exist_ok=True); sc = bpy.context.scene; arm = bpy.data.objects['Armature']; vl = bpy.context.view_layer
CL = [a for a in bpy.data.actions if a.name.startswith('AS_') and (not ONLY or a.name in ONLY)]; sc.render.fps = 30; sc.render.fps_base = 1; arm.hide_set(False); arm.hide_viewport = False
for c in bpy.data.collections: c.hide_viewport = False
arm.data.pose_position = 'POSE'; arm.data.transform(Matrix.Scale(100, 4))
for a in CL:
    for l in a.layers:
        for s in l.strips:
            for cb in s.channelbags:
                for f in cb.fcurves:
                    if f.data_path.endswith('location'):
                        for k in f.keyframe_points: k.co.y *= 100; k.handle_left.y *= 100; k.handle_right.y *= 100
sc.unit_settings.scale_length = .01
for o in vl.objects: o.select_set(False)
arm.select_set(True); vl.objects.active = arm; arm.animation_data_create()
for a in CL:
    arm.animation_data.action = a; sc.frame_start, sc.frame_end = int(a.frame_start), int(a.frame_end); sc.frame_set(0)
    bpy.ops.export_scene.fbx(filepath=OUT + a.name + '.fbx', object_types={'ARMATURE'}, use_selection=True, apply_unit_scale=True, apply_scale_options='FBX_SCALE_NONE', global_scale=1.0, axis_forward='-Z', axis_up='Y', add_leaf_bones=False, primary_bone_axis='Y', secondary_bone_axis='X', use_armature_deform_only=False, armature_nodetype='NULL',
        bake_anim=True, bake_anim_use_all_actions=False, bake_anim_use_nla_strips=False, bake_anim_use_all_bones=True, bake_anim_force_startend_keying=True, bake_anim_step=1, bake_anim_simplify_factor=0)
    print('XUAT', a.name, sc.frame_end)

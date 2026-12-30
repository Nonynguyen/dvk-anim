"""a10_qa_loi.py (Blender) -- ghi clip co loi co y ra FBX that, de tu kiem bo do di qua dung duong xuat/nhap nhu clip that. -- <viec.json> [{"npz","ra"}]  npz: ten, cha, nghi, M[f,b,4,4] cm"""
import bpy, sys, json
import numpy as np
from mathutils import Matrix, Vector
for j in json.load(open(sys.argv[sys.argv.index('--') + 1], encoding='utf8')):
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.unit_settings.scale_length = .01; sc.render.fps = 30; d = np.load(j['npz']); ten = [str(x) for x in d['ten']]; cha, N, M = d['cha'], d['nghi'], d['M']
    a = bpy.data.armatures.new('Armature'); o = bpy.data.objects.new('Armature', a); sc.collection.objects.link(o); bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.object.mode_set(mode='EDIT')
    for i, n in enumerate(ten):
        b = a.edit_bones.new(n); b.head = (0, 0, 0); b.tail = (0, 5, 0); b.matrix = Matrix(N[i].tolist())
        if cha[i] >= 0: b.parent = a.edit_bones[ten[cha[i]]]
    bpy.ops.object.mode_set(mode='POSE'); R = [np.array(a.bones[n].matrix_local) for n in ten]; sc.frame_start, sc.frame_end = 0, len(M) - 1
    for f in range(len(M)):
        for i, n in enumerate(ten):
            c = cha[i]; rl = R[i] if c < 0 else np.linalg.inv(R[c]) @ R[i]; pl = M[f, i] if c < 0 else np.linalg.inv(M[f, c]) @ M[f, i]; p = o.pose.bones[n]; p.rotation_mode = 'QUATERNION'; p.matrix_basis = Matrix((np.linalg.inv(rl) @ pl).tolist())
            for k in ('location', 'rotation_quaternion', 'scale'): p.keyframe_insert(k, frame=f)
    bpy.ops.object.mode_set(mode='OBJECT'); sc.frame_set(0)
    bpy.ops.export_scene.fbx(filepath=j['ra'], object_types={'ARMATURE'}, use_selection=True, apply_unit_scale=True, apply_scale_options='FBX_SCALE_NONE', global_scale=1.0, axis_forward='-Z', axis_up='Y', add_leaf_bones=False, primary_bone_axis='Y', secondary_bone_axis='X', use_armature_deform_only=False,
        bake_anim=True, bake_anim_use_all_actions=False, bake_anim_use_nla_strips=False, bake_anim_use_all_bones=True, bake_anim_force_startend_keying=True, bake_anim_step=1, bake_anim_simplify_factor=0)
    print('LOI', j['ra'])

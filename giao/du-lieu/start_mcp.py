import bpy, addon_utils
def go():
    for n in ("blender_mcp","addon"):
        try:
            if not hasattr(bpy.types,"BLENDERMCP_OT_start_server") and not hasattr(bpy.types,"BLENDERMCP_OT_StartServer"):
                addon_utils.enable(n, default_set=False)
            break
        except Exception as e: print("enable",n,e)
    try: print("START", bpy.ops.blendermcp.start_server())
    except Exception as e: print("ERR", e)
    return None
bpy.app.timers.register(go, first_interval=3)

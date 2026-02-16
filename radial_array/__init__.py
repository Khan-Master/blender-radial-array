bl_info = {
    "name": "Radial Array",
    "blender": (3, 0, 0),
    "category": "Object",
}

import bpy
import math

class OBJECT_OT_radial_array(bpy.types.Operator):
    bl_idname = "object.radial_array"
    bl_label = "Radial Array"

    count: bpy.props.IntProperty(name="Count", default=8, min=2)

    axis: bpy.props.EnumProperty(
        name="Axis",
        items=[
            ('X', "X", ""),
            ('Y', "Y", ""),
            ('Z', "Z", "")
        ],
        default='Z'
    )

    def execute(self, context):
        obj = context.active_object

        if not obj:
            return {'CANCELLED'}

        for i in range(1, self.count):
            new_obj = obj.copy()
            new_obj.data = obj.data.copy()
            context.collection.objects.link(new_obj)

            angle = (2 * math.pi / self.count) * i

            if self.axis == 'Z':
                new_obj.rotation_euler[2] = angle
            elif self.axis == 'X':
                new_obj.rotation_euler[0] = angle
            elif self.axis == 'Y':
                new_obj.rotation_euler[1] = angle

        return {'FINISHED'}

class OBJECT_PT_radial_panel(bpy.types.Panel):
    bl_label = "Radial Array"
    bl_idname = "OBJECT_PT_radial_panel"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Radial"

    def draw(self, context):
        layout = self.layout
        layout.operator("object.radial_array")

def register():
    bpy.utils.register_class(OBJECT_OT_radial_array)
    bpy.utils.register_class(OBJECT_PT_radial_panel)

def unregister():
    bpy.utils.unregister_class(OBJECT_OT_radial_array)
    bpy.utils.unregister_class(OBJECT_PT_radial_panel)

if __name__ == "__main__":
    register()

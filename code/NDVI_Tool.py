import arcpy
import os

def main():
    arcpy.env.overwriteOutput = True

    nir_2000 = arcpy.GetParameterAsText(0)
    red_2000 = arcpy.GetParameterAsText(1)
    nir_2025 = arcpy.GetParameterAsText(2)
    red_2025 = arcpy.GetParameterAsText(3)
    out_workspace = arcpy.GetParameterAsText(4)
    prefix = arcpy.GetParameterAsText(5)

    if not out_workspace.lower().endswith((".gdb", ".sde")):
        if not os.path.exists(out_workspace):
            os.makedirs(out_workspace)
            
    if out_workspace.lower().endswith((".gdb", ".sde")):
        ndvi_2000_name = os.path.join(out_workspace, f"{prefix}_NDVI_2000")
        ndvi_2025_name = os.path.join(out_workspace, f"{prefix}_NDVI_2025")
        ndvi_change_name = os.path.join(out_workspace, f"{prefix}_NDVI_Change")
    else:
        ndvi_2000_name = os.path.join(out_workspace, f"{prefix}_NDVI_2000.tif")
        ndvi_2025_name = os.path.join(out_workspace, f"{prefix}_NDVI_2025.tif")
        ndvi_change_name = os.path.join(out_workspace, f"{prefix}_NDVI_Change.tif")

    ndvi_2000 = (arcpy.Raster(nir_2000) - arcpy.Raster(red_2000)) / \
                 (arcpy.Raster(nir_2000) + arcpy.Raster(red_2000))
    ndvi_2000.save(ndvi_2000_name)

    ndvi_2025 = (arcpy.Raster(nir_2025) - arcpy.Raster(red_2025)) / \
                 (arcpy.Raster(nir_2025) + arcpy.Raster(red_2025))
    ndvi_2025.save(ndvi_2025_name)

    ndvi_change = arcpy.Raster(ndvi_2025_name) - arcpy.Raster(ndvi_2000_name)
    ndvi_change.save(ndvi_change_name)

    try:
        aprx = arcpy.mp.ArcGISProject("CURRENT")
        m = aprx.activeMap
        m.addDataFromPath(ndvi_2000_name)
        m.addDataFromPath(ndvi_2025_name)
        m.addDataFromPath(ndvi_change_name)
    except:
        pass

if __name__ == "__main__":
    main()
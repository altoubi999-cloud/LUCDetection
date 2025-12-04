import arcpy
import os

def main():
    arcpy.env.overwriteOutput = True

    swir_2000 = arcpy.GetParameterAsText(0)
    nir_2000 = arcpy.GetParameterAsText(1)
    swir_2025 = arcpy.GetParameterAsText(2)
    nir_2025 = arcpy.GetParameterAsText(3)
    out_workspace = arcpy.GetParameterAsText(4)
    prefix = arcpy.GetParameterAsText(5)

    if not out_workspace.lower().endswith((".gdb", ".sde")):
        if not os.path.exists(out_workspace):
            os.makedirs(out_workspace)
            
    if out_workspace.lower().endswith((".gdb", ".sde")):
        ndbi_2000_name = os.path.join(out_workspace, f"{prefix}_NDBI_2000")
        ndbi_2025_name = os.path.join(out_workspace, f"{prefix}_NDBI_2025")
        ndbi_change_name = os.path.join(out_workspace, f"{prefix}_NDBI_Change")
    else:
        ndbi_2000_name = os.path.join(out_workspace, f"{prefix}_NDBI_2000.tif")
        ndbi_2025_name = os.path.join(out_workspace, f"{prefix}_NDBI_2025.tif")
        ndbi_change_name = os.path.join(out_workspace, f"{prefix}_NDBI_Change.tif")

    ndbi_2000 = (arcpy.Raster(swir_2000) - arcpy.Raster(nir_2000)) / \
                 (arcpy.Raster(swir_2000) + arcpy.Raster(nir_2000))
    ndbi_2000.save(ndbi_2000_name)

    ndbi_2025 = (arcpy.Raster(swir_2025) - arcpy.Raster(nir_2025)) / \
                 (arcpy.Raster(swir_2025) + arcpy.Raster(nir_2025))
    ndbi_2025.save(ndbi_2025_name)

    ndbi_change = arcpy.Raster(ndbi_2025_name) - arcpy.Raster(ndbi_2000_name)
    ndbi_change.save(ndbi_change_name)

    try:
        aprx = arcpy.mp.ArcGISProject("CURRENT")
        m = aprx.activeMap
        m.addDataFromPath(ndbi_2000_name)
        m.addDataFromPath(ndbi_2025_name)
        m.addDataFromPath(ndbi_change_name)
    except:
        pass

if __name__ == "__main__":
    main()
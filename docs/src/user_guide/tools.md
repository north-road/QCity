# Using QCity

## User Interface

The QCity panel is separated into 4 vertical tabs:

1. Project areas - digitizing project areas and configuring settings for each project area.
2. Development sites - digitizing development sites and setting automatic or manual calculation of development statistics.
3. Building levels - digitizing building levels and setting floor level composition.
4. Statistics - viewing statistics for each project area and exporting statistics to csv files.

## Project Areas

QCity uses GeoPackages to store layer files. GeoPackage is an open, standards-based, platform independent and portable format for geospatial information. GeoPackages are a file format that act as a container for multiple spatial layers to be stored inside. For more information on GeoPackage, see the [GeoPackage Website](https://www.geopackage.org/).

When first opening QCity, there are two options available:

1. `New QCity Package`.
2. `Load QCity Package`.

![QCity_Project_Setup_Packages](https://github.com/user-attachments/assets/9f13a0ac-96ed-4ef9-90a6-a5960e6b8e4f)

Clicking on `New QCity Package` will open the native save dialog from the operating system. Browse to the location where you would like to save the QCity data, name the QCity GeoPackage and click `Save`.

Clicking on `Load QCity Package` will open the native open dialog from the operating system. Browse to the location of an existing QCity GeoPackage and click `Open`.

> The `Load QCity Package` functionality does not work for geopackages with no QCity layers. To import geopackages without QCity layers, you can drag the geopackage from the file manager onto the QGIS window. For further information on importing data in QGIS, see the QGIS [documentation](https://docs.qgis.org/3.44/en/docs/user_manual/managing_data_source/opening_data.html#loading-a-layer-from-a-file).

### Data Structure

When a new QCity GeoPackage is created, three layers are automatically created. These layers are:

1. Building Levels.
2. Development Sites.
3. Project Areas.

These layers have relationships preconfigured so that the development sites layer can aggregate data from the building levels layer and the project area layer can aggregate data from the development sites.

![QCity_Layer_Data_Structure](https://github.com/user-attachments/assets/12613a92-d3ae-4187-b14c-5e9889ba579b)

### Base Layers

The project tab in QCity includes an `Add base layers` dropdown menu situated below the `Load QCity Package` button. Once configured, this `Add base layers` dropdown allows you to quickly add spatial data to your QGIS project. In order to populate this menu a QGIS project is required to be configured in a folder for each menu entry.

![Base_Layers_Diagram](https://github.com/user-attachments/assets/430892ec-8beb-4b81-ad95-0f885f72cabb)

Each entry in the `Add base layers` dropdown corresponds to a separate QGIS project in the base layers folder. It is advised to store the QGIS projects and spatial data in a central location with adequate privileges to allow multiple users to access the base layers.

![Base_Layers_Folder](https://github.com/user-attachments/assets/d3fe4c08-f929-4005-a706-3aa35fab2995)

> Note: The creation of the QGIS projects and folder in a central location will need to be completed by a person with adequate permissions such as a GIS analyst.

Once the QGIS projects are created with the spatial data, you need to point QCity to the locaton of the folder. To do this left click on `Settings` and then left click on `Options` in the menu.

![Base_Layers_Settings_Menu](https://github.com/user-attachments/assets/bc0520be-1695-4c13-b138-d080b59ca1c3)

Left click on `Advanced` in the left hand panel. Disable the check box `Use new settings tree widget (some settings will be missing)` by left clicking on the checkbox. Then left click on `I will be careful, I promise!`.

![Base_Layers_Settings_Advanced](https://github.com/user-attachments/assets/9d241e97-ac10-4bf7-b7a1-d17bf4336740)

Scroll down to `plugins` and expand the list by left clicking on the triangle to the left of the `plugins` entry. Expand the `qcity` entry by left clicking on the triangle to the left of the `qcity` entry. Add the full path to the folder which contains the QGIS base layers projects.

![Base_Layers_Folder_Path](https://github.com/user-attachments/assets/2885566d-0621-4c9c-bf48-a18dcf277f25)

Left click on `Ok` and restart QGIS. Once QGIS is restarted the `Add base layers` dropdown will be populated.

![Base_Layers_Dropdown](https://github.com/user-attachments/assets/ddb7188d-819c-42b1-880e-d582bff4d7f8)

> Should the base layers folder not be accessible, QCity will continue to load, however no base layers will be visible in the drop down list until the the base layers folder is accessible and QGIS is restarted.

Left click on the base layer you want to add to your project and then left click on the `Load selected base layers` button to the right hand side of the `Add base layers` dropdown. This will then add the layers configured in the QGIS project in the base layers folder to your project.

![Base_Layers_Add_Layers_Button](https://github.com/user-attachments/assets/1734ddcf-1cdf-4a36-af8d-f9d38e341efe)

> For system admininstrators, the base layers configuration can be automated (e.g. for use in QGIS deployment scripts) via a Python command:
> `QgsSettings().setValue('plugins/qcity/base_project_folder', 'c:/path/to/project/folder')`

### Project Settings

Each project area has the following settings that can be configured:

1. Dwellings
2. Car Parking
3. Bike Parking

The dwelling sizes and parking ratios configured in the project settings will apply to all developments linked to that project area. These settings can be changed at any time by simply changing the values in each section. Changing these settings will recalculate the dwelling and parking statistics for that project area.

![Project_Settings](https://github.com/user-attachments/assets/b71b5510-d5cb-4cf5-b3cb-346cf89abb6f)

### Creating A Project Area

To create a new project area, left click on the green + button on the right hand side of the project areas panel.

![Project_Settings_Add_Project_Area](https://github.com/user-attachments/assets/5cf073e2-92b2-405d-8c2c-8d042c091a75)

Then left click on the map area to start creating a polygon. Keep left clicking to create more points in the polygon and then right click to finish digitizing the polygon.

Once digitizing the polygon has been completed, a window will appear requiring a project area name to be provided.

![Project_Settings_Add_Project_Name](https://github.com/user-attachments/assets/841e7051-0750-4c85-a3d9-abc3728f3aa6)

### Deleting a Project Area

A project area can be deleted by left clicking on the project area in the Project Setup panel and left clicking on the red minus button on the right hand side of the project areas panel.

![Project_Settings_Remove_Project_Area](https://github.com/user-attachments/assets/912ea314-482c-4765-aad2-6cbf111eac32)

**Caution: Deleting a project area will also delete any associated development sites and building levels.**

### Renaming a Project Area

A project area can be renamed by left clicking on the project area in the Project Setup panel and left clicking on the pencil and paper button on the right hand side of the project areas panel.

![Project_Settings_Rename_Project_Area](https://github.com/user-attachments/assets/17ae6b1f-622b-40ca-988f-b8af2c133fd3)

A new window will open which will allow you to rename the project area.

![Project_Area_Rename_Window](https://github.com/user-attachments/assets/d65bb8bd-b195-4a6e-b04a-5319f56c04a8)

> Should a name already be used, QCity will warn you that the name already exists and will not allow you to reuse it.

### Filtering Project Areas

The project area list can be filtered using the text field located on top of the project area list.

![Project_Area_Filter_Text](https://github.com/user-attachments/assets/8ec5e88c-a97a-41f3-8e33-e9d706185a01)

The project area list can also be filtered using the `Filter by map canvas` button with the appearance of a funnel on top of the project area list. Using this filter option will filter the project area list to only the project areas visible in the current map view. The `Filter by map canvas` and text filter can be used together.

![Project_Area_Filter_Spatial](https://github.com/user-attachments/assets/5f30ff98-2916-4596-b1b5-9ca362ec3033)

> The selected project area will always be visible in the project area list even if it does not match the text filter or `Filter by map canvas`. If the currently selected project area does not match the text filter or `Filter by map canvas`, the string "(selected)" will be appended to the name in the list to indicate that the project area is currently selected and shown in the list even if it doesn't match the applied filters.

## Development Sites

Each development site has the following settings that can be configured:

1. General Details
2. Development Statistics
3. Car Parking Statistics
4. Bike Parking Statistics

### Relation to Project Area

The `Development Sites` tab includes the name of the project area which it is associated with under the development sites heading. This provides you with an indication which project area you are creating the development site within.

![Development_Sites_Heading](https://github.com/user-attachments/assets/93a1f4a7-3a5c-40ea-8f57-6724b205e34a)

Should you digitize a development site outside of the project area boundary, QCity will present a warning that the development site is outside of the spatial extent of the project area.

![Development_Sites_Warning_Spatial_Extent](https://github.com/user-attachments/assets/234ece4c-0b81-4a28-9764-231d432452bd)

> The development site is linked to the project area that is selected in the projects tab. When working with multiple project areas, always ensure you check the header of the development sites tab to see which project area it is associated with.

### Creating a Development Site

To create a new development site, left click on the green + button on the right hand side of the development sites panel.

![Development_Sites_Create](https://github.com/user-attachments/assets/868f6c10-74b8-4714-8168-8bb85f09e499)

Then left click on the map area to start creating a polygon. Keep left clicking to create more points in the polygon and then right click to finish digitizing the polygon.

Once digitizing the polygon has been completed, a window will appear requiring a development site name to be provided.

![Development_Site_Name](https://github.com/user-attachments/assets/8e3c6b9a-2a09-4194-865b-aa4627e89654)

### Creating a Development Site - Snapping

When creating new development sites, often the boundaries correspond to existing cadastral boundaries. In order to digitize a development site to the boundaries of cadastral lots or other features, snapping needs to be enabled.

Snapping options are available in the QGIS Snapping toolbar.

![Snapping_Toolbar](https://github.com/user-attachments/assets/24dde987-79de-4d38-9ad8-174b0d5a77a6)

If the Snapping toolbar is not visible, left click on `View`, hover the cursor over `Toolbars` and left click on `Snapping Toolbar` to enable the Snapping Toolbar.

![Snapping_Toolbar_Checkbox](https://github.com/user-attachments/assets/02a301ef-8b03-4026-bdcf-c4fefc95e0dd)

To enable snapping, left click on the `Enable Snapping` button on the Snapping Toolbar which appears as a red magnet.

![Enable_Snapping](https://github.com/user-attachments/assets/ecf75a98-b8c5-46ba-8391-d4113eae3c6c)

To enable snapping to a specific layer, left click on the snapping options dropdown icon situated to the right of the `Enable Snapping` button. Left click on the `Advanced Configuration`.

![Snapping_Options_Menu](https://github.com/user-attachments/assets/e338b263-3f79-45c7-8ca7-0677c1e5617e)

Once the Snapping toolbar is set to advanced configuration, left click on the `Edit Advanced Configuration` button which appears as an eye icon. Left click on the checkbox next to the layer you would like to snap to and from the `Type` dropdown, select whether you would like to snap to vertices, segments etc.

![Snapping_Advanced_Configuration](https://github.com/user-attachments/assets/b10886f2-1eab-4a1c-a6d3-26c94ad44430)

Once snapping has been enabled, when created a new development site, you will see a purple indicator on the map canvas to snap to the desired features.

![Snapping_Indicator](https://github.com/user-attachments/assets/0120e5af-4b45-4a2a-b97c-1e9487a403f5)

> For more information on using snapping within QGIS, please see the [QGIS documentation](https://docs.qgis.org/latest/en/docs/user_manual/working_with_vector/editing_geometry_attributes.html#snapping-and-digitizing-options).

### Deleting a Development Site

A development site can be deleted by selecting the development site you want to delete in the development sites panel and left clicking on the red minus button on the right hand side of the development sites panel.

![Development_Sites_Delete](https://github.com/user-attachments/assets/f067ff76-87e3-464a-988c-31196a16f316)

**Caution: Deleting a development site will also delete any associated building levels.**

### Renaming a Development Site

A development site can be renamed by selecting the development site you want to rename in the development sites panel and left clicking on the pencil and paper button on the right hand side of the development sites panel.

![Development_Sites_Rename](https://github.com/user-attachments/assets/97e05382-815b-4eec-ac17-976142c5f594)

A new window will open which will allow you to rename the development site.

![Development_Sites_Rename_Window](https://github.com/user-attachments/assets/3f382082-b439-4a53-ae90-858fe2787e46)

> Should a name already be used, QCity will warn you that the name already exists and will not allow you to reuse it.

### Filtering Development Sites

The development sites list can be filtered using the text field located on top of the development sites list.

![Development_Site_Filter_text](https://github.com/user-attachments/assets/f2d09bf3-542b-41ac-bc8a-bd76f6f18886)

The development sites list can also be filtered using the `Filter by map canvas` button with the appearance of a funnel on top of the development sites list. Using this filter option will filter the development sites list to only the development sites visible in the current map view. The `Filter by map canvas` and text filter can be used together.

![Development_Site_Filter_Spatial](https://github.com/user-attachments/assets/836faa3e-7ac9-4cb7-a50b-d4b1892f0c9a)

> The selected development site will always be visible in the development sites list even if it does not match the text filter or `Filter by map canvas`. If the currently selected development site does not match the text filter or `Filter by map canvas`, the string "(selected)" will be appended to the name in the list to indicate that the development site is currently selected and shown in the list even if it doesn't match the applied filters.

### General Details

The general details section of the developent sites tab allows you to input the following:

1. Location (Address)
2. Status - Drop down list including:
    1. `Constructed` for modeling of development sites already constructed
    2. `Proposed` for development sites where an approval has been issued but no construction has commenced
    3. `Modeled` for development sites which are hypothetical developments yet to occur
3. Year - The year of construction, approval or anticipated construction date
4. Owner - Owner of the development site
5. Site base height - The relative height of the development site. This can be set to positive or negative values and will result in building levels being shifted vertically when viewed in 3D
6. Area - The area of the development site

### Development Statistics

The development statistics are set to automatically calculate floorspace and dwelling yield by default. The values are calculated from the building levels associated with the development sites. Should you wish to model an already constructed or approved building, untick the `Automatically calculate floorspace` checkbox and input the floorspace and dwelling values for the development site manually.

![Development_Statistics_Manual_Configuration](https://github.com/user-attachments/assets/f31925c1-baeb-4748-bdac-c0a981786125)

> Modeling the commercial floorspace and dwelling yield for already constructed or approved developments does not need the building levels to be modeled in order for QCity to aggregate the data. The building levels are only required to be created for constructed or approved development sites if you wish to visualize the development in a map.

### Car Parking Statistics

The car parking statistics are set to automatically calculate the number of car parking bays for the development site by default. The values are calculated from the commercial and office floorspace and number of dwellings from the building levels and the parking ratios set in the [project settings](#project-settings). Should you wish to model an already constructed or approved building, untick the `Automatically calculate car parking` check box and input the number of commercial, office and residential bays for the development site manually.

![Car_Parking_Statistics_Manual_Configuration](https://github.com/user-attachments/assets/f4d335ef-3e08-4f67-9fd8-b68b419fdf00)

> Modeling the car parking bays for already constructed or approved developments does not need the building levels to be modeled in order for QCity to aggregate the data. The building levels are only required to be created for constructed or approved development sites if you wish to visualize the development in a map.

### Bike Parking Statistics

The bike parking statistics are set to automatically calculate the number of bike parking bays for the development site by default. The values are calculated from the commercial and office floorspace and number of dwellings from the building levels and the parking ratios set in the [project settings](#project-settings). Should you wish to model an already constructed or approved building, untick the `Automatically calculate bicycle parking` check box and input the number of commercial, office and residential bays for the development site manually.

![Bike_Parking_Statistics_Manual_Configuration](https://github.com/user-attachments/assets/9733a83f-502f-4af6-887e-17a949dbb772)

> Modeling the bike parking bays for already constructed or approved developments does not need the building levels to be modeled in order for QCity to aggregate the data. The building levels are only required to be created for constructed or approved development sites if you wish to visualize the development in a map.

### Viewing Data for Individual Development Sites

Viewing the data for each development site can done in two ways. The first is to left click on the development site in the development sites list in the development sites tab and view the data in the:

1. General Details
2. Development Statistics
3. Car Parking Statistics
4. Bike Parking Statistics

This approach is appropriate for viewing the statistics for an individual development site at a time. However, if the project area has many development sites, an alternative way to view the statistics for each development site is to use the QGIS attribute table.

To open the attribute table for the development sites layer, go to the development sites layer in the Layers panel and left click on it to select it.

![Development_Sites_Layer_Selected](https://github.com/user-attachments/assets/18f3700b-b7c7-4b16-80e7-ebde6b10647e)

If the Layers panel is not visible, left click on `View` in the top left hand corner of the QGIS window, then hover the cursor over the `Panels` entry in the menu and make sure the Layers panel checkbox is ticked. If the Layers panel is not checked, left click on it to enable the panel.

![Layers_Panel_Checkbox](https://github.com/user-attachments/assets/a2271d3d-d2b1-4629-9479-0820834ad410)

Once the development sites layer is selected, right click on the development sites layer in the Layers panel and left click on `Open Attribute Table` in the menu. This will open the attribute table for the development sites layer.

![Development_Sites_Attribute_Table](https://github.com/user-attachments/assets/db406927-2577-46c4-9895-29e48db3617e)

With the attribute table you can view the statistics for all the development sites across **all** project areas within the QCity Package.

> If you would like to export the statistics for the development sites from the QGIS attribute table into a spreadsheet, you can do this by left clicking in the top left hand corner of the attribute table next to the field *fid* and using the keyboard shortcut Ctrl + C and pasting into the spreadsheet using Ctrl + V.

## Building Levels

### Relation to Development Sites

The `Building Levels` tab includes the name of the development site which it is associated with under the building levels heading. This provides you with an indication which development site you are creating the building levels within.

![Building_Levels_Heading](https://github.com/user-attachments/assets/98d6ec08-71e6-4039-9345-96908a02e25d)

Should you digitize a building level outside of the development site boundary, QCity will present a warning that the building level is outside the spatial extent of the development site.

![Building_Levels_Warning_Spatial_Extent](https://github.com/user-attachments/assets/a49a78f8-c4b2-453c-83ee-9de7d74d9c1c)

> The building levels are linked to the development site that is selected in the development sites tab. When working with multiple development sites, always ensure you check the header of the building levels tab to see which development site it is associated with.

### Creating a new Building Level

To create a new building level, left click on the green + button on the right hand side of the building levels panel.

![Building_Levels_Create](https://github.com/user-attachments/assets/45c88dc8-b47d-434f-aad5-2d62a92a75f6)

Then left click on the map area to start creating a polygon. Keep left clicking to create more points in the polygon and then right click to finish digitizing the polygon.

Once digitizing the polygon has been completed, a window will appear requiring a building level name to be provided.

![Building_Levels_Name](https://github.com/user-attachments/assets/0fc680d6-f578-453c-9e52-c19dcb30538d)

Left click on `OK` and the building level will be created.

### Creating a new Building Level with Snapping

When creating new building levels, often the boundaries correspond to the boundaries of existing features such as cadastral boundaries or development site boundaries. In order to digitize a building level to the boundaries of cadastral lots or other features, snapping needs to be enabled.

Snapping options are available in the QGIS Snapping toolbar.

![Snapping_Toolbar](https://github.com/user-attachments/assets/24dde987-79de-4d38-9ad8-174b0d5a77a6)

If the Snapping toolbar is not visible, left click on `View`, hover the cursor over `Toolbars` and left click on `Snapping Toolbar` to enable the Snapping Toolbar.

![Snapping_Toolbar_Checkbox](https://github.com/user-attachments/assets/02a301ef-8b03-4026-bdcf-c4fefc95e0dd)

To enable snapping, left click on the `Enable Snapping` button on the Snapping Toolbar which appears as a red magnet.

![Enable_Snapping](https://github.com/user-attachments/assets/ecf75a98-b8c5-46ba-8391-d4113eae3c6c)

To enable snapping to a specific layer, left click on the snapping options dropdown icon situated to the right of the `Enable Snapping` button. Left click on the `Advanced Configuration`.

![Snapping_Options_Menu](https://github.com/user-attachments/assets/e338b263-3f79-45c7-8ca7-0677c1e5617e)

Once the Snapping toolbar is set to advanced configuration, left click on the `Edit Advanced Configuration` button which appears as an eye icon. Left click on the checkbox next to the layer you would like to snap to and from the `Type` dropdown, select whether you would like to snap to vertices, segments etc.

![Snapping_Advanced_Configuration](https://github.com/user-attachments/assets/b10886f2-1eab-4a1c-a6d3-26c94ad44430)

Once snapping has been enabled, when created a new building level, you will see a purple indicator on the map canvas to snap to the desired features.

![Snapping_Indicator](https://github.com/user-attachments/assets/0120e5af-4b45-4a2a-b97c-1e9487a403f5)

> For more information on using snapping within QGIS, please see the [QGIS documentation](https://docs.qgis.org/latest/en/docs/user_manual/working_with_vector/editing_geometry_attributes.html#snapping-and-digitizing-options).

### Creating a new Building Level with Advanced Digitizing

When digitizing building levels you may wish to digitize with specific measurements and angles in order to create polygons with accurate setbacks and lengths. In order to digitize with this level of accuracy, you will need to use the QGIS Advanced Digitizing Tools.

#### Enabling Advanced Digitizing Tools

To enable the Advanced Digitizing Tools, left click on `View` in the top left corner of the QGIS window, hover the cursor over `Panels` menu entry and left click on `Advanced Digitizing` to enable the Advanced Digitizing panel.

![Advanced_Digitizing_Checkbox](https://github.com/user-attachments/assets/ab843c0c-7497-490f-94b0-cc32712e3335)

Once enabled, the Advanced Digitizing panel will usually open on the left hand side of the QGIS window.

![Advanced_Digitizing_Panel](https://github.com/user-attachments/assets/e515aab7-8829-43f9-b5dc-8f091819fd4c)

#### Using Advanced Digitizing Tools

To enable the Advanced Digitizing tools, left click on the green + button on the right hand side of the building levels panel to start digitizing a new building level polygon. Then before left clicking on the map area to create the first point in the polygon, left click on the `Enable Advanced Digitizing Tools` button in the Advanced Digitizing Tools panel which appears as a ruler and triangle icon.

![Advanced_Digitizing_Enable](https://github.com/user-attachments/assets/6d330d6c-a04f-4b65-8316-8f097d3fc008)

Once the Advanced Digitizing tools are enabled, you will notice that the cursor changes. Before creating the first point of the polygon, consider enabling construction mode to create a series of guides with the appropriate setbacks and wall lengths for the building level. Construction mode can be enabled by left clicking on the `Construction mode` button on the Advanced Digitizing panel which appears as a floor plan and hammer icon.

![Advanced_Digitizing_Construction_Mode](https://github.com/user-attachments/assets/8b4a0844-887c-415d-9563-8eb4e6f8c22d)

A drop down menu in the `Construction mode` button allows you to:

1. Record the construction guides
2. Show or hide the construction guides
3. Snap to the visible construction guides
4. Clear the construction guides completely

> The construction mode can also be enable and disabled with the keyboard shortcut `c` when using the Advanced Digitizing tools.

Begin creating a new building level polygon by left clicking on the map area. With the Advanced Digitizing tools enabled, you can input the distance and angle you would like to create the first length of the polygon.

![Advanced_Digitizing_Distance_and_Angle](https://github.com/user-attachments/assets/e3a1d9c5-46d7-45d5-a473-7c3f6d3ce7ec)

Once you had created the first point of the polygon, enter the distance and angle and left click again to create the next point. Repeat this process and right click to finish the polygon. Once you complete the building level polygon, a window will appear asking for a name of the building level polygon as outlined in [Creating a Building Level](#creating-a-new-building-level).

> For more information on the QGIS Advanced Digitizing tools, please see the [QGIS Documentation](https://docs.qgis.org/latest/en/docs/user_manual/working_with_vector/editing_geometry_attributes.html#the-advanced-digitizing-panel)

### Digitizing multi part building levels

Some development sites have multiple separate dwellings on the same level such as townhouse developments. To digitize multi part building levels, begin by putting the building levels layer into edit mode by right clicking on the building levels layer in the layer panel and left clicking on `Toggle Editing` in the context menu.

![Building_Levels_Multi_Part_Enable_Editing](https://github.com/user-attachments/assets/5264bfa3-22b0-4b69-8bb8-16f862fe541d)

Once the building levels layer is in edit mode, left click on the green + button on the right hand side of the building levels panel.

![Building_Levels_Multi_Part_Create](https://github.com/user-attachments/assets/3943766a-4455-4239-88da-fdd0ea7db9f4)

Then left click on the map area to start creating a polygon. Keep left clicking to create more points in the polygon and then right click to finish digitizing the polygon.

Once digitizing the polygon has been completed, a window will appear requiring a building level name to be provided.

![Building_Levels_Name](https://github.com/user-attachments/assets/b6e26028-5b30-4ea6-8c9a-9fd3a6831520)

Left click on `OK` and the building level will be created.

> Note: To digitize with higher accuracy, consider using snapping as documented in [Creating a new Building Level with Snapping](#creating-a-new-building-level-with-snapping) and the advanced digitizing tools as documented in [Creating a new Building Level with Advanced Digitizing](#creating-a-new-building-level-with-advanced-digitizing).

Left click on the `Save Layer Edits` button on the Digitizing Toolbar.

![Building_Levels_Multi_Part_Save_Edits](https://github.com/user-attachments/assets/f638912e-7a94-4a06-a5f1-3f5bde8bd403)

The first part of the multi part building level is now created. In order to create other parts, ensure that the first part of the building level is selected and left click on the `Add Part` button in the Advanced Digitizing Toolbar.

![Building_Levels_Multi_Part_Add_Part](https://github.com/user-attachments/assets/354492dd-7e42-4879-b315-5b4494ac1a2e)

>If the Advanced Digitizing Toolbar is not visible, left click on `View` and hover the cursor over `Toolbars` and left click on the `Advanced Digitizing Toolbar` menu entry to enable it.
>
>![Building_Levels_Multi_Part_Advanced_Digitizing_Toolbar](https://github.com/user-attachments/assets/6cc24c8c-f896-4c5d-b498-f2c031d5a9a9)

Then left click on the map area to start creating a new polygon part. Keep left clicking to create more points in the polygon part and then right click to finish digitizing the polygon part. This will add another part to the first polygon. Repeat this process to add as many parts as required.

Left click on the `Save Layer Edits` button on the Digitizing Toolbar to save the changes.

![Building_Levels_Multi_Part_Save_Edits_Complete](https://github.com/user-attachments/assets/863ee83c-ad8e-4ff0-8f11-7233e6171539)

Toggle the editing mode for the building levels layer to off by right clicking on the building levels layer in the layer panel and left clicking on `Toggle Editing`. A multi part polygon is now created which represents multiple separate dwellings in a development site.

![Building_Levels_Multi_Part_Complete](https://github.com/user-attachments/assets/343dce6f-c8a8-465d-8661-cba80f70934c)

>Creating multiple parts to polygons can also be used to digitize development sites and project areas that are not contiguous.

### Deleting a Building Level

A building level can be deleted by selecting the building level you want to delete in the building levels panel and left clicking on the red minus button on the right hand side of the building levels panel.

![Building_Levels_Delete](https://github.com/user-attachments/assets/e67ec900-5de8-4f00-ab20-b37766daa460)

### Duplicating a Building Level

A building level can be duplicated by selecting the building level you want to duplicate in the building level panel and left clicking on the `Duplicate selected building level` button on the right hand side of the building levels panel.

![Building_Levels_Duplicate](https://github.com/user-attachments/assets/da8cd485-6e43-4db0-b903-ad7109128da2)

A new window will open which will let you assign a new name for the duplicated building level.

![Building_Levels_Duplicate_Window](https://github.com/user-attachments/assets/f4f5d2ee-a3e8-4d02-b261-54cbfb105e42)

> Should a name already be used, QCity will warn you that the name already exists and will not allow you to reuse it.

### Renaming a Building Level

A building level can be renamed by selecting the building level you want to rename in the building level panel and left clicking on the pencil and paper button on the right hand side of the building level panel.

![Building_Levels_Rename](https://github.com/user-attachments/assets/f4f2d2fe-588e-4349-aadd-6ea0af5dfebc)

A new window will open which will allow you to rename the building level.

![Building_Levels_Rename_Window](https://github.com/user-attachments/assets/f94c95e0-9fcb-45f1-9d0d-9dd6b79319f2)

> Should a name already be used, QCity will warn you that the name already exists and will not allow you to reuse it.

### Changing the order of Building Levels

The order of building levels in the building levels panel can be changed by left clicking on the up and down arrow buttons on the right hand side of the building levels panel.

![Building_Levels_Reorder](https://github.com/user-attachments/assets/2898c83b-e605-434a-93ad-7bc08be178bd)

Reordering the building levels in the building levels panel will also change their position in the 3D map. In the below image the ground level has been moved to the top of the list and now is at the top of the building when viewed in 3D.

![Building_Levels_Reorder_3D](https://github.com/user-attachments/assets/dda5f27f-5d35-4b7b-870a-4745cbb73404)

### Level Composition

For each building level there is a Level Composition section of the panel which allows you to specify the percentage of commercial, office and residential floor space for that building level. Each building level can have a different level composition. For the residential floorspace, this is further broken down into the percentage of the **residential floorspace** that is used for 1 bedroom, 2 bedroom, 3 bedroom and 4+ bedroom dwellings. A total percentage figure is provided which will turn red if the percentage exceeds 100%.

If the `Automatically calculate floorspace`, `Automatically calculate car parking` and `Automatically calculate bicycle parking` are enabled for the development site, changes to the level composition will automatically recalculate the floorspace, dwelling yield and parking numbers. This will use the dwelling sizes and parking rates specified in the ![Project Settings](#project-settings).

The level composition section of the building levels panel also includes the following:

1. Floor number - This represents the building level when viewed in 3D with floor number 1 being the lowest floor in the 3D building. Moving the building level up and down will automatically change this value.
2. Floor level - This represents the floor level of the building level which is dependent on the floor heights and levels of the building levels beneath it.
3. Floor height - This represents the height of the building level in 3D and will impact the floor level of the building levels above it. Changing the floor height will change the floor level of building levels above.

![Building_Levels_Composition](https://github.com/user-attachments/assets/b4c63d90-5a81-425b-8631-6ae6a57ab8ef)

> The currently selected building level name will be shown in brackets after the Level Composition heading.

### Unallocated Residential Floorspace

At the bottom of the building levels panel is the Unallocated Residential Floorspace table. Often when modeling dwellings in a building the calculations will result in some left over area. The Unallocated Residential Floorspce table shows the following information:

1. Dwelling size specified in the ![Project Settings](#project-settings).
2. Yield for each dwelling type from the allocated floorspace in the building level.
3. Unallocated area for each dwelling type and a total unallocated area for the building level. If the unallocated area is more than the size of certain dwelling types (1 bedroom, 2 bedroom etc) you may want to consider adjusting the percentage allocated to each dwelling type in the Level Composition to get a more optimal dwelling yield.

![Building_Levels_Unallocated_Residential_Floorspace](https://github.com/user-attachments/assets/ff5c147c-8adf-4171-8049-62127e41da02)

## Statistics

The 4th tab in QCity is the Statistics tab. This tab shows the development statistics for each project area and lets you export the data to view in an application such as a spreadsheet.

At the top of the Statistics tab is a drop down menu which lists all the project areas in the QCity package. Left click on the project area you want to see the statistics for.

![Statistics_Project_Drop_Down](https://github.com/user-attachments/assets/5a74fed1-a4ed-4018-97bd-91dfb57589d3)

Below this drop down menu are two buttons as follows:

1. `Update` - updates the statistics for the project area. This button will change to a red font `Requires update` when the data in the Statistics tab is out of date with changes to the data. Left clicking on the `Requires Update` button will update the statistics for the project area.
2. `Export` - Exports the data for the project area to a csv format which can then be imported into an application such as a spreadsheet. Left click on the `Export` button to export the data. This will open the operating system save dialog which will enable you to save the csv to the desired location.

![Statistics_Requires_Update](https://github.com/user-attachments/assets/12b6c2ee-ba42-4510-886f-1bc6bb7a6502)

Below the `Update` and `Export` buttons are the development statistics, car parking statistics and bike parking statistics. These statistics are generated from the project area, development sites and building levels data and will be automatically updated when the `Update` button is left clicked.

![Statistics](https://github.com/user-attachments/assets/01382af4-b278-4690-a5b0-abbe199916ff)

## Styling Building Levels by Development Status

By default the building levels in QCity are styled with the same color for all building levels in the 3D map. In order to style building levels based on the development status (constructed, modeled or proposed), this information will need to be joined from the development sites layer.

### Joining the building levels and development sites layers

The building levels layer includes a field `development_site_pk` which corresponds to the `fid` field in the development sites layer. In the below example development Site D has a `fid` value of 5 and the building levels associated with development Site D have a matching `development_site_pk` value of 5.

![3D_Styling_Attribute_Table](https://github.com/user-attachments/assets/1e7eb125-e25e-4c76-9425-28739ad7b110)

In order to apply the development status to the building levels, a join by field value will need to be used. Open the Processing Toolbox in QGIS by left clicking on `View` menu, then hover over `Panels` in the menu and left click on the `Processing Toolbox` checkbox to enable the Processing Toolbox. The Processing Toolbox will open as a new panel.

![3D_Styling_Processing_Toolbox](https://github.com/user-attachments/assets/c98522c3-d903-4e7f-976a-71cd52c31624)

Once the Processing Toolbox is open, left click in the `Search` bar at the top of the Processing Toolbox panel and type Join attributes by field value.

This will reduce the list of available processing algorithms. Open the `Join attributes by field value` algorithm by double left clicking on it. A new window will appear.

![3D_Styling_Join_Algorithm](https://github.com/user-attachments/assets/7c4df1b0-3097-4042-9935-d8b91751a543)

Set the `Input layer` to building_levels, set the `Table field` to development_site_pk, set the `Input layer 2` to development_sites and set the `Table field 2` to fid.

Under the `Layer 2 fields to copy` left click on the button to the right with 3 dots.

![3D_Styling_Join_Algorithm_fields_to_copy](https://github.com/user-attachments/assets/faa3093e-60b2-4e0b-bd20-4bb6a02caec8)

Select the site_status field by left clicking on the checkbox to the left of the field.

![3D_Styling_Join_Algorithm_fields_site_status_selected](https://github.com/user-attachments/assets/2de553e8-9ee3-4d88-a746-9f93482a72c4)

Left click on `Run` to run the algorithm. This will create a new temporary layer called Joined layer. This Joined layer is a copy of the building levels layer but with the site_status field taken from the development sites layer.

![3D_styling_joined_layer_attribute_table](https://github.com/user-attachments/assets/da82e29a-303b-4744-ac9f-82d61723a52a)

> Note that the temporary joined layer can be made permanent by right clicking on the layer in the layer panel and left clicking on `Make Permanent...` and saving the layer in the desired location.

### Styling the building levels by site status

Left click on the Joined layer in the layer panel and Open the Layer Styling panel.

> If the Layer Styling panel is not open, left click on `View`, then hover the cursor over `Panels` in the menu and left click on the `Layer Styling` checkbox to enable the Layer Styling panel.

Left click on the `3D view` tab represented by a cube with 3 different colored sides. Set the styling to `Rule-based` from the drop down menu in the `3D view`.

![3D_styling_3D_view](https://github.com/user-attachments/assets/38967597-1489-46cf-a17f-c3e75d3ddc5c)

Left click on the `Add rule` button at the bottom of the Layer Styling panel represented by a green +.

![3D_styling_3d_view_add_rule](https://github.com/user-attachments/assets/929e51d6-a12d-4bab-9427-b18292858ebf)

In the `Filter` entry, enter the text "site_status" = 'C'.

> This will filter the 3D view to just the constructed building levels.

Left click on the `Data defined override` button next to the `Offset` entry and hover the cursor over the `Field type` menu entry and select `base_height`.

![3D_styling_3D_view_offset](https://github.com/user-attachments/assets/ec0052a5-4cd4-42aa-9dd4-fe6408e3f181)

Left click on the `Data defined override` button next to the `Extrusion` entry and hover the cursor over the `Field type` menu entry and select `level_height`.

![3D_styling_3D_view_extrusion](https://github.com/user-attachments/assets/1662712d-8ba3-4aea-a549-1077218a05f1)

Set the desired color for the 3D building levels in the `Diffuse` and `Ambient` drop downs.

![3D_styling_3D_view_diffuse](https://github.com/user-attachments/assets/5e91683e-ab2d-4159-b526-1fdd734b94fa)

Left click on the blue back arrow at the top of the `Edit Rule` panel to see the list of rules for the Joined layer.

![3D_styling_3D_view_back_arrow](https://github.com/user-attachments/assets/056d192d-0900-4c80-bc6b-c851a2933ff4)

In order to create the 3D styling for the proposed and modeled building levels, repeat the steps in ![Styling building levels by site status](#Styling%20building%20levels%20by%20site%20status) and change the `Filter` entry to "site_status" = 'P' for proposed building levels and "site_status" = 'M' for modeled building levels.

![3D_styling_3D_view_all_rules](https://github.com/user-attachments/assets/d695e61b-56b3-4d8c-bc68-f4de840a37af)

## QCity Algorithms

> This section of the documentation is currently being created for the upcoming QCity 1.0 release and is incomplete.

QCity includes a number of processing algorithms that are installed in the QGIS Processing Toolbox when QCity is installed. To view the QCity algorithms, open the QGIS Processing Toolbox by left clicking on `View`, then scroll down the menu to `Panels` and then left clicking on `Processing Toolbox`.

![Algorithm_Enable_Processing_Toolbox](https://github.com/user-attachments/assets/2af33053-3b9e-46ae-96ac-6bae4e6d6153)

The QGIS Processing Toolbox will open as a new panel in the main QGIS window.

QCity algorithms are grouped into a QCity group in the QGIS Processing Toolbox and provide additional QCity specific functionality to assist with QCity data processing. Expand the QCity group by left clicking on the small triangle next the QCity entry to view the QCity algorithms. Double click on the QCity algorithm you wish to use.

![Algorithm_QCity_Algorithms_Processing_Toolbox](https://github.com/user-attachments/assets/d78f612f-2955-4bea-846a-1552b462fbb7)

### Import Development Sites

> Introduced in upcoming QCity 1.0.

<!-- TODO: Update above note once QCity 1.0 is released -->

The Import Development Sites algorithm allows you to import polygons from another layer, such as a cadastre layer, into a target project area and map certain fields. The algorithm will not import polygons that have more than 5% of their area outside of the target project area or have more than 5% of their area overlapping an existing development site in the target project area.

<!-- TODO: Update the above sentence to reflect the default behaviour
     TODO: Update images once decision has been made on whether the Only features wholely within project area and Don't import features that overlap existing development sites checkboxes are to be retained or removed.-->

To begin using the algorithm, double click on the `Import development sites` algorithm in the QCity group in the QGIS Processing Toolbox. This will open the Import Development Sites algorithm window.

![Algorithm_Import_Development_Sites_Processing_Toolbox](https://github.com/user-attachments/assets/aec918ae-c287-42a3-9cce-08701282e47b)

#### Target Project Area

Left click on the `Target project area` drop down to select the project area you wish to create the development sites through the import process.

> At least one project area must be created to import development sites into. To create a project area, follow the steps in ![Creating A Project Area](###Creating-A-Project-Area)

![Algorithm_Import_Development_Sites_Project_Selection](https://github.com/user-attachments/assets/f022ce6b-2d3a-4ac5-a8ec-95dfdf28451f)

#### Source Layer Selection

Once the target project area is selected, left click on the `Source layer for development sites` drop down to select the layer to import the development sites polygons from. This could be a cadastre layer with existing cadastral lots.

![Algorithm_Import_Development_Sites_Source_Selection](https://github.com/user-attachments/assets/a80343ab-6daf-4d5f-aa60-e13e17dcb8c4)

The polygons from the source layer can be filtered by left clicking on the `Advanced options` button with a wrench icon next to the `Source layer for development sites` drop down.

![Algorithm_Import_Development_Sites_Source_Selection_Advanced_Options](https://github.com/user-attachments/assets/6850f2c3-cf10-42a8-a1a0-6408802c19f8)

In the feature filter enter a QGIS expression to filter the data. The following are some examples of expressions using a field in the source layer named `land_type`. The source layer you are using may have different field names.

1. "land_type" = 'FHOLD' to only import polygons where the field `land_type` has a value of 'FHOLD' to represent freehold lots.
2. "land_type" IN('FHOLD', 'STPLN') to only import polygons where the field `land_type` has a value of 'FHOLD' or 'STPLN' to represent freehold and strata lots.
3. "land_type" = 'FHOLD' AND $area > 1000 to only import polygons where the field `land_type` has a value of 'FHOLD' to represent freehold lots and the land are is greater than 1000 square metres.
4. "land_type" IN('FHOLD', 'STPLN') AND "owner" = 'government' to only import polygons where the field `land_type` has a value of 'FHOLD' or 'STPLN' to represent freehold and strata lots and the owner is 'government'.

> Note that field names such as `land_type` in the above example use a double quote while string values (text) such as FHOLD in a field use a single quote

![Algorithm_Import_Development_Sites_Filter](https://github.com/user-attachments/assets/938da43b-41c5-4f43-b105-17236a259c3b)

Once the expression has been entered in the `Feature filter`, left click on the `Go back` button shown as a blue back arrow.

![Algorithm_Import_Development_Sites_Filter_Back_Button](https://github.com/user-attachments/assets/5fe07ea9-b3be-40ee-aea5-3a12b96d0d17)

An alternative to using the feature filter functionality is to select the polygons in the source layer and use the `Selected features only` checkbox below the `Source layer for development sites` drop down. This will only import the selected polygons in the source layer that have at least 95% of their area in the target project area and no more than 5% of their area overlapping with an existing development site.

![Algorithm_Import_Development_Sites_Source_Selection_Selected_Features_Only](https://github.com/user-attachments/assets/693cf7ef-847c-4ce2-8c01-5b549d95c889)

#### Filtering by extent

The Import Development Sites algorithm also allows the user to filter by spatial extent. This is exposed in the user interface as `Only import features within [optional]` setting. To filter by extent, left click on the button next to the `Only import features within [optional]` setting shown as a cursor over a map.

![Algorithm_Import_Development_Sites_Extent](https://github.com/user-attachments/assets/2f610128-7277-4706-8852-57aac24742a5)

In the extent menu, you can use the following options:

1. Calculate from layer - Will only import polygons from the source layer that intersect with the layer selected from the `Calculate from Layer` list.
2. Calculate from Layout Map - Will only import polygons from the source layer that intersect with the extent of a selected print layout.
3. Calculate from Bookmark - Will only import polygons from the source layer that intersect with the extent of a selected bookmark that is saved in the project file.
4. Use Current Map Canvas Extent - Will only import polygons from the source layer that intersect with the extent of the current map canvas (map view).
5. Draw on Map Canvas - Will only import polygons from the source layer that intersect with an area drawn on the map by the user.

> Note: In all cases where the `Only import features within` setting is used, only polygons with at least 95% of their area within the target project area will be imported.

Selecting the `Clip imported features to extent` will clip the polygons to the extent instead of importing the full polygon that intersects with the extent.

![Algorithm_Import_Development_Sites_Extent_Clip](https://github.com/user-attachments/assets/65a0a992-84d2-44c8-8bab-b3ade67f56b4)

#### Field Mapping

The Import Development Sites algorithm can map data from the source layer to a number of fields in the development sites layer. 

##### Site Status

The field  `Site Status` is a fixed drop down list which includes:

1. Constructed
2. Modelled
3. Proposed

Selecting one of the values in the `Site Status` drop down list will assign that value to all imported development sites.

![Algorithm_Import_Development_Sites_Site_Status](https://github.com/user-attachments/assets/7ef3efa9-a962-4a9c-964e-f0ccd10a1a49)

> Leaving the `Site Status` to [Not selected] will not set any value for the site status in the imported polygons. This will have to be set by the user after the import has occurred.

##### Site name attribute

The field `Site name attribute` is the name of the development sites in the development sites layer. This field can be mapped to a field in the source layer to import the values into the development sites layer together with the polygons. 

![Algorithm_Import_Development_Sites_Site_Name](https://github.com/user-attachments/assets/36863191-f10d-471a-87ba-5fb851faca2f)

The name values will then be used to display the name of each development site in the QCity panel.

![Algorithm_Import_Development_Sites_Site_Name_Panel](https://github.com/user-attachments/assets/a6ae8aa3-5b82-4bbd-846b-004bd5242e1a)

> Leaving the `Site name` attribute blank will not set any value for the site name in the imported polygons. This will have to be set by the user after the import has occurred.

##### Site address attribute

The field `Site address attribute` is the address of the development sites in the development sites layer. This field can be mapped to a field in the source layer to import the values into the development sites layer together with the polygons.

![Algorithm_Import_Development_Sites_Site_Address](https://github.com/user-attachments/assets/d59c16ee-45d3-48aa-8f86-186190916c65)

The address values will then be used to display the `Location (address)` of each development site in the QCity panel.

![Algorithm_Import_Development_Sites_Site_Address_Panel](https://github.com/user-attachments/assets/aa4d2960-69fd-436f-8164-fd99ab649e90)

> Leaving the `Site address` attribute blank will not set any value for the site address in the imported polygons. This will have to be set by the user after the import has occurred.

##### Site owner attribute

The field `Site owner attribute` is the owner of the development sites in the development sites layer. This field can be mapped to a field in the source layer to import the values into the development sites layer together with the polygons.

![Algorithm_Import_Development_Sites_Site_Owner](https://github.com/user-attachments/assets/f61666d7-4e2e-40fe-85d5-90d67850672d)

The owner values will then be used to display the `Owner` of each development site in the QCity panel.

![Algorithm_Import_Development_Sites_Site_Owner_Panel](https://github.com/user-attachments/assets/e6b361dc-76da-4702-b26a-3ac38994974b)

> Leaving the `Site owner` attribute blank will not set any value for the site owner in the imported polygons. This will have to be set by the user after the import has occurred.

##### Site year attribute

The field `Site year attribute` is the year of construction of a development in the development sites layer. This field can be mapped to a field in the source layer to import the values into the development sites layer together with the polygons.

> This field is an integer (whole number) field and cannot import values which contain non integer (such as letters or special characters) values.

![Algorithm_Import_Development_Sites_Site_Year](https://github.com/user-attachments/assets/14540968-c5ac-488c-b2af-90b9e930b87b)

The year values will then be used to display the `Year` of construction of each development site in the QCity panel.

![Algorithm_Import_Development_Sites_Site_Year_Panel](https://github.com/user-attachments/assets/f01eb19e-2742-4af7-ae97-ba3bb3fd9115)

> Leaving the `Site year` attribute blank will not set any value for the site year in the imported polygons. This will have to be set by the user after the import has occurred.

#### Run Import Development Sites Algorithm

Once all the settings for the Import Development Sites algorithm are set correctly, left click on the `Run` button in the bottom right hand corner of the window. The polygons will be imported into the development sites layer from the source layer.

![Algorithm_Import_Development_Sites_Run](https://github.com/user-attachments/assets/3dd70dea-eea9-4a0a-8b47-b81e6f9fd74b)

### Reassign Building Levels Algorithm

The Reassign Building Levels QCity algorithm lets the user copy building levels from one development site to another and assign the copied building levels to the new development site. The algorithm does this by checking which development site the building levels geometry is mostly situated over. This algorithm can also be used when copying building levels from one QCity package to another.

To begin using the Reassign Building Levels algorithm, create development sites as detailed in ![Creating a Development Site](###Creating-a-Development-Site). Then create building levels on one or more of the development sites as detailed in ![Creating a Building Level](###Creating-a-new-Building-Level). Select the `building_levels` layer in the `Layers` panel by left clicking on it.

![Algorithm_Reassign_Building_Levels_Layer_Selection](https://github.com/user-attachments/assets/4313ea6d-71c6-43d9-b323-ebc187d95b3d)

Enable editing for the layer by left clicking on the `Toggle Editing` button on the toolbar shown as a yellow pencil icon.

![Algorithm_Reassign_Building_Levels_Toggle_Editing](https://github.com/user-attachments/assets/ea742221-f542-40b4-9fca-9fe3f3624e0b)

Enable the `Advanced Digitizing` toolbar by left clicking on `View` and scrolling down the menu to `Toolbars` and left clicking on `Advanced Digitizing`.

![Algorithm_Reassign_Building_Levels_Enable_Advanced_Digitizing](https://github.com/user-attachments/assets/5604827f-1ba7-49bb-9273-558f1fb6d3cd)

Select the building levels to be copied and moved by: 

1. Left clicking on the `building_levels` layer in the `Layers` panel.
2. Left clicking on the `Select Features by Area or Single Click` button on the toolbar.
3. Left clicking and dragging over the building levels to be copied to make the selection.

![Algorithm_Reassign_Building_Levels_Select_Building_Levels](https://github.com/user-attachments/assets/4fadea0c-6ef7-47ae-9489-71e4a7eff3ee)

With the building levels selected, left click on the `Move Feature` drop down and select `Copy and Move Feature(s)`. 

![Algorithm_Reassign_Building_Levels_Copy_and_Move_Button](https://github.com/user-attachments/assets/8bd0c8bc-6b36-4585-a44d-a7f5b60d2c58)

Then left click on the selected building levels and move the copied levels to another development site.

![Algorithm_Reassign_Building_Levels_Copy_and_Move](https://github.com/user-attachments/assets/db905ee6-dada-4cdf-870c-898238e29132)

Save the layer edits by left clicking on the `Save Layer Edits` button on the toolbar.

![Algorithm_Reassign_Building_Levels_Save_Layer_Edits](https://github.com/user-attachments/assets/4cc19cd2-555c-4e9a-9d9f-a7e09cf9e7f5)

Once the all the building levels have been copied and layer edits saved. Left click on the `Toggle Editing` button to turn off layer edits.

![Algorithm_Reassign_Building_Levels_Toggle_Editing_Off](https://github.com/user-attachments/assets/1fe3cfc7-952b-4378-84da-c805ca82f659)

The newly copied building levels are still assigned to the original development site. The original development site will now have duplicated building level entries in the QCity development sites panel.

![Algorithm_Reassign_Building_Levels_Building_Levels_Assigned_to_Original_Development_Site](https://github.com/user-attachments/assets/6502520f-6e48-41e3-a95b-d4d667f2170f)

To reassign the copied building levels to the new development site, open the QCity group in the Processing Toolbox as detailed in ![QGIS Algorithms](##QCity-Algorithms) and double click on the `Reassign building levels` algorithm.

![Algorithm_Reassign_Building_Levels_Processing_Toolbox](https://github.com/user-attachments/assets/8672d171-43c3-4b4c-8cc0-bc308b9f0329)

To use the `Reassign Building Levels` algorithm:

1. Left click on the `Only reassign to development sites in [optional]` drop down which allows you to only reassign building levels to the development sites that are mostly below them in a specific project area.
2. Left click on the `Only reassign selected building levels` checkbox to only reassign **selected** building levels to the development sites that are mostly below them.
3. Left click on `Run` to reassign the building levels to the development sites that are mostly below them.

> Should no project area be selected from the `Only reassign to development sites in [optional]` drop down or the `Only reassign selected building levels` checkbox is left unchecked, all building levels across all project areas will be reassigned to the development site that they are mostly spatially situated over.

![Algorithm_Reassign_Building_Levels_Algorithm](https://github.com/user-attachments/assets/f83117e7-2054-4d81-a33e-665154215703)

The copied building levels are now reassigned to the new development site.

![Algorithm_Reassign_Building_Levels_Building_Levels_Assigned_to_New_Development_Site](https://github.com/user-attachments/assets/2fd8837e-98ca-4932-9f37-003bc813a49d)

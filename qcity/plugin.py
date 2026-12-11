from qgis.PyQt.QtCore import Qt, QCoreApplication, QVariant
from qgis.PyQt.QtWidgets import QAction, QPushButton, QMessageBox
from qgis.core import QgsProject, Qgis, QgsField, QgsVectorLayer

from .core import get_project_controller, SETTINGS_MANAGER
from qcity.gui.maptools import DrawPolygonTool, MapToolHandler
from qcity.core.processing import QCityProcessingImpl

from qcity.gui.processing import QCityProcessingGuiImpl
from .gui.gui_utils import GuiUtils
from .gui.dock import (
    QCityDock,
)


class QCityPlugin:
    def __init__(self, iface):
        self.dlg_config = None
        self.iface = iface
        self.actions = list()
        self.project = QgsProject.instance()
        self.dock = None
        self.action = None
        self.action_maptool = None
        self.map_tool = None
        self.handler = None
        self.schema_update_message = None

        self.processing: QCityProcessingImpl | None = None
        self.processing_gui: QCityProcessingGuiImpl | None = None

    def initGui(self) -> None:
        self.initProcessing()
        self.processing_gui = QCityProcessingGuiImpl()

        self.dock = QCityDock(self.project, self.iface)

        self.action = QAction("QCity")
        self.action.setCheckable(True)
        self.action.setIcon(GuiUtils.get_icon("plugin.svg"))
        self.actions.append(self.action)
        self.dock.setToggleVisibilityAction(self.action)

        self.iface.pluginToolBar().addAction(self.action)

        self.iface.addDockWidget(Qt.DockWidgetArea.RightDockWidgetArea, self.dock)

        self.action_maptool = QAction("QCity", self.iface.mainWindow())

        self.map_tool = DrawPolygonTool(
            map_canvas=self.iface.mapCanvas(),
            cad_dock_widget=self.iface.cadDockWidget(),
        )

        self.handler = MapToolHandler(self.map_tool, self.action_maptool)
        self.iface.registerMapToolHandler(self.handler)

        self.dock.main_panel().add_feature_clicked.connect(self.map_tool.add_feature)

        self.dock.setUserVisible(True)

        controller = get_project_controller()
        controller.requires_schema_update.connect(self._requires_schema_update)

    def initProcessing(self):
        self.processing = QCityProcessingImpl()

    def unload(self) -> None:
        """Removes the plugin menu item and icon from QGIS GUI."""
        if self.dock:
            self.dock.deleteLater()
            self.dock = None

        if self.handler:
            self.iface.unregisterMapToolHandler(self.handler)
            self.handler = None

        if self.action:
            self.action.deleteLater()
            self.action = None

        for a in self.actions:
            a.deleteLater()
        self.actions = []

        del self.processing_gui
        del self.processing

        controller = get_project_controller()
        controller.cleanup()
        controller.deleteLater()

    @staticmethod
    def tr(message) -> str:
        """Get the translation for a string using Qt translation API.

        We implement this ourselves since we do not inherit QObject.

        :param message: String for translation.
        :type message: str, QString

        :returns: Translated version of message.
        :rtype: QString
        """
        # noinspection PyTypeChecker,PyArgumentList,PyCallByClass
        return QCoreApplication.translate("QCityPlugin", message)

    def _requires_schema_update(self):
        message_widget = self.iface.messageBar().createMessage(
            "", self.tr("This QCity package requires a schema update")
        )
        details_button = QPushButton(self.tr("Update Now"))
        details_button.clicked.connect(self._update_schema)
        message_widget.layout().addWidget(details_button)
        self.schema_update_message = self.iface.messageBar().pushWidget(
            message_widget, Qgis.MessageLevel.Warning, 0
        )

    def _update_schema(self):
        self.iface.messageBar().popWidget(self.schema_update_message)
        self.schema_update_message = None

        reply = QMessageBox.question(
            self.iface.mainWindow(),
            self.tr("Schema Update Required"),
            self.tr(
                "Your QCity package requires a database schema update.\n\n"
                "It is strongly recommended that you save your QGIS project and "
                "back up your database before proceeding. Unsaved changes will be lost.\n\n"
                "Do you want to update the schema now?"
            ),
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        if reply != QMessageBox.StandardButton.Yes:
            return

        current_path = SETTINGS_MANAGER.get_database_path()

        if not self.iface.newProject(True):
            return

        # TODO - this logic will need to be moved and generalized when additional schema updates are required
        layer = QgsVectorLayer(
            f"{current_path}|layername=project_areas", "project_areas", "ogr"
        )
        if not layer.isValid():
            self.iface.messageBar().pushCritical(
                "", self.tr("Failed to open project_areas layer for schema update.")
            )
            return

        target_fields = [
            "car_parking_1_bedroom",
            "car_parking_2_bedroom",
            "car_parking_3_bedroom",
            "car_parking_4_bedroom",
            "bicycle_parking_1_bedroom",
            "bicycle_parking_2_bedroom",
            "bicycle_parking_3_bedroom",
            "bicycle_parking_4_bedroom",
        ]

        provider = layer.dataProvider()

        temp_fields = [
            QgsField(f"temp_{name}", QVariant.Double) for name in target_fields
        ]
        if not provider.addAttributes(temp_fields):
            self.iface.messageBar().pushCritical(
                "", self.tr("Failed to add updated columns.")
            )
            return
        layer.updateFields()

        attr_updates = {}
        for feat in layer.getFeatures():
            changes = {}
            for name in target_fields:
                temp_idx = layer.fields().indexFromName(f"temp_{name}")
                val = feat[name]
                changes[temp_idx] = float(val) if val is not None else None
            attr_updates[feat.id()] = changes

        if attr_updates and not provider.changeAttributeValues(attr_updates):
            self.iface.messageBar().pushCritical(
                "", self.tr("Failed to migrate column values.")
            )
            return

        old_indices = [
            layer.fields().indexFromName(name)
            for name in target_fields
            if layer.fields().indexFromName(name) != -1
        ]
        if not provider.deleteAttributes(old_indices):
            self.iface.messageBar().pushCritical(
                "", self.tr("Failed to remove old columns.")
            )
            return
        layer.updateFields()

        rename_map = {
            layer.fields().indexFromName(f"temp_{name}"): name
            for name in target_fields
            if layer.fields().indexFromName(f"temp_{name}") != -1
        }
        if not provider.renameAttributes(rename_map):
            self.iface.messageBar().pushCritical(
                "", self.tr("Failed to rename updated columns.")
            )
            return
        layer.updateFields()

        self.iface.messageBar().pushSuccess(
            "", self.tr("Schema updated successfully, please reopen the project")
        )

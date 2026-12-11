from qgis.PyQt.QtCore import Qt, QCoreApplication
from qgis.PyQt.QtWidgets import QAction, QPushButton
from qgis.core import QgsProject, Qgis

from .core import get_project_controller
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

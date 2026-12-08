"""Screenshots of the QGIS Browser panel for the File Management appendix.

Runs inside QGIS (tested with QGIS 3.34 on Linux) under a virtual display,
like qgis_screenshots.py:

    Xvfb :78 -screen 0 1440x900x24 &  DISPLAY=:78 openbox &
    LAB=/path/to/Lab05_joins DISPLAY=:78 qgis --nologo --code qgis_file_browser.py

LAB is a lab folder laid out as in the appendix (data/nc_counties.shp and
acs2024_nc_county.csv, output/counties_joined.gpkg, downloads/nc_counties.zip,
maps/). The county shapefile was cut from Natural Earth's admin-2 counties
(public domain). Writes fm-qgis-browser.png to $LAB/../shots/ (copy it to
images/file-management/), and prints the Browser's right-click menu entries
for a shapefile and a folder so the appendix text can be checked against
this QGIS version.
"""
import os, traceback
from qgis.core import *
from qgis.gui import *
from qgis.utils import iface
from qgis.PyQt.QtCore import QTimer, Qt, QPoint
from qgis.PyQt.QtWidgets import QApplication, QDockWidget, QTreeView, QMenu

LAB = os.environ['LAB'].rstrip('/')
OUT = os.path.join(os.path.dirname(LAB), 'shots')
os.makedirs(OUT, exist_ok=True)
mw = iface.mainWindow()
P = QgsProject.instance()


def browser_view():
    dock = mw.findChild(QDockWidget, 'Browser')
    dock.show(); dock.raise_()
    return dock, dock.findChild(QTreeView)


def expand(view, path_names):
    """Expand nodes whose display names are given in order, from the root."""
    model = view.model()
    parent = view.rootIndex()
    idx = None
    for name in path_names:
        QApplication.processEvents()
        found = None
        for r in range(model.rowCount(parent)):
            i = model.index(r, 0, parent)
            if model.data(i) == name:
                found = i; break
        if found is None:
            print('NOTFOUND', name, [model.data(model.index(r, 0, parent)) for r in range(model.rowCount(parent))], flush=True)
            return idx
        view.expand(found)
        if model.canFetchMore(found):
            model.fetchMore(found)
        parent = idx = found
    return idx


def setup():
    mw.showMaximized()
    lyr = QgsVectorLayer(LAB + '/output/counties_joined.gpkg|layername=counties_joined', 'counties_joined', 'ogr')
    lyr.setRenderer(QgsSingleSymbolRenderer(QgsFillSymbol.createSimple({'color': '#e8eef2', 'outline_color': '#6b7b88', 'outline_width': '0.25'})))
    P.addMapLayer(lyr)
    P.setCrs(QgsCoordinateReferenceSystem('EPSG:32119'))
    P.setPresetHomePath(LAB)
    P.write(LAB + '/lab05.qgz')
    ct = QgsCoordinateTransform(lyr.crs(), P.crs(), P)
    iface.mapCanvas().setExtent(ct.transformBoundingBox(lyr.extent()).buffered(20000))
    iface.mapCanvas().refresh()
    for name in ('Layers', 'ProcessingToolbox'):
        d = mw.findChild(QDockWidget, name)
        if d: d.hide()
    bm = iface.browserModel()
    for r in range(bm.rowCount()):  # start with no favorites
        item = bm.dataItem(bm.index(r, 0))
        if isinstance(item, QgsFavoritesItem):
            for c in list(item.children()):
                item.removeDirectory(c)
    iface.browserModel().addFavoriteDirectory(LAB, 'Lab05_joins')
    dock, view = browser_view()
    mw.resizeDocks([dock], [430], Qt.Horizontal)
    QTimer.singleShot(2500, lambda: step2(view))


def step2(view):
    model = view.model()
    root = view.rootIndex()
    for r in range(model.rowCount(root)):
        i = model.index(r, 0, root)
        if model.data(i) not in ('Favorites',):
            view.collapse(i)
    expand(view, ['Favorites', 'Lab05_joins'])
    QTimer.singleShot(1500, lambda: step3(view))


def step3(view):
    for sub in (['data'], ['downloads'], ['output']):
        expand(view, ['Favorites', 'Lab05_joins'] + sub)
    QTimer.singleShot(2000, lambda: step4(view))


def step4(view):
    expand(view, ['Favorites', 'Lab05_joins', 'output', 'counties_joined.gpkg'])
    expand(view, ['Favorites', 'Lab05_joins', 'downloads', 'nc_counties.zip'])
    QTimer.singleShot(2500, lambda: step5(view))


def step5(view):
    iface.mapCanvas().zoomToFullExtent()
    iface.mapCanvas().refresh()
    QTimer.singleShot(2000, lambda: step6(view))


def step6(view):
    iface.messageBar().clearWidgets()
    QApplication.processEvents()
    pm = QApplication.primaryScreen().grabWindow(0)
    pm.save(OUT + '/fm-qgis-browser.png')
    print('SHOT fm-qgis-browser', flush=True)
    # Right-click menu of the shapefile, to check the entry names.
    idx = expand(view, ['Favorites', 'Lab05_joins', 'data', 'nc_counties.shp'])
    if idx is None:
        model = view.model()
        d = expand(view, ['Favorites', 'Lab05_joins', 'data'])
        print('DATA ROWS', [model.data(model.index(r, 0, d)) for r in range(model.rowCount(d))], flush=True)
    else:
        view.setCurrentIndex(idx)
        rect = view.visualRect(idx)
        pos = rect.center()
        QTimer.singleShot(1500, lambda: menu_shot(view))
        try:
            view.customContextMenuRequested.emit(pos)
        except Exception:
            traceback.print_exc()
        return
    QTimer.singleShot(1000, QApplication.quit)


def dump(menu, indent=''):
    for a in menu.actions():
        if a.isSeparator():
            continue
        print('MENU', indent + a.text().replace('&', ''), flush=True)
        if a.menu():
            dump(a.menu(), indent + '  ')


def menu_shot(view):
    menus = [w for w in QApplication.topLevelWidgets() if isinstance(w, QMenu) and w.isVisible()]
    for m in menus:
        dump(m)
        m.close()
    print('MENUS', len(menus), flush=True)
    # Folder menu too.
    idx = expand(view, ['Favorites', 'Lab05_joins', 'data'])
    view.setCurrentIndex(idx)
    view.customContextMenuRequested.emit(view.visualRect(idx).center())
    QTimer.singleShot(1500, folder_menu)


def folder_menu():
    for m in [w for w in QApplication.topLevelWidgets() if isinstance(w, QMenu) and w.isVisible()]:
        print('--- folder menu', flush=True)
        dump(m)
        m.close()
    QTimer.singleShot(500, QApplication.quit)


QTimer.singleShot(4000, setup)

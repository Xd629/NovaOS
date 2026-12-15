# usage: qmlshot.py app.py out.png [page-js]
import sys, os, runpy
L="/home/user/NovaOS/pkg30/root/usr/lib/novaos"
sys.path.insert(0, L)
os.environ["QT_QPA_PLATFORM"]="xcb"
os.environ["PATH"]="/home/user/NovaOS/pkg30/root/usr/bin:"+os.environ["PATH"]
import common
from PyQt5.QtGui import QIcon
from PyQt5.QtCore import QTimer
out=sys.argv[2]; js=sys.argv[3] if len(sys.argv)>3 else ""
orig=common.QQmlApplicationEngine
class E(orig):
    def load(self, url):
        super().load(url)
        r=self.rootObjects()[0]
        def go():
            if js: r.setProperty(js.split("=")[0], eval(js.split("=")[1]))
            QTimer.singleShot(1500, lambda: (print("SAVE", r.grabWindow().save(out)), common.QGuiApplication.quit()))
        QTimer.singleShot(1200, go)
common.QQmlApplicationEngine=E
QIcon.setThemeSearchPaths(["/home/user/NovaOS/pkg30icons/root/usr/share/icons","/usr/share/icons"]); QIcon.setThemeName("NovaOS-dark")
sys.argv=[sys.argv[1]]
runpy.run_path(os.path.join(L, sys.argv[0]), run_name="__main__")

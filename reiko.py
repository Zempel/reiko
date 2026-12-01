"""
Copyright 2026 Bodo Zempel (github.com/zempel)
This program is free software. You can redistribute and/or modify it
under the terms of the GNU General Public License version 3.0
as published by the Free Software Foundation.
Description: Debian package installer in qt6
             Alternatively, we can install a list of packages via terminal like:
             apt install -y packagename1 packagename2
             This shall be an interface improvement.
Warning:     The removal feature is possibly dangerous, do not remove system apps.
Usage:       Either doubleclick reiko_0.2,
             or for more usage, create such a pkgs+.desktop file:
´´´
[Desktop Entry]
Name=pkgs+
Exec=lxterminal -e /home/username/Downloads/reiko_v0.2
Icon=/home/username/Downloads/reiko_v0.2.png
Type=Application
Categories=Utility
´´´
Fit your link to match terminal and username.
"""
import subprocess, os, math, sys
from datetime import datetime

os.system("clear")
print(datetime.now().strftime("%H:%M:%S reiko pkg intaller v0.2 at 10%")) #%Y-%m-%d

from PyQt6.QtCore import Qt, QUrl, pyqtSignal, QPointF, QRectF
from PyQt6.QtGui import (QColor, QDesktopServices, QPixmap, QIcon, QPainter, QPen, QPainterPath)
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QTableWidget, QTableWidgetItem,
    QVBoxLayout, QHBoxLayout, QWidget, QHeaderView, QAbstractItemView,
    QPushButton, QLabel,
)

APP_DIR = os.path.dirname(os.path.abspath(__file__))
ICON_PATH = os.path.join(APP_DIR, "reiko_v0.2.png")

def make_icon(path):
    """Draw a 48x48 PNG icon and save it to disk."""
    pix = QPixmap(48, 48)
    pix.fill(Qt.GlobalColor.transparent)
    p = QPainter(pix)
    p.setRenderHint(QPainter.RenderHint.Antialiasing)
    p.setPen(Qt.PenStyle.NoPen)
    #p.setBrush(QColor("#101010"))
    #p.drawRoundedRect(QRectF(2, 2, 44, 44), 8, 8)

    p.setBrush(QColor("#555555"))
    p.drawRect(QRectF(16, 8, 16, 3))
    p.drawRect(QRectF(29, 8, 3, 6))
    p.setBrush(QColor("#171cbb"))
    p.drawRect(QRectF(4, 14, 40, 26))
    p.setBrush(QColor("#4444cc"))
    p.drawRect(QRectF(4, 14, 40, 4))

    p.setBrush(QColor("#707070"))
    p.drawRect(QRectF(20, 26, 8, 4))
    p.setBrush(QColor("#555555"))
    #222222;stroke-width:0.5   4,27 43,27
    p.drawRect(QRectF(6, 40, 6, 4))
    p.drawRect(QRectF(36, 40, 6, 4))

    p.setBrush(QColor("#de393d"))
    p.drawRoundedRect(QRectF(6, 1, 16, 14), 3, 3)
    p.drawRect(QRectF(6, 8, 16, 18))
    p.setBrush(QColor("#d47274"))
    p.drawRect(QRectF(9, 5, 3, 15))
    p.drawRect(QRectF(15, 5, 3, 15))
    p.drawRect(QRectF(5, 24, 18, 3))
    p.setBrush(QColor("#c1c5c7"))
    p.drawRect(QRectF(12, 27, 4, 19))
    p.setBrush(QColor("#7f8c8d"))
    p.drawRect(QRectF(12, 44, 4, 42))

    p.setBrush(QColor("#8ae234"))
    p.drawRect(QRectF(40, 1, 2, 8))
    p.drawRect(QRectF(37, 4, 8, 2))
    p.setBrush(QColor("#ee3333"))
    p.drawRect(QRectF(37, 10, 8, 2))

    p.end()
    pix.save(path, "PNG")
    return pix

def make_star_pixmap(filled: bool, size: int = 16) -> QPixmap:
    pix = QPixmap(size, size)
    pix.fill(Qt.GlobalColor.transparent)

    path = QPainterPath()
    centre, outer, inner = size / 2, size * 0.47, size * 0.2
    for i in range(10):
        radius = outer if i % 2 == 0 else inner
        angle = math.pi / 2 + i * math.pi / 5
        x, y = centre + radius * math.cos(angle), centre - radius * math.sin(angle)
        path.moveTo(x, y) if i == 0 else path.lineTo(x, y)
    path.closeSubpath()

    colour = QColor("#f5a623") if filled else QColor("#666666")
    painter = QPainter(pix)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    painter.setPen(QPen(colour, 1))
    painter.setBrush(colour if filled else Qt.BrushStyle.NoBrush)
    painter.drawPath(path)
    painter.end()
    return pix

SOFTWARE = [
    ["desktop screenshot", "", "gnome-screenshot", "screenshot application for GNOME", "https://wiki.gnome.org/Apps/Attic/GnomeUtils"],
    ["desktop screenshot", "", "flameshot", "Powerful yet simple-to-use screenshot software", "https://flameshot.org/"],
    ["desktop magnifier", "1", "magnus", "Very simple screen magnifier", "https://github.com/stuartlangridge/magnus"],
    ["desktop accessories", "2", "kruler", "screen ruler", "https://apps.kde.org/kruler/"],
    ["desktop colour-picker", "2", "gnome-paint", "", ""],
    ["desktop colour-picker", "2", "gcolor3", "Simple GTK3 color selector and picker", "https://github.com/Hjdskes/gcolor3"],
    ["desktop colour-picker", "2", "gpick", "advanced GTK+ color picker", "http://www.gpick.org/"],
    ["desktop colour-picker", "3", "kcolorchooser", "color chooser and palette editor", "https://apps.kde.org/kcolorchooser"],
    ["picture browser", "4", "lximage-qt", "Image viewer for LXQt", "https://github.com/lxqt/lximage-qt"],
    ["picture browser", "4", "shotwell", "digital photo organizer", "https://wiki.gnome.org/Apps/Shotwell"],
    ["picture painting", "3", "gimp", "GNU Image Manipulation Program", "https://www.gimp.org/"],
    ["picture painting", "3", "krita", "pixel-based image manipulation program", "https://krita.org/"],
    ["picture painting", "", "kolourpaint", "simple image editor and drawing application", "https://apps.kde.org/kolourpaint/"],
    ["picture painting", "", "mtpaint", "painting program to create pixel art and manipulate digital photos", "https://mtpaint.sourceforge.net/"],
    ["picture painting svg", "8", "inkscape", "vector-based drawing program", "https://inkscape.org/"],
    ["3D editor", "", "blender", "Very fast and versatile 3D modeller/renderer", "https://www.blender.org/"],
    ["accessories QRcode", "5", "qtqr", "Qt frontend for QR code generator and decoder", "https://launchpad.net/qr-tools"],

    ["accessories", "", "nano", "small, friendly text editor inspired by Pico", "https://www.nano-editor.org/"],
    ["accessories", "", "gnome-calculator", "GNOME desktop calculator", "https://apps.gnome.org/Calculator/"],
    ["office", "5", "libreoffice-writer", "office productivity suite -- word processor", "http://www.libreoffice.org/"],
    ["office", "", "kiwix", "offline Wikipedia reader", "https://www.kiwix.org/"],
    ["science", "", "aqemu", "Qt5 front-end for QEMU and KVM", "https://github.com/tobimensch/aqemu"],
    ["science", "", "wine", "Windows API implementation - standard suite", "https://www.winehq.org/"],
    ["science", "", "q4wine", "Qt GUI for WINE", "https://web.archive.org/web/http://q4wine.brezblock.org.ua/"],

    ["development library", "", "make", "utility for directing compilation", "https://www.gnu.org/software/make/"],
    ["development library", "", "automake", "Tool for generating GNU Standards-compliant Makefiles", "https://www.gnu.org/software/automake/"],
    ["development editor", "5", "geany", "fast and lightweight IDE", "http://www.geany.org/"],
    ["development plugin", "5", "geany-plugins-common", "set of plugins for Geany (translations)", "http://plugins.geany.org/"],
    ["development editor", "4", "featherpad", "lightweight plain-text editor written in Qt", "https://github.com/tsujan/featherpad"],
    ["development", "5", "python3-full", "Default Python Interpreter with complete class library", "https://www.python.org/"],
    ["development library", "", "python3-pynput", "control and monitor input devices (Python 3)", "https://github.com/moses-palmer/pynput"],
    ["development library", "", "xdotool", "simulate (generate) X11 keyboard/mouse input events", "https://github.com/jordansissel/xdotool/"],
    ["development library", "", "python3-pyqt6", "Python bindings for Qt 6", "https://riverbankcomputing.com/software/pyqt/intro"],
    ["development library", "", "python3-webview", "Build GUI for your Python program with JavaScript, HTML, and CSS", "https://github.com/r0x0r/pywebview"],
    ["development library", "", "python3-wheel", "built-package format for Python", "https://github.com/pypa/wheel"],
    ["development library", "", "python3-kivy", "Kivy - Multimedia / Multitouch framework in Python 3", "https://kivy.org/"],
    ["development library", "", "python3-pystray", "ython library to create system tray icons ", "https://github.com/moses-palmer/pystray"],

    ["webserver", "3", "apache2", "Apache HTTP Server", "https://httpd.apache.org/"],
    ["development dictionary", "2", "zeal", "Simple offline API documentation browser", "https://zealdocs.org/"],
    ["development editor", "4", "kdevelop", "integrated development environment for C/C++ and other languages", "https://www.kdevelop.org/"],
    ["development plugin", "", "kdevelop-php", "PHP plugin for KDevelop", "https://www.kdevelop.org/"],
    ["development plugin", "5", "kdevelop-python", "Python 3 plugin for KDevelop", "https://www.kdevelop.org/"],
    ["development editor", "", "ghex", "GNOME Hex editor for files", "https://wiki.gnome.org/Apps/Ghex"],
    ["development editor", "", "gnome-builder", "IDE for GNOME", "https://apps.gnome.org/Builder/"],
    ["development library", "", "cmake", "cross-platform, open-source make system", "https://cmake.org/"],

    ["system visuals boot", "5", "grub-customizer", "GUI to configure GRUB2 and BURG", "https://launchpad.net/grub-customizer"],
    ["system visuals boot", "", "plymouth-themes", "boot animation, logger and I/O multiplexer - themes", "https://www.freedesktop.org/wiki/Software/Plymouth"],
    ["system visuals", "", "adwaita-icon-theme","", "https://gitlab.gnome.org/GNOME/adwaita-icon-theme"],
    ["system visuals", "", "adwaita-icon-theme-legacy","", "https://gitlab.gnome.org/GNOME/adwaita-icon-theme"],
    ["system visuals", "", "gnome-colors", "set of GNOME icon themes", "https://code.google.com/p/gnome-colors/"],
    ["system visuals", "", "gnome-extra-icons", "Optional GNOME icons - /usr/share/pixmaps", "http://art.gnome.org/"],
    ["system visuals", "", "gnome-icon-theme", "This package contains the default icon theme used by the GNOME", ""],
    ["system visuals", "", "qt5ct", "Qt5 Configuration Utility", "https://sourceforge.net/projects/qt5ct/"],
    ["system visuals", "", "qt6ct", "Qt6 Configuration Tool", "https://github.com/ilya-fedin/qt6ct"],
    ["system visuals", "", "darkcold-gtk-theme", "dark GTK2/GTK3/Metacity theme", "https://github.com/originalseed/darkcold"],
    ["system visuals", "", "gnome-themes-extra", "Adwaita GTK 2 theme — engine", "https://packages.fedoraproject.org/pkgs/gnome-themes-extra/gnome-themes-extra/"],

    ["administration", "5", "lxterminal", "LXDE terminal emulator", "https://www.lxde.org/"],
    ["administration", "", "xfce4-taskmanager", "process manager for the Xfce4 Desktop Environment", "https://docs.xfce.org/apps/xfce4-taskmanager/start"],
    ["administration", "", "xfce4-terminal", "Xfce terminal emulator", "https://docs.xfce.org/apps/terminal/start"],
    ["administration software", "", "synaptic", "Graphical package manager", "https://github.com/mvo5/synaptic/wiki"],
    ["administration", "", "gnome-terminal", "GNOME terminal emulator application", "https://wiki.gnome.org/Apps/Terminal"],
    ["administration", "", "gnome-system-monitor", "Process viewer and system resource monitor for GNOME", "https://apps.gnome.org/SystemMonitor/"],
    ["filemanager", "", "pcmanfm", "extremely fast and lightweight file manager", "https://github.com/lxde/pcmanfm"],
    ["filemanager", "", "thunar", "File Manager for Xfce", "https://docs.xfce.org/xfce/thunar/start"],
    ["filemanager", "", "nemo", "file manager and graphical shell for Cinnamon", "http://www.github.com/linuxmint/nemo/"],
    ["utility archive", "", "p7zip-full", "transitional package", "https://7-zip.org/"],
    ["utility archive", "", "lxqt-archiver", "Archiv Manager for LXQt", "https://github.com/lxqt/lxqt-archiver"],
    ["file search", "", "fsearch", "Fast graphical file search utility", "https://cboxdoerfer.github.io/fsearch/"],
    ["file search", "", "catfish", "File searching tool which is configurable via the command line", "https://docs.xfce.org/apps/catfish/start"],
    ["file management", "", "k4dirstat", "graphical disk usage display with cleanup facilities", "https://github.com/jeromerobert/k4dirstat"],
    ["file management", "", "baobab", "GNOME disk usage analyzer", "https://apps.gnome.org/Baobab/"],
    ["utility usb", "5", "balena-etcher", "Flash OS images to SD cards and USB drives", "https://github.com/balena-io/etcher"],
    ["utility cd", "5", "xfburn", "CD-burner application for Xfce Desktop Environment", "https://docs.xfce.org/apps/xfburn/start"],
    ["utility disk", "5", "gparted", "GNOME partition editor", "https://gparted.org/"],
    ["utility disk library", "5", "gpart", "Guess PC disk partition table, find lost partitions", "https://github.com/baruch/gpart"],
    ["system cleaner", "4", "bleachbit", "delete unnecessary files from the system", "https://www.bleachbit.org/"],
    ["desktop", "5", "caffeine", "prevent the desktop becoming idle in full-screen mode", "https://launchpad.net/caffeine"],
    ["desktop", "2", "conky-std", "highly configurable system monitor (default version)", "https://github.com/brndnmtthws/conky"],

    ["audioplayer", "5", "lxmusic", "LXDE music player", "http://www.lxde.org/"],
    ["audioplayer", "", "audacious", "small and fast audio player which supports lots of formats", "https://www.audacious-media-player.org/"],
    ["audio", "4", "mixxx", "Digital Disc Jockey Interface", "https://www.mixxx.org/"],
    ["audio editor", "5", "audacity", "fast, cross-platform audio editor", "https://www.audacityteam.org/"],
    ["audio editor", "1", "mp3splt-gtk", "split MP3, Ogg Vorbis, or FLAC files without re-encoding", "http://mp3splt.sourceforge.net/"],
    ["audio creator", "", "lmms", "Linux Multimedia Studio", "https://lmms.io/"],
    ["audio creator drums", "", "hydrogen", "advanced drum machine/step sequencer", "http://www.hydrogen-music.org/"],
    ["audio creator guitar", "5", "tuxguitar", "Multitrack guitar tablature editor and player", "https://www.tuxguitar.app"],
    ["audio creator piano", "4", "muse", "Qt-based audio/MIDI sequencer", "https://muse-sequencer.github.io/"],
    ["audio creator tool", "3", "qjackctl", "User interface for controlling the JACK sound server", "https://qjackctl.sourceforge.io/"],
    ["audio creator tool", "3", "rakarrack", "Simple and easy guitar effects processor for GNU/Linux", "http://rakarrack.sourceforge.net/"],
    ["audio creator tool", "3", "guitarix", "Rock guitar amplifier for JACK", "https://guitarix.org/"],
    ["audio library", "", "lame", "MP3 encoding library (frontend)", "https://lame.sourceforge.io/"],

    ["mediaplayer", "5", "vlc", "multimedia player and streamer", "https://www.videolan.org/vlc/"],
    ["mediaplayer", "5", "totem", "Simple media player for the GNOME desktop based on GStreamer", "https://wiki.gnome.org/Apps/Videos"],
    ["mediaplayer", "5", "celluloid", "simple GTK+ frontend for mpv", "https://github.com/celluloid-player/celluloid"],
    ["mediaplayer", "", "mplayer-gui", "movie player for Unix-like systems (GUI variant)", "https://mplayerhq.hu/"],
    ["mediaplayer", "", "kmplayer", "media player for KDE", "https://kmplayer.kde.org/"],
    ["mediaplayer", "", "mpv", "video player based on MPlayer/mplayer2", "https://mpv.io/"],
    ["multimedia", "3", "mediainfo-gui", "graphical utility for reading information from audio/video files", "https://mediaarea.net/MediaInfo"],
    ["multimedia library", "", "ffmpeg", "Tools for transcoding, streaming and playing of multimedia files", "https://ffmpeg.org/"],
    ["multimedia converter", "", "handbrake", "versatile DVD ripper and video transcoder (GTK+ GUI)", "https://handbrake.fr/"],
    ["multimedia recorder", "", "obs-studio", "recorder and streamer for live video content", "https://obsproject.com"],
    ["multimedia recorder", "", "kazam", "screencast and screenshot application created with design in mind", "https://launchpad.net/kazam"],
    ["multimedia recorder", "5", "simplescreenrecorder", "Feature-rich screen recorder for X11 and OpenGL", "https://www.maartenbaert.be/simplescreenrecorder/"],
    ["multimedia editor", "", "gnome-video-trimmer", "Simple GUI application for lossless cutting of video files", "https://apps.gnome.org/VideoTrimmer/"],
    ["multimedia editor", "5", "kdenlive", "non-linear video editor", "https://kdenlive.org/"],
    ["multimedia editor", "", "winff", "graphical video and audio batch converter using ffmpeg or avconv", "https://github.com/WinFF/winff"],
    ["multimedia editor", "", "pitivi", "non-linear audio/video editor using GStreamer", "https://www.pitivi.org/"],

    ["network browser", "5", "firefox", "The Mozilla Firefox web browser", "https://github.com/mozilla-firefox/firefox"],
    ["network email", "", "thunderbird", "mail/news client with RSS, chat and integrated spam filter support", "https://www.thunderbird.net/"],
    ["network security", "5", "gufw", "graphical user interface for ufw", "https://costales.github.io/projects/gufw/"],
    ["network", "5", "gnome-maps", "map application for GNOME", "https://apps.gnome.org/Maps/"],
    ["network browser", "4", "epiphany-browser", "Intuitive GNOME web browser", "https://apps.gnome.org/Epiphany/"],
    ["network email", "", "claws-mail", "Fast, lightweight and user-friendly GTK based email client", "https://www.claws-mail.org/"],
    ["network tv", "", "freetuxtv", "Internet television and radio player", "https://github.com/freetuxtv/freetuxtv"],
    ["network torrents", "", "transmission", "lightweight BitTorrent client", "https://transmissionbt.com/"],
    ["network download", "3", "webhttrack", "Copy websites to your computer, httrack with a Web interface", "https://www.httrack.com/"],

    ["games cardgame", "2", "aisleriot", "GNOME solitaire card game collection", "https://wiki.gnome.org/Apps/Aisleriot"],
    ["games boardgame", "3", "gnome-mahjongg", "classic Eastern tile game for GNOME", "https://wiki.gnome.org/Apps/Mahjongg"],
    ["games boardgame", "", "gnome-chess", "simple chess game", "https://wiki.gnome.org/Apps/Chess"],
    ["games boardgame", "", "pychess", "Fully featured, nice looking, easy to use Chess Client", "http://www.pychess.org/"],
    ["games 2D", "2", "chromium-bsu", "fast paced, arcade-style, scrolling space shooter", "http://chromium-bsu.sourceforge.net/"],
    ["games 3D FPS", "2", "woof-doom", "continuation of the Boom/MBF bloodline of Doom source ports", "https://github.com/fabiangreffrath/woof"],
    ["games 3D FPS", "3", "sauerbraten", "3D first-person shooter game", "http://sauerbraten.org/"],
    ["games 3D FPS", "5", "openarena", "fast-paced 3D first-person shooter", "https://openarena.ws/"],
    ["games 3D FPS", "5", "alien-arena", "Standalone 3D first person online deathmatch shooter", "https://alienarena.org/"],
    ["games 3D FPS", "5", "nexuiz", "Fast-paced 3D first-person shooter", "https://www.alientrap.com/games/nexuiz/"]
]

INSTALLED_TEXT, NOT_INSTALLED_TEXT, INSTALL_TEXT, REMOVE_TEXT = "installed", "available", "install", "remove"
INSTALLED_COLOR, NOT_INSTALLED_COLOR, INSTALL_COLOR, REMOVE_COLOR = "#86be43", "#3ba5b3", "#be6cc4", "#c86466"

STYLESHEET = """
            QMainWindow, QWidget#central {
                background-color: #0D0F11;
            }
            QTableWidget {
                background-color: #10151A;
                color: #f8f8f8;
                border: none;
                gridline-color: #10151A;
                selection-background-color: #3B1E40;
                /*selection-color: #ffffff;#3a1e3c#1C3B51#001F3E#054634*/
                outline: 0;
                border-bottom: 1px solid #004d66;
            }
            QTableWidget::item {
                padding: 4px;
                border: none;
            }
            QHeaderView::section {
                background-color: #0D0F11;
                color: #e4e4e4;
                border: none;
                border-bottom: 1px solid #004d66;
                padding: 4px;
                font-weight: normal;
            }
            QTableCornerButton::section {
                background-color: #10151A;
                border: none;
            }
            QLabel {
                color: #e4e4e4;
            }
            QPushButton {
                color: #eeeeee;
                padding: 3px 6px;
                margin: 1px 2px 1px 2px;
                background-color: #184b25;
                border-style: outset;
                border: 1px solid #6bb37c;
                border-radius: 2px;
            }
            QPushButton:hover {
                /*background-color: #27422e;
                border: 1px solid #3fa2f6;*/
            }
            QPushButton:pressed {
                margin: 2px 2px 0px 2px;
            }
            QPushButton:disabled {
                background-color: #0D0F11;
                color: #0D0F11;
                border: 1px solid #0D0F11;
            }
            QScrollBar:vertical {
                background: #0D0F11;
                width: 18px;
                margin: 0px;
                border: none;
            }
            QScrollBar::handle:vertical {
                background: #242424;
                min-height: 30px;
                margin: 0px;
                border: none;
            }
            QScrollBar::handle:vertical:hover {
                background: #64001F;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
                border: none;
                background: none;
            }
            QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
                background: #101010;
            }
"""

def apt_has_candidate(package_name):
    """Return True if apt reports an installable candidate for the package."""
    result = subprocess.run(
        ["apt-cache", "policy", package_name],
        capture_output=True, text=True,
    )
    for line in result.stdout.splitlines():
        if line.strip().startswith("Candidate:") and "(none)" not in line:
            return True
    return False


# Remove unavailable packages from the array
list_available, perc, n = "", 20, 0
for index in reversed(range(len(SOFTWARE))):
    name = SOFTWARE[index][2]
    #if not is_installed(name) or _apt_has_candidate:
    if not apt_has_candidate(name):
        SOFTWARE.pop(index)
    else:
        list_available += f"{name} "
        n = 0 if n > 21 else n + 1
        if n == 0:
            os.system("clear")
            print(datetime.now().strftime(f"%H:%M:%S reiko pkg intaller v0.2 is loading {perc}%"))
            perc += 10
#os.system("clear")
#print(datetime.now().strftime(f"%H:%M:%S reiko pkg intaller v0.2\n{list_available}\nloadind 60%..."))


def is_installed(package_name):
    """Return True if dpkg reports the package as installed."""
    try:
        result = subprocess.run(
            ["dpkg-query", "-W", "-f=${Status}", package_name],
            capture_output=True, text=True,
        )
    except FileNotFoundError:
        return False  # dpkg-query not available (non-Debian system)
    return result.returncode == 0 and "install ok installed" in result.stdout


class PackageTable(QTableWidget):
    """Table that emits toggle_requested when Enter or Space is pressed."""
    toggle_requested = pyqtSignal(int)

    def keyPressEvent(self, event):
        if event.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter, Qt.Key.Key_Space):
            row = self.currentRow()
            if row >= 0:
                self.toggle_requested.emit(row)
            event.accept()
            return
        super().keyPressEvent(event)


class Reiko(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("reiko")
        self.resize(736, 500)
        self.setStyleSheet(STYLESHEET)

        # state on disk
        self.installed = {e[2]:
            is_installed(e[2]) for e in SOFTWARE}
        self.wanted = dict(self.installed)

        top = QLabel()
        top.setFixedHeight(32)

        central = QWidget()
        central.setObjectName("central")
        self.setCentralWidget(central)

        layout = QVBoxLayout(central)
        layout.setContentsMargins(0, 0, 0, 0)

        self.table = PackageTable()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(["rating", "state", "title", "category", "description", "homepage"])
        self.table.horizontalHeader().setVisible(True)
        self.table.verticalHeader().setVisible(False)
        self.table.setShowGrid(False)
        self.table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.table.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.table.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)

        #table.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeMode.Fixed)
        #table.setColumnWidth(1, max_stars * 18 + 12)

        header = self.table.horizontalHeader()
        header.setDefaultAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
        self.table.horizontalHeaderItem(0).setTextAlignment(Qt.AlignmentFlag.AlignCenter | Qt.AlignmentFlag.AlignVCenter)
        self.table.horizontalHeaderItem(1).setTextAlignment(Qt.AlignmentFlag.AlignCenter | Qt.AlignmentFlag.AlignVCenter)
        header.setStretchLastSection(True)
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)
        header.resizeSection(0, 82)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Fixed)
        header.resizeSection(1, 82)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(4, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(5, QHeaderView.ResizeMode.Stretch)

        self.table.toggle_requested.connect(self.toggle_row)
        self.table.itemDoubleClicked.connect(lambda item: self.toggle_row(item.row()))
        self.table.cellClicked.connect(self.onClick)

        bottom = QHBoxLayout()
        bottom.setContentsMargins(15, 1, 17, 8)

        self.counter_label = QLabel()

        self.apply_button = QPushButton("Apply changes")
        self.apply_button.setFixedHeight(28)
        self.apply_button.clicked.connect(self.apply_changes)

        bottom.addWidget(self.counter_label)
        bottom.addStretch()
        bottom.addWidget(self.apply_button)

        layout.addWidget(self.table)
        layout.addLayout(bottom)

        self.fill_table()
        self.table.setFocus()
        self.table.setCurrentCell(0, 1)


    def fill_table(self):
        self.table.blockSignals(True)
        self.table.setRowCount(len(SOFTWARE))
        for row, entry in enumerate(SOFTWARE):
            # Column 1: a row of star pixmaps
            stars = QWidget()
            layout = QHBoxLayout(stars)
            layout.setContentsMargins(4, 0, 0, 0)
            layout.setSpacing(2)
            for i in range(5):
                star = QLabel()
                if entry[1] == "":
                    entry[1] = "0"
                star.setPixmap(make_star_pixmap(True) if i < int(entry[1]) else make_star_pixmap(False))
                layout.addWidget(star)
            layout.addStretch()
            self.table.setCellWidget(row, 0, stars)


            state_item = QTableWidgetItem()
            state_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            state_item.setFlags(Qt.ItemFlag.ItemIsEnabled | Qt.ItemFlag.ItemIsSelectable)
            self.table.setItem(row, 1, state_item)

            name_item = QTableWidgetItem(entry[2])
            name_item.setFlags(Qt.ItemFlag.ItemIsEnabled | Qt.ItemFlag.ItemIsSelectable)
            name_item.setForeground(QColor("#f8f8f8"))
            self.table.setItem(row, 2, name_item)

            category_item = QTableWidgetItem(entry[0])
            category_item.setFlags(Qt.ItemFlag.ItemIsEnabled | Qt.ItemFlag.ItemIsSelectable)
            category_color = "#f0f0f0" #"#da8687" if entry[0][:4] == "game" else "#dccb30" if entry[0][:4] == "syst" or entry[0][:4] == "admi" or entry[0][:4] == "file" or entry[0][:4] == "util" else "#fecd00" if entry[0][:4] == "pict" or entry[0][:4] == "3D e" else "#969697" if entry[0][:4] == "offi" else "#f80c12" if entry[0][:4] == "scie" else "#ee1100" if entry[0][:4] == "deve" else "#ff3311" if entry[0][:4] == "audi" else "#ff4422" if entry[0][:4] == "mult" else "#ff6644" if entry[0][:4] == "netw" else "#ff9933" #if entry[0][:4] == "game"
            category_item.setForeground(QColor(category_color)) #e6944c
            self.table.setItem(row, 3, category_item)
            """const rainbowHexColors = [
              '#', '#', '#', '#',
              '#', '#', '#feae2d', '#ccbb33',
              '#d0c310', '#aacc22', '#69d025', '#22ccaa',
              '#12bdb9', '#11aabb', '#4444dd', '#3311bb',
              '#3b0cbd', '#442299',
            ];
            """
            desc_item = QTableWidgetItem(entry[3])
            desc_item.setFlags(Qt.ItemFlag.ItemIsEnabled | Qt.ItemFlag.ItemIsSelectable)
            desc_item.setForeground(QColor(category_color))
            self.table.setItem(row, 4, desc_item)
            
            link_item = QTableWidgetItem(entry[4])
            link_item.setForeground(QColor("#19b9ed"))
            link_item.setData(Qt.ItemDataRole.UserRole, entry[4])
            self.table.setItem(row, 5, link_item)

        self.table.blockSignals(False)
        for row in range(len(SOFTWARE)):
            self.refresh_row(row)
        self.update_summary()


    def onClick(self, row, col):
        item = self.table.item(row, col)
        if item is not None:
            url = item.data(Qt.ItemDataRole.UserRole)
            if url:
                QDesktopServices.openUrl(QUrl(url))

    def refresh_row(self, row):
        """Update the state cell from the installed and wanted states."""
        pkg = SOFTWARE[row][2]
        installed, wanted = self.installed[pkg], self.wanted[pkg]

        if installed == wanted:
            text = INSTALLED_TEXT if installed else NOT_INSTALLED_TEXT
            color = INSTALLED_COLOR if installed else NOT_INSTALLED_COLOR
        elif wanted:
            text, color = INSTALL_TEXT, INSTALL_COLOR
        else:
            text, color = REMOVE_TEXT, REMOVE_COLOR

        state_item = self.table.item(row, 1)
        state_item.setText(text)
        state_item.setForeground(QColor(color))

    def toggle_row(self, row):
        pkg = SOFTWARE[row][2]
        self.wanted[pkg] = not self.wanted[pkg]
        self.refresh_row(row)
        self.update_summary()

    def update_summary(self):
        to_install = [p for p in self.wanted if self.wanted[p] and not self.installed[p]]
        to_remove = [p for p in self.wanted if not self.wanted[p] and self.installed[p]]

        if to_install or to_remove:
            #self.counter_label.setText(f"install: {len(to_install)}, remove: {len(to_remove)}")
            self.counter_label.setTextFormat(Qt.TextFormat.RichText)
            self.counter_label.setText(
                f"install: <span style='color:{INSTALLED_COLOR}; font-weight:bold;'>{len(to_install)}</span>, "
                f"remove: <span style='color:{REMOVE_COLOR}; font-weight:bold;'>{len(to_remove)}</span>"
            )
        else:
            self.counter_label.setText("")
        self.apply_button.setEnabled(bool(to_install or to_remove))


    def apply_changes(self):
        to_install = [p for p in self.wanted if self.wanted[p] and not self.installed[p]]
        to_remove = [p for p in self.wanted if not self.wanted[p] and self.installed[p]]
        if not to_install and not to_remove:
            return
        print(f"installing: {to_install}, removing: {to_remove}")
        # pkexec shows a graphical password prompt; sudo needs a terminal
        try:
            if to_install:
                subprocess.run(["sudo", "apt-get", "install", *to_install, "-y"], check=True)
            if to_remove:
                subprocess.run(["sudo", "apt-get", "remove", "-y", *to_remove], check=True)
        except (subprocess.CalledProcessError, FileNotFoundError) as error:
            print(error)
        else:
            print("The setup process has finished")

        # Re-check the real state of every package, whether apt succeeded or not
        current_row = max(self.table.currentRow(), 2)
        for entry in SOFTWARE:
            pkg = entry[2]
            self.installed[pkg] = is_installed(pkg)
            self.wanted[pkg] = self.installed[pkg]

        self.fill_table()
        self.table.setCurrentCell(current_row, 1)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setApplicationName("reiko")
    app.setDesktopFileName("reiko")
    if not os.path.exists(ICON_PATH):
        make_icon(ICON_PATH)
    app.setWindowIcon(QIcon(ICON_PATH))

    window = Reiko()
    window.show()
    print(datetime.now().strftime(
        "\nRemoval of systemapps can cause damage to your operating system,\n"
        "so remove manually installed packages only.\n"
        "Note: A removal does not include all files and folders.\n"
        "Complete lists of installed files can be found at pkgs.org\nready"
    ))
    sys.exit(app.exec())

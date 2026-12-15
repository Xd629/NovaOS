import QtQuick 2.0;
import calamares.slideshow 1.0;
Presentation {
    id: presentation
    Rectangle { anchors.fill: parent; color: "#10121e"; z: -1 }
    Timer { interval: 7000; running: presentation.activatedInCalamares; repeat: true; onTriggered: presentation.goToNextSlide() }
    component Caption: Column {
        property string title; property string sub
        anchors.horizontalCenter: parent.horizontalCenter; anchors.bottom: parent.bottom; anchors.bottomMargin: 24; spacing: 6
        Text { anchors.horizontalCenter: parent.horizontalCenter; text: title; color: "white"; font.pixelSize: 24; font.bold: true }
        Text { anchors.horizontalCenter: parent.horizontalCenter; text: sub; color: "#b8c0e0"; font.pixelSize: 15 }
    }
    Slide { Image { anchors.centerIn: parent; anchors.verticalCenterOffset: -30; source: "welcome.png"; width: 760; fillMode: Image.PreserveAspectFit }
            Caption { title: "Instalujemy NovaOS 🚀"; sub: "To potrwa kilka minut. Możesz w tym czasie korzystać z komputera." } }
    Slide { Image { anchors.centerIn: parent; anchors.verticalCenterOffset: -30; source: "logo.png"; width: 180; fillMode: Image.PreserveAspectFit }
            Caption { title: "Nova Aplikacje"; sub: "Spotify, YouTube, Netflix, Discord, Roblox i Steam – jednym kliknięciem." } }
    Slide { Image { anchors.centerIn: parent; anchors.verticalCenterOffset: -30; source: "logo.png"; width: 180; fillMode: Image.PreserveAspectFit }
            Caption { title: "Gry na NovaOS 🎮"; sub: "Masz kartę NVIDIA? Po instalacji NovaOS sam zaproponuje sterowniki." } }
    Slide { Image { anchors.centerIn: parent; anchors.verticalCenterOffset: -30; source: "logo.png"; width: 180; fillMode: Image.PreserveAspectFit }
            Caption { title: "Nova Update"; sub: "Nowe wersje przychodzą same – dostaniesz powiadomienie i klikasz „Aktualizuj”." } }
    Slide { Image { anchors.centerIn: parent; anchors.verticalCenterOffset: -30; source: "logo.png"; width: 180; fillMode: Image.PreserveAspectFit }
            Caption { title: "Prawie gotowe – weź sobie przekąskę 🍕"; sub: "Po instalacji wyjmij pendrive i uruchom komputer ponownie." } }
    function onActivate() { presentation.currentSlide = 0; }
    function onLeave() {}
}

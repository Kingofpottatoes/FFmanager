            // >>> firefox manager >>>
            Component{
                id:ffmanagerComponent
                Item {
                    implicitWidth: ffmanagerLoader.item ? ffmanagerLoader.item.implicitWidth : 840
                    implicitHeight: ffmanagerLoader.item ? ffmanagerLoader.item.implicitHeight : 480

                    Loader {
                        id: ffmanagerLoader

                        anchors.fill: parent
                        source: Qt.resolvedUrl("FFmanagerTab.qml")
                    }

                    StyledText {
                        anchors.centerIn: parent
                        visible: ffmanagerLoader.status === Loader.Error
                        text: Tr.tr("Firefox manager failed to load. Re-run the Firefox manager installer.")
                    }
                }
            }
            // <<< firefox manager <<<

APP_STYLESHEET = """
QMainWindow {
    background-color: #f2ede1;
    color: #151820;
}

QLabel {
    color: #273041;
    font-size: 12px;
    font-family: "Bahnschrift";
}

QPushButton {
    background: #283f69;
    color: #f5f6fa;
    border: none;
    border-radius: 10px;
    padding: 9px 15px;
    font-weight: 700;
    font-family: "Bahnschrift";
}

QPushButton:hover {
    background: #1d3157;
}

#headerTitle {
    color: #151820;
    font-size: 27px;
    font-weight: 700;
    font-family: "Trebuchet MS";
}

#headerSubtitle {
    font-size: 14px;
    color: #52627b;
}

#timeLabel {
    color: #20304f;
    font-family: "Cascadia Mono";
    font-size: 13px;
    font-weight: 600;
    background: #e6decb;
    border: 1px solid #d0c4a8;
    border-radius: 8px;
    padding: 7px 10px;
}

#sidePanel {
    background: #f6f1e7;
    border: 1px solid #dacfb6;
    border-radius: 14px;
}

#sectionLabel {
    color: #5f4f2d;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1px;
    text-transform: uppercase;
}

#statusCard,
#vectorCard,
#orientationCard {
    background: #fbf8f2;
    border: 1px solid #d8ccb3;
    border-radius: 12px;
}

#statusCardTitle,
#vectorTitle {
    color: #6f6247;
    font-size: 11px;
    letter-spacing: 0.7px;
    text-transform: uppercase;
}

#statusCardValue {
    color: #1f2b42;
    font-size: 18px;
    font-weight: 700;
    font-family: "Cascadia Mono";
}

#vectorMagnitude {
    color: #7a6b4d;
    font-size: 11px;
}

QProgressBar {
    border: 1px solid #d4c7a9;
    border-radius: 5px;
    background: #ece4d3;
    height: 11px;
}

QProgressBar::chunk {
    border-radius: 4px;
    background: qlineargradient(
        x1: 0, y1: 0, x2: 1, y2: 0,
        stop: 0 #f08a5d,
        stop: 1 #b83b5e
    );
}
"""

// Is There Anybody Out There? — PrismCenter Centered Spectrum Ring Lockscreen
// Built for Omarchy Lockscreen Explorer (io.github.sirjul1337.lock-explorer).
// Deep Charcoal (#111216) backdrop with a clean centered Off-White Wall Brick
// (#e2e4ec / #f5f6fa) clock framed by a thin multi-stop Dark Side Prism ring
// (Red -> Amber -> Green -> Cyan -> Indigo -> Pink).
// Edit here or with:
//   omarchy-shell lock editDesign my-prismcenter
import QtQuick
import QtQuick.Effects
import Quickshell
import qs.Commons
import "../plugins/io.github.sirjul1337.lock-explorer/designs"

DesignBase {
  id: lock
  inputItem: field.input
  chromeRadius: 8

  // Is There Anybody Out There? Palette
  readonly property color deepCharcoal: "#111216"
  readonly property color darkVoid: "#090a0d"
  readonly property color heavySlate: "#1d2029"
  readonly property color indigoShadow: "#2c2740"
  readonly property color mortarGray: "#7d8291"
  readonly property color wallBrick: "#e2e4ec"
  readonly property color chalkWhite: "#f5f6fa"

  readonly property color prismRed: "#ff3b5c"
  readonly property color prismAmber: "#ffb830"
  readonly property color prismGreen: "#38d97c"
  readonly property color prismCyan: "#00d2ff"
  readonly property color prismIndigo: "#6e56ff"
  readonly property color prismPink: "#e040fb"
  readonly property color errorCoral: "#ff5c77"

  readonly property string displayFont: {
    var fams = Qt.fontFamilies()
    var preferred = ["Commissioner", "Adwaita Sans", "Noto Sans", "Liberation Sans"]
    for (var i = 0; i < preferred.length; i++) {
      if (fams.indexOf(preferred[i]) !== -1) return preferred[i]
    }
    return "sans-serif"
  }

  readonly property string monoFont: {
    var fams = Qt.fontFamilies()
    var preferred = ["JetBrainsMono Nerd Font", "Adwaita Mono", "Liberation Mono", "DejaVu Sans Mono"]
    for (var i = 0; i < preferred.length; i++) {
      if (fams.indexOf(preferred[i]) !== -1) return preferred[i]
    }
    return "monospace"
  }

  property bool useImperial: true

  function parseWeatherUnit(jsonText) {
    try {
      var cfg = JSON.parse(jsonText)
      if (cfg && Array.isArray(cfg.plugins)) {
        for (var i = 0; i < cfg.plugins.length; i++) {
          var p = cfg.plugins[i]
          if (p && p.id === "io.github.sirjul1337.lock-explorer" && typeof p.weatherUnit === "string") {
            var pu = p.weatherUnit.toLowerCase()
            if (pu === "metric" || pu === "c") return false
            if (pu === "imperial" || pu === "f") return true
          }
        }
      }
      var layout = cfg && cfg.bar && cfg.bar.layout
      if (layout && typeof layout === "object") {
        var zones = Object.keys(layout)
        for (var z = 0; z < zones.length; z++) {
          var list = layout[zones[z]]
          if (!Array.isArray(list)) continue
          for (var j = 0; j < list.length; j++) {
            var entry = list[j]
            if (entry && entry.id === "omarchy.weather" && typeof entry.unit === "string") {
              var u = entry.unit.toLowerCase()
              if (u === "metric") return false
              if (u === "imperial") return true
            }
          }
        }
      }
    } catch (e) {}
    return true
  }

  CappedFile {
    path: Quickshell.env("HOME") + "/.config/omarchy/shell.json"
    maxBytes: 65536
    onLoaded: lock.useImperial = lock.parseWeatherUnit(text())
  }

  LiveWeather {
    id: weather
    lock: lock
  }

  readonly property string weatherTemp: weather.current
    ? (lock.useImperial ? weather.current.temp_F + "°F" : weather.current.temp_C + "°C")
    : ""
  readonly property string weatherDisplay: weatherTemp.length > 0
    ? (weather.condition.length > 0 ? weatherTemp + "  •  " + weather.condition.toUpperCase() : weatherTemp)
    : ""

  readonly property bool activeInput: lock.authenticatingPassword || lock.passwordText.length > 0

  // 1. Deep Charcoal (#111216) Backdrop with Subtle Radial Vignette
  Rectangle {
    anchors.fill: parent
    gradient: Gradient {
      GradientStop { position: 0.0; color: "#15171e" }
      GradientStop { position: 0.55; color: lock.deepCharcoal }
      GradientStop { position: 1.0; color: lock.darkVoid }
    }
  }

  MouseArea {
    anchors.fill: parent
    hoverEnabled: true
    onClicked: { lock.wakeRequested(); lock.forcePasswordFocus() }
    onPositionChanged: lock.wakeRequested()
  }

  // 2. Centered Multi-Stop Prism Spectrum Ring & Clean Clock
  Item {
    id: prismCluster
    visible: !lock.hideTime
    anchors.horizontalCenter: parent.horizontalCenter
    anchors.bottom: authStack.top
    anchors.bottomMargin: Math.round(Math.max(30, Math.min(60, lock.height * 0.046)))
    width: Math.max(clockCol.implicitWidth + 220, 540)
    height: Math.max(clockCol.implicitHeight + 184, 460)

    Canvas {
      id: prismRingCanvas
      anchors.fill: parent
      onPaint: {
        var ctx = getContext("2d")
        ctx.clearRect(0, 0, width, height)
        var cx = width / 2
        var cy = height / 2
        var rOuter = Math.min(width, height) * 0.47
        var rInner = rOuter - 15

        // Subtle heavy slate outer guide ring
        ctx.strokeStyle = "rgba(29, 32, 41, 0.85)"
        ctx.lineWidth = 1.2
        ctx.beginPath()
        ctx.arc(cx, cy, rOuter + 7, 0, Math.PI * 2)
        ctx.stroke()

        // Inner dashed refraction ring
        ctx.save()
        ctx.strokeStyle = "rgba(125, 130, 145, 0.25)"
        ctx.setLineDash([4, 9])
        ctx.lineWidth = 1.0
        ctx.beginPath()
        ctx.arc(cx, cy, rInner, 0, Math.PI * 2)
        ctx.stroke()
        ctx.restore()

        // 6-stop multi-color Dark Side Prism Spectrum Ring
        var stops = [
          "#ff3b5c",
          "#ffb830",
          "#38d97c",
          "#00d2ff",
          "#6e56ff",
          "#e040fb"
        ]
        var seg = (Math.PI * 2) / stops.length
        var gap = 0.055
        for (var i = 0; i < stops.length; i++) {
          var a0 = -Math.PI * 0.5 + i * seg + gap
          var a1 = -Math.PI * 0.5 + (i + 1) * seg - gap
          ctx.strokeStyle = stops[i]
          ctx.lineWidth = 2.2
          ctx.lineCap = "round"
          ctx.beginPath()
          ctx.arc(cx, cy, rOuter, a0, a1)
          ctx.stroke()
        }

        // Faint geometric prism apex triangle watermark behind the clock
        var rTri = rInner * 0.84
        ctx.strokeStyle = "rgba(226, 228, 236, 0.07)"
        ctx.lineWidth = 1.4
        ctx.beginPath()
        ctx.moveTo(cx, cy - rTri * 0.92)
        ctx.lineTo(cx - rTri * 0.88, cy + rTri * 0.62)
        ctx.lineTo(cx + rTri * 0.88, cy + rTri * 0.62)
        ctx.closePath()
        ctx.stroke()
      }
      onWidthChanged: requestPaint()
      onHeightChanged: requestPaint()
    }

    Column {
      id: clockCol
      anchors.centerIn: parent
      spacing: 10

      // Theme eyebrow
      Text {
        anchors.horizontalCenter: parent.horizontalCenter
        text: "IS THERE ANYBODY OUT THERE?"
        textFormat: Text.PlainText
        color: lock.mortarGray
        font.family: lock.monoFont
        font.pixelSize: Math.round(Style.font.baseSize * 0.72)
        font.weight: Font.Medium
        font.letterSpacing: 3.6
      }

      // Clean Centered Clock
      Row {
        anchors.horizontalCenter: parent.horizontalCenter
        spacing: 6

        Text {
          text: lock.clock("HH")
          textFormat: Text.PlainText
          color: lock.chalkWhite
          font.family: lock.displayFont
          font.pixelSize: Math.round(Style.font.baseSize * 7.6)
          font.weight: Font.Light
          font.letterSpacing: 4
        }

        Text {
          text: ":"
          textFormat: Text.PlainText
          color: lock.prismCyan
          font.family: lock.displayFont
          font.pixelSize: Math.round(Style.font.baseSize * 6.4)
          font.weight: Font.Light
          anchors.verticalCenter: parent.verticalCenter
          anchors.verticalCenterOffset: -6
        }

        Text {
          text: lock.clock("mm")
          textFormat: Text.PlainText
          color: lock.wallBrick
          font.family: lock.displayFont
          font.pixelSize: Math.round(Style.font.baseSize * 7.6)
          font.weight: Font.Light
          font.letterSpacing: 4
        }
      }

      // 6-Stop Prism Spectrum Hairline Bar
      Row {
        anchors.horizontalCenter: parent.horizontalCenter
        spacing: 4

        Rectangle { width: 22; height: 2; radius: 1; color: lock.prismRed }
        Rectangle { width: 22; height: 2; radius: 1; color: lock.prismAmber }
        Rectangle { width: 22; height: 2; radius: 1; color: lock.prismGreen }
        Rectangle { width: 22; height: 2; radius: 1; color: lock.prismCyan }
        Rectangle { width: 22; height: 2; radius: 1; color: lock.prismIndigo }
        Rectangle { width: 22; height: 2; radius: 1; color: lock.prismPink }
      }

      // Date readout
      Text {
        anchors.horizontalCenter: parent.horizontalCenter
        topPadding: 4
        text: (lock.date("dddd") + "  •  " + lock.date("MMM d, yyyy")).toUpperCase()
        textFormat: Text.PlainText
        color: lock.wallBrick
        font.family: lock.monoFont
        font.pixelSize: Math.round(Style.font.baseSize * 0.86)
        font.weight: Font.Normal
        font.letterSpacing: 2.6
      }

      // Live weather readout
      Text {
        visible: lock.weatherDisplay.length > 0
        anchors.horizontalCenter: parent.horizontalCenter
        text: lock.weatherDisplay
        textFormat: Text.PlainText
        color: lock.prismCyan
        font.family: lock.monoFont
        font.pixelSize: Math.round(Style.font.baseSize * 0.80)
        font.weight: Font.Normal
        font.letterSpacing: 2.0
      }
    }
  }

  // 3. Centered Passcode Field & Status
  Column {
    id: authStack
    anchors.horizontalCenter: parent.horizontalCenter
    anchors.verticalCenter: parent.verticalCenter
    anchors.verticalCenterOffset: Math.round(lock.height * 0.22)
    spacing: 14

    PasswordField {
      id: field
      lock: lock
      anchors.horizontalCenter: parent.horizontalCenter
      width: 360
      height: 46
      radius: 6
      outlineThickness: 1
      showLockGlyph: false
      shakeOnFail: true
      textAlignment: TextInput.AlignHCenter
      placeholder: lock.tr("AUTHENTICATE")
      color: lock.darkVoid
      textColor: lock.chalkWhite
      mutedColor: lock.mortarGray
      accentColor: lock.prismCyan
      errorColor: lock.errorCoral
      outlineColor: lock.activeInput ? lock.prismCyan : lock.heavySlate
      outlineErrorColor: lock.prismRed
    }

    Binding {
      target: field.input
      property: "color"
      value: field.revealed ? lock.chalkWhite : lock.wallBrick
    }

    Text {
      anchors.horizontalCenter: parent.horizontalCenter
      opacity: lock.snapshotMode ? 0 : 0.88
      text: lock.failedAttempts > 0
        ? lock.tr(lock.failedAttempts === 1 ? "1 FAILED ATTEMPT" : "%1 FAILED ATTEMPTS").arg(lock.failedAttempts)
        : (lock.userName.toUpperCase() + "  //  DARK SIDE STANDBY")
      textFormat: Text.PlainText
      color: lock.failedAttempts > 0 ? lock.errorCoral : lock.mortarGray
      font.family: lock.monoFont
      font.pixelSize: Math.round(Style.font.baseSize * 0.76)
      font.weight: Font.Normal
      font.letterSpacing: 2.4
    }
  }
}

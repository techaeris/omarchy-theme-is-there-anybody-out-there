// Is There Anybody Out There? — WallCorner Asymmetric Brick & Prism Lockscreen
// Built for Omarchy Lockscreen Explorer (io.github.sirjul1337.lock-explorer).
// Deep Charcoal (#111216) canvas with subtle white *The Wall* brick masonry
// corner accent (top-right), delicate prism rainbow corner accent (bottom-right),
// and an asymmetric bottom-left minimalist HUD framed by a 6-stop prism spine.
// Edit here or with:
//   omarchy-shell lock editDesign my-wallcorner
import QtQuick
import Quickshell
import qs.Commons
import "../plugins/io.github.sirjul1337.lock-explorer/designs"

DesignBase {
  id: lock
  inputItem: field.input
  chromeRadius: 6

  readonly property int marginX: Math.round(Math.max(54, width * 0.055))
  readonly property int marginY: Math.round(Math.max(50, height * 0.062))
  readonly property int hudWidth: Math.min(404, Math.round(width * 0.30))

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

  // 1. Deep Charcoal (#111216) Canvas
  Rectangle {
    anchors.fill: parent
    color: lock.deepCharcoal
  }

  // 2. Subtle Architectural *The Wall* Brick Corner (Top-Right) & Prism Corner Accents (Bottom-Right)
  Canvas {
    id: cornerArtCanvas
    anchors.fill: parent
    onPaint: {
      var ctx = getContext("2d")
      ctx.clearRect(0, 0, width, height)

      // Top-right subtle stepped white-wall bricks
      var bw = 64
      var bh = 28
      var mortar = 4
      var rowCounts = [5, 4, 3, 2, 1]
      for (var r = 0; r < rowCounts.length; r++) {
        var y = 12 + r * (bh + mortar)
        var offset = (r % 2 === 1) ? 28 : 0
        var count = rowCounts[r]
        for (var c = 0; c < count; c++) {
          var x = width - 12 - offset - (c + 1) * bw - c * mortar
          var alpha = 0.16 - r * 0.02
          ctx.fillStyle = "rgba(216, 216, 222, " + alpha.toFixed(2) + ")"
          ctx.strokeStyle = "rgba(138, 141, 150, 0.28)"
          ctx.lineWidth = 1.0
          ctx.fillRect(x, y, bw, bh)
          ctx.strokeRect(x, y, bw, bh)
        }
      }

      // Bottom-right minimalist prism triangle & 6-stop refracted corner rays
      var px = width - 132
      var py = height - 92
      var stops = ["#ff3b5c", "#ffb830", "#38d97c", "#00d2ff", "#6e56ff", "#e040fb"]

      // Incoming white ray
      ctx.strokeStyle = "rgba(245, 246, 250, 0.45)"
      ctx.lineWidth = 1.8
      ctx.beginPath()
      ctx.moveTo(px - 190, py + 48)
      ctx.lineTo(px - 18, py)
      ctx.stroke()

      // 6 refracted beams toward bottom-right edge
      for (var s = 0; s < stops.length; s++) {
        ctx.strokeStyle = stops[s]
        ctx.globalAlpha = 0.72
        ctx.lineWidth = 3.2
        ctx.beginPath()
        ctx.moveTo(px + 14, py - 8 + s * 3.5)
        ctx.lineTo(width, py - 42 + s * 20)
        ctx.stroke()
      }
      ctx.globalAlpha = 1.0

      // Crisp prism triangle
      ctx.fillStyle = "#090a0d"
      ctx.strokeStyle = "#e2e4ec"
      ctx.lineWidth = 1.8
      ctx.beginPath()
      ctx.moveTo(px, py - 34)
      ctx.lineTo(px - 30, py + 22)
      ctx.lineTo(px + 30, py + 22)
      ctx.closePath()
      ctx.fill()
      ctx.stroke()
    }
    onWidthChanged: requestPaint()
    onHeightChanged: requestPaint()
  }

  MouseArea {
    anchors.fill: parent
    hoverEnabled: true
    onClicked: { lock.wakeRequested(); lock.forcePasswordFocus() }
    onPositionChanged: lock.wakeRequested()
  }

  // 3. Asymmetric Bottom-Left Minimalist HUD with 6-Stop Prism Spine
  Item {
    id: cornerHud
    anchors.left: parent.left
    anchors.bottom: parent.bottom
    anchors.leftMargin: lock.marginX
    anchors.bottomMargin: lock.marginY
    width: lock.hudWidth
    height: hudCol.implicitHeight + 28

    // Vertical 6-stop Dark Side Prism spine
    Column {
      anchors.left: parent.left
      anchors.top: parent.top
      anchors.bottom: parent.bottom
      width: 3
      spacing: 3

      Rectangle { width: 3; height: (parent.height - 15) / 6; color: lock.prismRed; opacity: 0.88 }
      Rectangle { width: 3; height: (parent.height - 15) / 6; color: lock.prismAmber; opacity: 0.88 }
      Rectangle { width: 3; height: (parent.height - 15) / 6; color: lock.prismGreen; opacity: 0.88 }
      Rectangle { width: 3; height: (parent.height - 15) / 6; color: lock.prismCyan; opacity: 0.88 }
      Rectangle { width: 3; height: (parent.height - 15) / 6; color: lock.prismIndigo; opacity: 0.88 }
      Rectangle { width: 3; height: (parent.height - 15) / 6; color: lock.prismPink; opacity: 0.88 }
    }

    Column {
      id: hudCol
      anchors.left: parent.left
      anchors.right: parent.right
      anchors.verticalCenter: parent.verticalCenter
      anchors.leftMargin: 24
      spacing: 10

      // Status eyebrow
      Row {
        visible: !lock.hideTime
        spacing: 8

        Rectangle {
          width: 6; height: 6; radius: 3
          anchors.verticalCenter: parent.verticalCenter
          color: lock.failedAttempts > 0 ? lock.prismRed : lock.prismCyan
        }

        Text {
          text: lock.fingerprintConfigured
            ? lock.fingerprintHint(lock.tr("BIOMETRIC READY")).toUpperCase()
            : "THE WALL  //  IS THERE ANYBODY OUT THERE?"
          textFormat: Text.PlainText
          color: lock.mortarGray
          font.family: lock.monoFont
          font.pixelSize: Math.round(Style.font.baseSize * 0.70)
          font.weight: Font.Medium
          font.letterSpacing: 2.0
        }
      }

      // Asymmetric corner clock
      Text {
        visible: !lock.hideTime
        width: parent.width
        text: lock.clock("HH:mm")
        textFormat: Text.PlainText
        color: lock.chalkWhite
        font.family: lock.displayFont
        font.pixelSize: Math.round(Style.font.baseSize * 5.2)
        font.weight: Font.Light
        font.letterSpacing: 3
        minimumPixelSize: 28
        fontSizeMode: Text.HorizontalFit
        lineHeight: 0.94
      }

      // Date + weather metadata
      Column {
        visible: !lock.hideTime
        spacing: 2

        Text {
          text: (lock.date("ddd") + "  •  " + lock.date("d MMM yyyy")).toUpperCase()
          textFormat: Text.PlainText
          color: lock.wallBrick
          opacity: 0.85
          font.family: lock.monoFont
          font.pixelSize: Math.round(Style.font.baseSize * 0.82)
          font.weight: Font.Normal
          font.letterSpacing: 2.0
        }

        Text {
          visible: lock.weatherDisplay.length > 0
          text: lock.weatherDisplay
          textFormat: Text.PlainText
          color: lock.prismCyan
          opacity: 0.88
          font.family: lock.monoFont
          font.pixelSize: Math.round(Style.font.baseSize * 0.76)
          font.weight: Font.Normal
          font.letterSpacing: 1.6
        }
      }

      // Passcode input
      PasswordField {
        id: field
        lock: lock
        width: parent.width
        height: 42
        radius: 5
        outlineThickness: 1
        showLockGlyph: true
        shakeOnFail: true
        textAlignment: TextInput.AlignLeft
        placeholder: lock.tr("PASSCODE")
        color: lock.darkVoid
        textColor: lock.chalkWhite
        mutedColor: lock.mortarGray
        accentColor: lock.prismCyan
        errorColor: lock.errorCoral
        outlineColor: lock.activeInput ? lock.prismPink : lock.heavySlate
        outlineErrorColor: lock.prismRed
      }

      Binding {
        target: field.input
        property: "color"
        value: field.revealed ? lock.chalkWhite : lock.wallBrick
      }

      // Footer telemetry
      Text {
        opacity: lock.snapshotMode ? 0 : 0.78
        text: lock.failedAttempts > 0
          ? lock.tr(lock.failedAttempts === 1 ? "1 FAILED ATTEMPT" : "%1 FAILED ATTEMPTS").arg(lock.failedAttempts)
          : (lock.userName.toUpperCase() + "  •  WALL CORNER HUD")
        textFormat: Text.PlainText
        color: lock.failedAttempts > 0 ? lock.errorCoral : lock.mortarGray
        font.family: lock.monoFont
        font.pixelSize: Math.round(Style.font.baseSize * 0.72)
        font.weight: Font.Normal
        font.letterSpacing: 1.8
      }
    }
  }
}

package io.github.artcraftandroid.capcraft.ui

import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.sp

/** StarFrame palette: clean white surfaces with soft light-green accents. */
object Palette {
    val Black = Color(0xFFFFFFFF)
    val Chrome = Color(0xFFF2F6F3)
    val Panel = Color(0xFFFFFFFF)
    val Card = Color(0xFFEEF4EF)
    val CardPressed = Color(0xFFE4F1E5)
    val Divider = Color(0xFFDCE9DD)
    val Accent = Color(0xFF9BE7A5)
    val OnAccent = Color(0xFF173B20)
    val EditorTop = Color(0xFFF2F6F3)
    val Timeline = Color(0xFFF2F6F3)
    val DockSelected = Color(0xFFE3F1E4)
    val DockBack = Color(0xFFD2E8D4)
    val DockText = Color(0xFF315B38)
    val Chip = Color(0xFFE8F3E9)
    val HintRow = Color(0xFFF0F7F0)
    val HintIcon = Color(0xFF719779)
    val Text = Color(0xFF111C14)
    val TextSecondary = Color(0xFF56665A)
    val TextTertiary = Color(0xFF849A87)
    val Disabled = Color(0xFFB4C5B6)
    val TextClip = Color(0xFFE67300)
    val CaptionClip = Color(0xFFDA9208)
    val EffectClip = Color(0xFF7E61EE)
    val FilterClip = Color(0xFFE36BBF)
    val StickerClip = Color(0xFFDCB108)
    val AudioClip = Color(0xFF4E9B61)
    val Beat = Color(0xFFFFD60A)
    val AudioWave = Color(0xFF65BD78)
    val OverlayClip = Color(0xFFDDEBDD)
    val Danger = Color(0xFFE54848)
}

object Type {
    val Title = TextStyle(color = Palette.Text, fontSize = 17.sp, fontWeight = FontWeight.SemiBold)
    val Body = TextStyle(color = Palette.Text, fontSize = 14.sp)
    val BodyStrong = TextStyle(color = Palette.Text, fontSize = 14.sp, fontWeight = FontWeight.Medium)
    val Small = TextStyle(color = Palette.TextSecondary, fontSize = 12.sp)
    val Tiny = TextStyle(color = Palette.TextSecondary, fontSize = 10.sp)
    val DockLabel = TextStyle(color = Palette.Text, fontSize = 10.sp)
}

@Composable
fun StarFrameTheme(content: @Composable () -> Unit) {
    MaterialTheme(
        colorScheme = lightColorScheme(
            primary = Palette.Accent,
            onPrimary = Palette.OnAccent,
            background = Palette.Black,
            surface = Palette.Panel,
            onSurface = Palette.Text,
            onBackground = Palette.Text,
            secondary = Color(0xFF78C985),
            onSecondary = Color(0xFF173B20),
        ),
        content = content,
    )
}
